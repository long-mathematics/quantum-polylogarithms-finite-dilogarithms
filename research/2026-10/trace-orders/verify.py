"""Exact trace/discriminant identities and overorder sums in Q(sqrt(5))."""
from fractions import Fraction as Q
from math import isqrt


def narrow(g):
    if g==1:
        return 1
    a,b=1,0
    for index in range(1,g*g+1):
        a,b=(a+b)%g,(a+2*b)%g
        if b==0:
            break
    else:
        raise ArithmeticError('unit orbit did not return')
    result=Q(g,index)
    for p in range(2,g+1):
        if g%p==0 and all(p%t for t in range(2,isqrt(p)+1)):
            chi=0 if p==5 else (1 if p%5 in (1,4) else -1)
            result*=1-Q(chi,p)
    assert result.denominator==1
    return int(result)


if __name__=='__main__':
    checks=0
    for N in range(5,41):
        t=N+2
        prev_trace,trace=2,t
        prev_mult,mult=0,1
        for k in range(1,13):
            assert trace**2-4==N*(N+4)*mult**2
            if N==5 and k<=3:
                f=3*mult
                assert sum(narrow(g) for g in range(1,f+1) if f%g==0)==(3,13,136)[k-1]
            prev_trace,trace=trace,t*trace-prev_trace
            prev_mult,mult=mult,t*mult-prev_mult
            checks+=1
    print(f'{checks} trace/discriminant identities and narrow class sums 3, 13, 136 passed.')
