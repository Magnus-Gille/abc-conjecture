"""Construct an optional 19/20-width effective unit-chart certificate.

Requires SymPy for the rational nullspace. The final resultant check uses
three small integer Sylvester determinants, independent of symbolic resultants.
"""
from fractions import Fraction
from math import gcd,lcm

import sympy as sp

from abc_middle_prime_census_chart_verify import as_readout_polynomial, resultant


X,T,D,S=sp.symbols('x t d s')
C=X**4-224*X**2+1792*X-3968
ORDER=12


def construct():
    d=C*T
    s=C*T**2-sp.diff(C,X)*T
    maxima={j:(40*j-1)//19 for j in range(1,ORDER+1)}
    variables=[]
    conditions=[]
    formal=0
    expanded=0
    for j in range(ORDER,0,-1):
        left_degree=j%2
        right_degree=j//2
        common=C**((j+1)//2)
        coefficient=sp.expand(expanded).coeff(T,j)
        quotient,remainder=sp.div(coefficient,common,X)
        conditions.extend(a for (i,),a in sp.Poly(remainder,X).terms()
                          if i>maxima[j] and a!=0)
        multiplier=-quotient
        for i in range(maxima[j]-sp.degree(common,X)+1):
            v=sp.Symbol(f'b{j}_{i}')
            variables.append(v)
            multiplier+=v*X**i
        formal+=multiplier*D**left_degree*S**right_degree
        expanded=sp.expand(expanded+multiplier*d**left_degree*s**right_degree)
    matrix,rhs=sp.linear_eq_to_matrix(conditions,variables)
    assert rhs==sp.zeros(len(conditions),1)
    candidates=[]
    for vector in matrix.nullspace():
        evaluated=sp.Poly(formal.subs(dict(zip(variables,vector))),D,S,X).as_dict()
        divisor=lcm(*(int(value.q) for value in evaluated.values()))
        integer_coeffs={monomial:int(value*divisor) for monomial,value in evaluated.items()}
        content=gcd(*(abs(a) for a in integer_coeffs.values()))
        if content==0:
            continue
        groups={}
        for (i,j,k),a in integer_coeffs.items():
            group=groups.setdefault((i,j),[])
            while len(group)<=k:
                group.append(0)
            group[k]=a//content
        terms=[(int(i),int(j),tuple(coefficients)) for (i,j),coefficients in sorted(groups.items())]
        polynomial=as_readout_polynomial(terms)
        assert polynomial and all(0<j<=ORDER and 19*i<40*j for i,j in polynomial)
        candidates.append(polynomial)
    return candidates


def specialization(poly,x):
    degree=max(j for i,j in poly)
    coefficients=[0]*degree
    for (i,j),a in poly.items():
        coefficients[j-1]=(coefficients[j-1]+a*pow(x,i,3))%3
    return coefficients


def check():
    candidates=construct()
    for i,first in enumerate(candidates):
        for j,second in enumerate(candidates[:i]):
            residues=[resultant(specialization(first,x),specialization(second,x))%3
                      for x in range(3)]
            if not all(residues):
                continue
            # c >= 2^(20k), |x| <= c^(19/20), p >= c^2/2.
            k=1
            while True:
                bounds=[sum(Fraction(abs(a)*2**j,2**(k*(40*j-19*i)))
                            for (i,j),a in poly.items()) for poly in (first,second)]
                if max(bounds)<1:
                    break
                k+=1
            print(f'pair {i},{j}, resultant residues mod 3 = {residues}')
            print(f'effective exclusion for c >= 2^{20*k}, |x| <= c^(19/20)')
            print('exact coefficient bounds <',*(f'{float(b):.9f}' for b in bounds))
            return
    raise ArithmeticError('failed to construct a pair with nonzero resultants modulo 3')


if __name__=='__main__':
    check()
