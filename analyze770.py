import math
from collections import Counter
rows=[]
for line in open('h770_100000.txt'):
    n,h,p=map(int,line.split());rows.append((n,h,p))
N=max(n for n,h,p in rows)
def sieve(n):
    s=bytearray(b'\x01')*(n+1);s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]:s[i*i::i]=bytearray(len(s[i*i::i]))
    return s
isprime=sieve(N+2)
for NN in [1000,10000,100000]:
    sub=[r for r in rows if r[0]<=NN]
    cnt=Counter(h for n,h,p in sub)
    print(f"N={NN} count_h3={cnt[3]} prop={cnt[3]/len(sub):.6f}")
    print(" prime-value counts",[(p,cnt[p]) for p in [3,5,7,11,13,17,19,23,29,31] ])
cnt=Counter(h for n,h,p in rows)
print("distinct h values",len(cnt))
print("counts h<=61",sorted((k,v) for k,v in cnt.items() if k<=61))
# exceptions h>P
exc=[(n,h,p) for n,h,p in rows if h>p]
print("h>P count",len(exc))
for thresh in [3,5,11,31,101,1001]:
    e=[r for r in exc if r[2]>=thresh]
    print(f" exceptions P>={thresh}: {len(e)} maxP={max((p for n,h,p in e),default=None)} examples={sorted(e,key=lambda r:-r[2])[:5]}")
print("max h-P",max((h-p,n,h,p) for n,h,p in rows))
print("max h excluding n+1 prime",max((h,n,p) for n,h,p in rows if not isprime[n+1]))
# records of h excluding n+1 prime
rec=[];best=0
for n,h,p in rows:
    if isprime[n+1]:continue
    if h>best:best=h;rec.append((n,h,p))
print("records excl n+1 prime: count",len(rec),"last",rec[-3:])
# P > n^eps exceptions
for eps in [0.5,0.4,0.3,0.25]:
    e=[(n,h,p) for n,h,p in rows if h>p and p>n**eps]
    print(f"eps={eps} exceptions P>n^eps: {len(e)} max n={max((n for n,h,p in e),default=None)}")
# h=3 gaps
h3=[n for n,h,p in rows if h==3]
gaps=[(h3[i+1]-h3[i],h3[i],h3[i+1]) for i in range(len(h3)-1)]
print("h3 count",len(h3),"largest gap",max(gaps))
