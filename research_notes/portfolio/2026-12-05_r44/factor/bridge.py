"""Independent small field/semiprime certificates, separate from all four rank producers."""
from math import isqrt


def isprime(n):
    return n>=2 and all(n%p for p in range(2,isqrt(n)+1))


def check_prime_fields():
    total=0
    for p in (3,5,7,11,13,17,19,23,29,31):
        squares={x*x%p for x in range(p)}
        for n in range(1,p):
            for c in range(p):
                row=[t for t in range(p) if ((c+t)**2-n)%p in squares]
                centre=(-sum(row)*pow(len(row),-1,p))%p
                z=2*len(row)-(p-1)
                if p==3:
                    estimated=1 if z==2 else 2
                else:
                    moment=sum((t+centre)**2 for t in row)%p
                    estimated=4*moment*pow(2*z-1,-1,p)%p
                assert (estimated,centre)==(n,c)
                total+=1
    return total


def check_pair(m,near,far):
    squares={x*x%m for x in range(m)}
    signatures=[]
    witnesses=[]
    for p,q in (near,far):
        assert p<q<=2*p and isprime(p) and isprime(q)
        n=p*q
        c=isqrt(n-1)+1
        signature=tuple(((c+t)**2-n)%m in squares for t in range(m))
        T=(p+q)//2-c
        # Complete direct test on the two finite witnesses; factors appear only here.
        assert all(isqrt(a*a-n)**2!=a*a-n for a in range(c,c+T))
        assert isqrt((c+T)**2-n)**2==(c+T)**2-n
        if near[0]>1000:
            assert p%(2*m)==q%(2*m)==1 and n%m==c%m==1
        signatures.append(signature)
        witnesses.append((n,c,T))
    assert signatures[0]==signatures[1]
    assert witnesses[0][0].bit_length()==witnesses[1][0].bit_length()
    assert witnesses[0][2]!=witnesses[1][2]
    return witnesses


if __name__=='__main__':
    print('Decoded prime-field traces:',check_prime_fields())
    print('16-bit witnesses:',check_pair(225,(229,233),(191,277)))
    k=21
    X=1<<k
    near=(2570401,2570851)
    far=(2098801,3159001)
    assert all(1225*X<=1000*p<=1230*X for p in near) and (near[1]-near[0])**2<=X
    assert X<=far[0] and 100*far[0]<=101*X and 150*X<=100*far[1]<=151*X
    assert check_pair(225,near,far)==[(6608117981251,2570626,0),(6630114457801,2574901,54000)]
    print('43-bit witnesses: verified equal complete traces and first offsets 0, 54000')
