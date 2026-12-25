import sys, math, time
from multiprocessing import Pool
N=int(sys.argv[1]); out=sys.argv[2]
def sieve(n):
    s=bytearray(b'\x01')*(n+1);s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]:s[i*i::i]=bytearray(len(s[i*i::i]))
    return s
isprime=sieve(N+2)
P=[2]*(N+1)
for p in range(3,N+2):
    if isprime[p]:
        d=p-1
        for multiple in range(d,N+1,d):
            if p>P[multiple]:P[multiple]=p
def work(rng):
    lo,hi=rng; res=[]
    for n in range(lo,hi+1):
        if isprime[n+1]:
            res.append((n,n+1,P[n]));continue
        M=max(3,P[n])
        g=math.gcd(pow(2,n)-1,pow(3,n)-1)
        i=4
        while g>1 and i<=M:
            g=math.gcd(g,pow(i,n,g)-1);i+=1
        while g>1:
            M+=1;g=math.gcd(g,pow(M,n,g)-1)
        res.append((n,M,P[n]))
    return res
if __name__=='__main__':
    t0=time.time()
    chunks=[]
    step=2000
    for lo in range(2,N+1,step):chunks.append((lo,min(N,lo+step-1)))
    rows=[]
    with Pool(3) as pool:
        for i,res in enumerate(pool.imap_unordered(work,chunks)):
            rows.extend(res)
            print(f"chunk {i+1}/{len(chunks)} elapsed={time.time()-t0:.0f}",flush=True)
    rows.sort()
    with open(out,'w') as f:
        for n,h,p in rows:f.write(f"{n} {h} {p}\n")
    print("done N",N,"elapsed",round(time.time()-t0,1),"rows",len(rows))
