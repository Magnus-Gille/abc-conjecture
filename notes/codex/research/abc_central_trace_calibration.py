"""Numerical controls for the exact central trace-kernel certificate (requires NumPy)."""
import argparse
from collections import defaultdict
import gzip
from math import cos, pi, sin, sqrt
from pathlib import Path
import numpy as np
from abc_central_trace_fingerprint import HERE, derivative, octic, witness, load_certified_18, load_probes, trace_basis


def dirichlet(count, v, p):
    """Average of cos(2*pi*v*r/p) over the centered range -count <= r <= count."""
    v %= p
    if not v:
        return 1.0
    v = min(v,p-v)
    # Exact numerator argument reduced mod 2p before converting to double.
    return sin(pi*((2*count+1)*v%(2*p))/p)/((2*count+1)*sin(pi*v/p))


def snapshots(x,rows,order,mode):
    totals = np.zeros((order**4,order**4),dtype='float64')
    items = list(rows.items())
    by_seed = defaultdict(list)
    conditional = defaultdict(lambda:np.zeros(6))
    direct_zero = 0.0
    support_orders = np.zeros(9)
    for start in range(0,len(items),1024):
        chunk = items[start:start+1024]
        points = []
        for (c,p),r in chunk:
            b = trace_basis(c,p)
            multiplier = 1 if mode=='trace' else pow(c,7,p)
            t = (r*multiplier)%p
            coordinates = [(t*z)%p for z in b]
            points.append([v/p for v in coordinates])
            by_seed[c].append((p,r))
            # The near-zero condition below always selects the true raw phase r.
            for invwidth in (8,32,128):
                cutoff = p//invwidth
                prob = (2*cutoff+1)/p
                inside = min(r,p-r)<=cutoff
                for j,u in enumerate(b[1:],1):
                    v = (u*multiplier)%p
                    avg1 = prob*dirichlet(cutoff,v,p)
                    avg2 = prob*dirichlet(cutoff,2*v,p)
                    ang = 2*pi*coordinates[j]/p
                    cosval,sinval = cos(ang),sin(ang)
                    ary = conditional[invwidth,j]
                    ary += (inside*cosval, avg1,
                            .5*(prob+avg2)-avg1*avg1, inside*sinval,
                            .5*(prob-avg2), inside)
        points = np.array(points)
        delta = (points[:,:,None] - np.arange(order)[None,None,:]/order + 0.5)%1-0.5
        weights = (np.sinc(order*delta)/np.sinc(delta))**2
        assert np.allclose(weights.sum(axis=2),1,atol=1.e-12)
        direct_zero += np.prod(weights[:,:,0],axis=1).sum()
        # Coefficient by number of active Fourier coordinates. The constant term
        # of every one-dimensional normalized Fejer kernel is 1/order.
        terms = np.ones((len(chunk),1))
        for coordinate in range(8):
            centered = weights[:,coordinate,0]-1/order
            new = np.zeros((len(chunk),terms.shape[1]+1))
            new[:,:-1] += terms/order
            new[:,1:] += terms*centered[:,None]
            terms = new
        support_orders += terms.sum(axis=0)
        left = weights[:,0,:]
        right = weights[:,4,:]
        for j in range(1,4):
            left = (left[:,:,None]*weights[:,j,None,:]).reshape(len(chunk),-1)
            right = (right[:,:,None]*weights[:,j+4,None,:]).reshape(len(chunk),-1)
        totals += left.T @ right
    assert np.isclose(totals.sum(),len(rows),atol=1.e-8)
    assert np.isclose(totals[0,0],direct_zero,atol=1.e-12)
    assert np.isclose(support_orders.sum(),direct_zero,atol=1.e-11)
    assert np.isclose(support_orders[0],len(rows)*order**(-8),atol=1.e-12)
    z = totals[0,0]
    qt = np.quantile(totals,[0,.1,.25,.5,.75,.9,1])
    print(f'shell={x.bit_length()-1} mode={mode} H={order} N={len(rows)}'
          f' centre={z:.8f} rank_ascending={(totals<z).sum()+1}/{totals.size}'
          f' zero_ties={(totals==z).sum()} q0/10/25/50/75/90/100='+
          ','.join(f'{v:.8f}' for v in qt))
    print("  signed Fourier contribution by support size 0..8",
          *(f"{v:+.8f}" for v in support_orders))
    for invwidth in (8,32,128):
        scores = []
        for j in range(1,8):
            obs,mean,var,imag,ivar,k = conditional[invwidth,j]
            scores.append(((obs-mean)/sqrt(var),imag/sqrt(ivar)))
        print(f'  raw radius 1/{invwidth} observed count={int(k)} '
              'conditional standardized Re/Im components',
              *(f'{a:.3f}/{b:.3f}' for a,b in scores))
    # Exact phase relation for different primes at the same seed.
    pair_count, pair_re, pair_im, near = 0,0.,0.,0
    for c,group in by_seed.items():
        for i,(p,r) in enumerate(group):
            for q,s in group[i+1:]:
                v = p*q
                h = octic(c)
                assert h%v == 0
                m = h//v
                u = (r*q+s*p)%v
                assert u == (m*(p-q)**2)%v
                a = 2*pi*u/v
                pair_re += cos(a)
                pair_im += sin(a)
                near += 16*min(u,v-u)<=v
                pair_count += 1
    print(f'  different first primes on one seed: pairs={pair_count} '
          f'raw-sum Fourier={pair_re:.4f}{pair_im:+.4f}i '
          f'radius 1/16={near}')


