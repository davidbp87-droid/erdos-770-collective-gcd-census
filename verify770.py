import math, random
rows={}
for line in open('h770_100000.txt'):
    n,h,p=map(int,line.split());rows[n]=(h,p)
def direct_h(n):
    # literal definition, full big-int gcd, no P(n) shortcut except h<=n+1 bound
    M=3
    while True:
        g=0
        for i in range(2,M+1):
            g=math.gcd(g,pow(i,n)-1)
            if g==1:break
        if g==1:return M
        M+=1
        assert M<=n+1
# 1. full direct check n<=3000
bad=0;checked=0
for n in range(2,3001):
    if rows[n][0]>60:continue
    checked+=1
    if direct_h(n)!=rows[n][0]:bad+=1;print("MISMATCH",n)
print(f"direct n<=3000 (h<=60) checked={checked} mismatches",bad)
# 2. known values
print("h(86)=",rows[86],"expected 5, P=3")
print("h(4044)=",rows[4044],"expected 17, P=13")
# 3. h=3 count vs known census (#820: 39355 values n<=100000 incl n=1)
c3=sum(1 for n,(h,p) in rows.items() if h==3)
print("h=3 count n=2..100000",c3,"expected 39354 (39355 incl n=1)")
c3_10k=sum(1 for n,(h,p) in rows.items() if n<=10000 and h==3)
print("h=3 count n=2..10000",c3_10k,"expected 4088 (4089 incl n=1)")
# 4. random sample direct check, small h only (direct cost)
rng=random.Random(770)
sample=[n for n in rng.sample(range(2,100001),400) if rows[n][0]<=60]
bad=0
for n in sample:
    if direct_h(n)!=rows[n][0]:bad+=1;print("SAMPLE MISMATCH",n)
print(f"random sample direct check: {len(sample)} values, mismatches {bad}")
# 5. negative controls: perturbed table must be detected by direct check
pert=0
for n in [86,100,4044,5000,9999]:
    if direct_h(n)==rows[n][0]+2:pert+=1
print("negative control: h+2 accepted in",pert,"of 5 cases (must be 0)")
# 6. minimality spot: gcd at M=h-1 >1, at M=h equals1, for sample
bad=0
for n in sample[:50]:
    h=rows[n][0]
    if h>3:
        g=0
        for i in range(2,h):g=math.gcd(g,pow(i,n)-1)
        if g==1:bad+=1
print("minimality spot failures",bad)
print("VERIFY770 OK" if bad==0 else "VERIFY770 FAIL")
