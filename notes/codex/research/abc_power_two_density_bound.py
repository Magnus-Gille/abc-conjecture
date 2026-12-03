"""Bound the non-Wieferich W4 exponent-sieve survivor density.

Input is stdout of `abc-power-two-hit-sieve 10000000 classes`.
The finite part uses exact CRT and outward rounding. The infinite part
uses Chebyshev's binomial argument and the multiplicative order bound.
"""
from fractions import Fraction
from functools import cache
from math import gcd,isqrt
import sys


SCALE = 10**16


def first_classes_probability(classes):
    """Inclusion-exclusion, discarding incompatible congruences."""
    def expand(i,residue,modulus,sign):
        subtotal = Fraction(sign,modulus)
        for j in range(i,len(classes)):
            r,m = classes[j]
            shared = gcd(modulus,m)
            if (r-residue)%shared:
                continue
            other = m//shared
            new_residue = residue + modulus*((r-residue)//shared
                          * pow(modulus//shared,-1,other)%other)
            subtotal += expand(j+1,new_residue,modulus*other,-sign)
        return subtotal
    return expand(0,0,1,1)


def log_interval(value,terms=100):
    z=Fraction(value-1,value+1)
    lower=2*sum(z**(2*j+1)/(2*j+1) for j in range(terms))
    return lower,lower+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))


def infinite_tail():
    log2_lower,log2_upper=log_interval(2)
    log10_lower,_=log_interval(10)
    log_lower=7*log10_lower
    # Sum the optimized cyclotomic-order bound over dyadic prime shells.
    sqrt2_upper=Fraction(14142135623731,10**13)
    assert sqrt2_upper**2>2
    sqrt3_lower=Fraction(17320508075688,10**13)
    assert sqrt3_lower**2<3
    coefficient=56*log2_upper/sqrt3_lower
    upper=0
    for j in range(20):
        p=10**7*2**j
        upper += coefficient/(isqrt(p)*(log_lower+j*log2_lower))
    # Subsequent ratios are below 1/sqrt(2), suffices to bound the sum
    # starting with the exact analytic twentieth term, not its rounding.
    p=10**7*2**20
    upper += (2+sqrt2_upper)*coefficient/(isqrt(p)*(log_lower+20*log2_lower))
    upper += Fraction(28,10**7)*(1+(6*log2_upper+4)/log_lower)
    return upper


def outward(value,upper=False,places=12):
    scaled=value*10**places
    rounded=scaled.numerator//scaled.denominator
    if upper and scaled!=rounded:
        rounded += 1
    integer_part,decimal_part=divmod(rounded,10**places)
    return f'{integer_part}.{decimal_part:0{places}d}'


@cache
def conditional_small(q,a,early):
    """Probability of replaying the chosen coprime early tests at m=a mod q."""
    numerator=denominator=1
    for modulus,classes in early:
        shared=gcd(q,modulus)
        choices=modulus//shared
        exclusions=sum(a%shared==r%shared for r in classes)
        numerator *= choices-exclusions
        denominator *= choices
    return numerator,denominator


def joint_upper(a,b):
    residue,modulus=a
    other_residue,other_modulus=b
    shared=gcd(modulus,other_modulus)
    if (residue-other_residue)%shared:
        return 0
    lcm=modulus//shared*other_modulus
    return (SCALE+lcm-1)//lcm


def late_union_lower(late,early,groups,basis):
    """Bonferroni on a modest late subset, restricted to early survivors."""
    omitted_early=[(a,q) for a,q in early if q not in {q for q,_ in groups}]
    lower=0
    for i,cl in enumerate(late):
        a,q=cl
        common=gcd(q,basis)
        top,bottom=conditional_small(common,a%common,groups)
        lower+=SCALE*top//(q*bottom)
        for early_class in omitted_early:
            lower-=joint_upper(cl,early_class)
        for previous in late[:i]:
            lower-=joint_upper(cl,previous)
    return Fraction(lower,SCALE)


def bound(source):
    early=[]
    late=[]
    union_upper=0
    early_groups={}
    conditional_by_suffix=0
    q_basis=1
    selected_groups=()
    largest_input=0
    for line in source:
        if line.startswith('M='):
            largest_input=int(line.split()[0].split('=')[1])
        if not line.startswith('class '):
            continue
        p,_,a,q=map(int,line.split()[1:])
        if q%p: # Wieferich period; excluded in this exponent law.
            continue
        if p<=97:
            early.append((a,q))
            early_groups.setdefault(p,(q,[]))[1].append(a)
        else:
            if p<=10000:
                late.append((a,q))
            if not selected_groups:
                selected_groups=tuple((early_groups[p][0],tuple(early_groups[p][1])) for p in (7,17,23,31))
                for modulus,_ in selected_groups:
                    assert gcd(q_basis,modulus)==1
                    q_basis *= modulus
            union_upper += (SCALE+q-1)//q
            common=gcd(q,q_basis)
            top,bottom=conditional_small(common,a%common,selected_groups)
            conditional_by_suffix += (SCALE*top+q*bottom-1)//(q*bottom)
    if largest_input != 10**7:
        raise ValueError('expected completed prime cutoff 10000000')
    early_probability=first_classes_probability(early)
    upper_tail=infinite_tail()
    lower=early_probability-Fraction(conditional_by_suffix,SCALE)-upper_tail
    removed=late_union_lower(late,early,selected_groups,q_basis)
    upper=early_probability-removed
    print('Exact early classes:',len(early))
    print('Early survivor enclosure:',outward(early_probability),outward(early_probability,True))
    print('Union upper bound through 10^7:',outward(Fraction(union_upper,SCALE),True))
    print('Conditional union upper bound through 10^7:',outward(Fraction(conditional_by_suffix,SCALE),True))
    print('Infinite tail upper bound:',outward(upper_tail,True))
    print('Bonferroni lower bound for removed mass:',outward(removed))
    print('Full survivor enclosure:',outward(lower),outward(upper,True))
    return lower


if __name__=='__main__':
    bound(sys.stdin)
