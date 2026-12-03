"""Verify the four octic factors in the consecutive-seed translation resultant."""
from sympy import Poly, resultant, symbols

x, t = symbols("x t")
u = t*t
h = lambda c: c**8-32*c**6+160*c**4-256*c*c+128
factors = (
    u**4-128*u**3+2560*u**2-16384*u+32768,
    u**4-96*u**3+2624*u**2-15360*u+512,
    u**4-64*u**3+1152*u**2-6144*u+2048,
    u**4-32*u**3+320*u**2-1024*u+512,
)
computed = Poly(resultant(h(x), h(x+t), x), t)
predicted = Poly(t**8*factors[0], t)
for factor in factors[1:]:
    predicted *= Poly(factor, t)**2
assert computed == predicted
print("Translation resultant degree", computed.degree(), "verified exactly.")
