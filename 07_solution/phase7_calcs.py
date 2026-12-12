"""Phase 7 calcs (v3, after cold review r1). Run: python3 phase7_calcs.py
Order of events: concepts scored (pre-test) -> concept test -> Fault Check added -> first re-score (evidence column only, K led)
-> input correction (reach follows funnel; Fault Check led by 0.10 on rounded banding) -> this v3 (literal wording, unrounded banding,
switch = open x call-a-pro share x UC-chosen share, extra checks)."""
import math, itertools

KEYS=['root','lift','evid','nov','over','feas']
W =dict(root=.25,lift=.20,evid=.15,nov=.15,over=.15,feas=.10)   # fixed in shortlist_criteria.md
W2=dict(root=.15,lift=.30,evid=.15,nov=.15,over=.15,feas=.10)   # sensitivity weights
WEQ={k:1/6 for k in KEYS}
def sc(s,w): return round(sum(s[k]*w[k] for k in KEYS),3)
def drop(s,k):                                                    # drop one criterion, renormalise
    w={x:W[x] for x in KEYS if x!=k}; t=sum(w.values()); return round(sum(s[x]*w[x]/t for x in w),3)
def band(pp): return 5 if pp>=.15 else 4 if pp>=.10 else 3 if pp>=.08 else 2 if pp>=.05 else 1   # unrounded

# ---- chain (C051): go-to-first pool per cohort month ----
pool=[505e3,713e3,981e3]; need=[.15,.25,.40]; fine=[.28,.50,.90]; goto=[.25,.33,.89]; coh=[1.5e6,1.8e6,2.1e6]
G=[p*n*f*g for p,n,f,g in zip(pool,need,fine,goto)]
# ---- Fault Check funnel (all ASSUMPTIONS; low/mid/high) ----
r_f  =[.05,.12,.25]      # opens the check at the fault
setup=[.05,.15,.35]      # completes a set-up step (concept test: 0/6 committed)
pro  =[.35,.50,.70]      # share of opens whose verdict is "call a pro" (only for concepts that can say "no pro")
uc   =[.15,.30,.50]      # of those, UC chosen (person away / none / preference); same for every concept
def lift(reach,proshare):
    cust=[g*r*p*u for g,r,p,u in zip(G,reach,proshare,uc)]
    return cust,[c/h*100 for c,h in zip(cust,coh)]
one=[1,1,1]
reach_setup=[a*b for a,b in zip(r_f,setup)]
L={
 'Fault Check':               lift(r_f,pro),
 'Who-I-Call list':           lift(reach_setup,one),
 'Home gap map':              lift(reach_setup,one),
 'Home Runbook':              lift(reach_setup,pro),
 'Family Fix Sheet':          lift(reach_setup,one),
 'Plan B card':               lift(reach_setup,one),
 'Close-out Note':            lift(r_f,one),
 'Check-first card':          lift(r_f,pro),
}
print('go-to-first pool',[round(x) for x in G])
for k,(c,p) in L.items(): print(f'{k:18s} cust {[round(x) for x in c]}  pp {[round(x,4) for x in p]}  band(mid,unrounded) {band(p[1])}')

# pre-test cells (shortlist.md): root, nov, over, feas (and evidence before test)
base={'Who-I-Call list':(5,4,4,5,2),'Home gap map':(4,4,3,4,2),'Home Runbook':(4,3,5,3,1),'Family Fix Sheet':(4,4,5,5,1),
      'Plan B card':(5,4,3,4,2),'Close-out Note':(3,3,4,4,2),'Check-first card':(3,3,5,3,1),'Fault Check':(3,3,5,3,1)}
ev_after={'Who-I-Call list':1,'Home gap map':1,'Home Runbook':1,'Fault Check':1}     # touched by the test
S={}
for k,(root,nov,over,feas,ev) in base.items():
    S[k]=dict(root=root,lift=band(L[k][1][1]),evid=ev_after.get(k,ev),nov=nov,over=over,feas=feas)
# merged concept = Fault Check + the at-fault "who I call" note (K's useful part). Same lift; root scored 3 (literal) and 4 (variant)
S['Fault Check + who-I-call note']=dict(S['Fault Check'])
rank=sorted(S,key=lambda k:-sc(S[k],W))
print('\nRANKING  main | root15/lift30 | equal | drop-one(root,lift,evid,nov,over,feas)')
for k in rank:
    print(f'{k:30s}',sc(S[k],W),sc(S[k],W2),round(sc(S[k],WEQ),2),[round(drop(S[k],d),2) for d in KEYS])
print('\nrank order by check')
for name,f in [('main',lambda s:sc(s,W)),('root15/lift30',lambda s:sc(s,W2)),('equal',lambda s:sc(s,WEQ))]+[('drop '+d,(lambda d: lambda s:drop(s,d))(d)) for d in KEYS]:
    r=sorted(S,key=lambda k:-f(S[k])); print(f'{name:14s}',' > '.join(f'{k}({f(S[k]):.2f})' for k in r[:4]))
