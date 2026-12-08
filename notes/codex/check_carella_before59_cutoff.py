"""Validate both endpoints and the widened scanner's exact integer bounds."""
from mpmath import iv

iv.dps = 80
lower = 10**12
upper = 1881316111481

def cutoff(p):
    t = 5 * iv.ln(p)
    z = iv.ln(t)
    return t / (7*z), z+3*iv.sqrt(z)

for p in (lower+1, upper, upper+1):
    logy, z = cutoff(p)
    print(p, "log(y/59)", logy - iv.ln(59), "omega cutoff", z)
    assert 11 < z < 12
assert iv.ln(53) < cutoff(lower+1)[0]
assert cutoff(upper)[0] < iv.ln(59) < cutoff(upper+1)[0]
b = 1 << (4*upper**2 - 1).bit_length()
assert b == 2**84 and 4*upper**2 <= b < 8*upper**2
assert max(5*upper*b, b+5*upper**2, (upper+1)*b) < 2**128