def simulate_complete_digits(x,rows,repetitions):
    """Model sensitivity on fixed first pairs. The two charts have the same marginal law."""
    basis = np.array([trace_basis(c,p) for c,p in rows],dtype=np.uint64)
    primes = np.array([p for c,p in rows],dtype=np.uint64)
    assert np.all(primes < (1<<41))
    # Two 21-bit chunks make these modular products exact within uint64.
    base = np.uint64(1<<21)

    def evaluate(digits):
        scores = np.ones(digits.shape,dtype=np.float64)
        high,low = digits//base,digits%base
        for j in range(8):
            v = basis[:,j]
            phase = (((high*v)%primes)*base+low*v)%primes
            angle = np.pi*(np.minimum(phase,primes-phase)/primes)
            scores *= (np.cos(angle)*np.cos(2*angle))**2
        return scores.sum(axis=1)

    raw = np.array([[r for r in rows.values()]],dtype=np.uint64)
    poly = np.array([[r*pow(c,7,p)%p for (c,p),r in rows.items()]],dtype=np.uint64)
    actual = [evaluate(d)[0] for d in (raw,poly)]
    seed = 4774+x.bit_length()-1
    rng = np.random.Generator(np.random.PCG64(seed))
    simulated = []
    while len(simulated)<repetitions:
        count = min(16,repetitions-len(simulated))
        digits = rng.integers(0,primes,size=(count,len(rows)),dtype=np.uint64)
        simulated.extend(evaluate(digits))
    draws = np.array(simulated)
    print(f"shell={x.bit_length()-1} independent complete-digit model H=4 "
          f"N={len(rows)} replicates={repetitions} PCG64 seed={seed}")
    print("  analytic expectation",len(rows)/4**8,
          "empirical mean/sd",draws.mean(),draws.std(ddof=1),
          "q1/10/50/90/99",np.quantile(draws,[.01,.1,.5,.9,.99]))
    for tag,value in zip(('trace','polynomial'),actual):
        print(f"  {tag} actual={value:.8f} ranks in simulated sample: "
              f"below={np.count_nonzero(draws<value)}, above={np.count_nonzero(draws>value)}")


def verify_translated_lifts():
    c,p,count = 1929105,1703003535073,65536
    r = witness(c,p)
    b = trace_basis(c,p)
    delta = 2*derivative(c)%p
    for m in range(count):
        assert octic(c+2*m*p)//p%p == (r+m*delta)%p
    frequencies = [delta*v%p for v in b]
    u = (0,1,0,5,0,9,0,5)
    resonance = sum(v*k for v,k in zip(frequencies,u))%p
    assert resonance == p-2048

    def magnitude(v):
        absolute = min(v,p-v)
        if absolute==0:
            return 1.0
        return abs(sin(pi*((count*absolute)%(2*p))/p)/(count*sin(pi*absolute/p)))

    print(f"odd-translation replay: {count} actual digits, "
          f"largest coordinate character={max(map(magnitude,frequencies)):.10f}, "
          f"resonant character={magnitude(resonance):.10f}")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--probe',type=Path,action='append',default=[])
    parser.add_argument('--ledger',type=Path,default=HERE/'abc_middle_prime_shell_18.rows.gz')
    parser.add_argument('--shell',type=int,action='append',default=[])
    parser.add_argument('--order',type=int,choices=(2,4),default=4)
    parser.add_argument('--uniform-simulations',type=int,default=0,
                        help='compare origin scores to independent uniform digits at each fixed row')
    parser.add_argument('--verify-translated-lifts',action='store_true',
                        help='check the arithmetic-coset positive control and exit')
    args=parser.parse_args()
    if args.verify_translated_lifts:
        verify_translated_lifts()
        return
    if args.uniform_simulations==1 or args.uniform_simulations<0:
        parser.error("--uniform-simulations requires zero or at least two iterations")
    groups={}
    for path in args.probe or [HERE/'abc_central_trace_first_pairs.txt.gz']:
        opener=gzip.open if path.suffix=='.gz' else open
        with opener(path,'rt') as source:
            for x,rows in load_probes(source).items():
                dest = groups.setdefault(x,{})
                assert dest.keys().isdisjoint(rows)
                dest.update(rows)
    archived_rows = load_certified_18(args.ledger)
    if 1<<18 in groups:
        assert all(archived_rows.get(k)==v for k,v in groups[1<<18].items())
    groups[1<<18] = archived_rows
    for x,rows in sorted(groups.items()):
        if args.shell and (x.bit_length()-1) not in args.shell:
            continue
        if args.uniform_simulations:
            simulate_complete_digits(x,rows,args.uniform_simulations)
            continue
        for mode in ('trace','polynomial'):
            snapshots(x,rows,args.order,mode)


if __name__=='__main__':
    main()
