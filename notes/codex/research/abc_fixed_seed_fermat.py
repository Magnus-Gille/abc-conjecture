"""Check the positive endpoint for all exponents k < 2^20."""
from math import isqrt

# One proper divisor of each Fermat number F_5 through F_19, consecutively.
divisors = (
    641, 274177, 59649589127497217, 1238926361552897, 2424833,
    45592577, 319489, 114689, 2710954639361,
    116928085873074369829035993834596371340386703423373313,
    1214251009, 825753601, 31065037602817, 13631489, 70525124609,
)
for index, divisor in enumerate(divisors,5):
    k=1<<index
    assert divisor>1 and divisor.bit_length()<=k and pow(2,k,divisor)==divisor-1
for k in (4,8,16):
    p=2**k+1
    assert all(p%d for d in range(2,isqrt(p)+1))
    y=-7*pow(9,-1,p*p)%(p*p)
    for _ in range(k-3):
        y=(1-2*y*y)%(p*p)
    quotient,remainder=divmod(y,p)
    assert remainder==0 and quotient!=0
    print(k,k-3,p,quotient)
print("checked F_5,...,F_19 composite using 15 proper divisors")