FC=S['Fault Check']; K=S['Who-I-Call list']
print('\nFC vs K gaps: main',round(sc(FC,W)-sc(K,W),2),'sens',round(sc(FC,W2)-sc(K,W2),2),'equal',round(sc(FC,WEQ)-sc(K,WEQ),2))
print('variants: FC root 4:',sc(dict(FC,root=4),W),' FC root4+evid2:',sc(dict(FC,root=4,evid=2),W))

# ---- money (A005 / D13 / D14): INR 1,250-1,450 per core booking, 34% revenue/NTV, one booking per customer ----
aov=(1250,1450); rev=.34
print('\nMONEY per cohort month, Fault Check (mid, high):')
for lab,i in (('mid',1),('high',2)):
    c=L['Fault Check'][0][i]; print(lab,'customers',round(c),'pp',round(L['Fault Check'][1][i],3),
      'NTV INR Cr',round(c*aov[0]/1e7,3),'-',round(c*aov[1]/1e7,3),' revenue INR lakh',round(c*aov[0]*rev/1e5,2),'-',round(c*aov[1]*rev/1e5,2))
# ---- cost (ASSUMPTIONS): tokens per check, price, FX, engineering ----
tok_in,tok_out=3000,600                  # assumption per check (job record + guidance + question; short answer)
usd_in,usd_out=(1,3),(5,15)              # assumption: USD per million tokens, low / high of a mid-tier model
fx=85                                     # assumption INR per USD
cost=[(tok_in*a+tok_out*b)/1e6*fx for a,b in zip(usd_in,usd_out)]
print('model cost per check INR',[round(c,2) for c in cost])
opens_pool=G[1]*r_f[1]                    # opens among the chain population only (mid)
print('mid opens/month in chain pop',round(opens_pool),'cost INR/month',[round(opens_pool*c) for c in cost])
# if delivered to the whole fine-job cohort: cohort x need .25 x reach .12
opens_all=coh[1]*need[1]*r_f[1]; print('opens/month whole cohort (mid)',round(opens_all),'cost INR lakh/month',[round(opens_all*c/1e5,2) for c in cost])
eng_weeks=(4,10); eng_month_lakh=(2.5,4.0)   # assumptions
print('engineering INR lakh',[round(eng_weeks[0]/4.3*eng_month_lakh[0],1),round(eng_weeks[1]/4.3*eng_month_lakh[1],1)])

# ---- live test design ----
def wilson(x,n,z=1.96):
    p=x/n; d=1+z*z/n; c=p+z*z/(2*n); a=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)); return round((c-a)/d*100,1),round((c+a)/d*100,1)
def cdf(k,n,p): return sum(math.comb(n,i)*p**i*(1-p)**(n-i) for i in range(k+1))
print('\nWilson 15/60',wilson(15,60),'6/60',wilson(6,60))
print('n=60 faults: P(<6|.25)',round(cdf(5,60,.25),4),'P(<6|.12)',round(cdf(5,60,.12),3),'P(>=15|.12)',round(1-cdf(14,60,.12),4))
for n in (120,):
    lo=int(.10*n); hi=math.ceil(.25*n)
    print(f'n={n}: kill <{lo}, pass >={hi}; P(<{lo}|.25)',round(cdf(lo-1,n,.25),5),'P(<lo|.12)',round(cdf(lo-1,n,.12),3),'P(>=hi|.12)',round(1-cdf(hi-1,n,.12),4),
          'wilson hi',wilson(hi,n),'wilson lo',wilson(lo,n))
# grey zone 10-24% at n=60 -> extend to 120 faults (about 480 recipients treated)
# holdout: faults needed to see UC booking difference. Treatment UC share of faulted-trade bookings vs control.
def n_per_arm(p1,p2,z=1.96,zb=.84): 
    pb=(p1+p2)/2; return math.ceil(((z*math.sqrt(2*pb*(1-pb))+zb*math.sqrt(p1*(1-p1)+p2*(1-p2)))**2)/(p1-p2)**2)
# per-fault UC booking rate: control c, treatment c + reach*pro*uc (mid, high)
c0=.05                                    # ASSUMPTION control share of faults that end in a UC booking
for lab,i in (('mid',1),('high',2)):
    d=r_f[i]*pro[i]*uc[i]; print(lab,'extra UC booking rate per fault',round(d,4),'faults per arm to detect (80% power)',n_per_arm(c0+d,c0))
# R90 detectability: 0.029pp on 1.8M cohort = ~529 customers; SE of an R90 difference at n per arm
for n in (1000,5000,20000):
    se=math.sqrt(2*.43*.57/n)*100; print('R90 diff SE at n/arm',n,'=',round(se,2),'pp  (target 0.029 pp)')

# stage-2 rule for the grey zone (extend to ~180 faults): pass if the 95% lower bound is at or above the 10% kill line
for x in range(15,40):
    lo,hi=wilson(x,180); 
    if lo>=10: print('n=180: smallest x with Wilson lower >= 10%:',x,round(x/180*100,1),(lo,hi)); break
print('n=180 kill: upper bound below 25% ->',next((x for x in range(60,0,-1) if wilson(x,180)[1]<25),None),'of 180 or fewer')
