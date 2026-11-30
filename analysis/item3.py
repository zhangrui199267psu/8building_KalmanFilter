"""Item 3: damper constitutive-law comparison.  python item3.py -> results/item3_damperlaw.json"""
import numpy as np, time, json, sys

from bldg.io import load_event
from bldg import damperlaw as DL
ev={n:load_event(n) for n in ['2010-06-13','2011-03-09','2011-03-24','2011-04-07']}
sl=slice(int(10*200),int(60*200))
R={}
laws=['K','PK','M','MP','SLS']
for loc,names in [('1F',['2010-06-13','2011-03-09']),('8F',['2010-06-13','2011-03-09','2011-03-24','2011-04-07'])]:
    rec={n:((ev[n].u1 if loc=='1F' else ev[n].u7)[sl],(ev[n].f1 if loc=='1F' else ev[n].f7)[sl]) for n in names}
    for law in laws:
        x0=None
        if loc=='8F': x0={**DL.X0,'c':1.5e5,'k':1.5e6,'kb':2e6,'ke':3e5}
        sh=DL.fit(law,list(rec.values()),x0)
        sep=[DL.fit(law,[rec[n]],x0) for n in names]
        R[f'{loc}_{law}']={'shared':{'params':sh['params'],'nrmse':[r['nrmse'] for r in sh['records']],'logZ':sh['log_evidence_laplace']},
          'separate':{'params':[s['params'] for s in sep],'nrmse':[s['records'][0]['nrmse'] for s in sep],'logZ':sum(s['log_evidence_laplace'] for s in sep)}}
        extra=''
        if loc=='8F':
            pre=DL.fit(law,[rec[n] for n in names[:2]],x0); post=DL.fit(law,[rec[n] for n in names[2:]],x0)
            R[f'{loc}_{law}']['prepost']={'pre':pre['params'],'post':post['params'],'logZ':pre['log_evidence_laplace']+post['log_evidence_laplace']}
            extra=f" prepost logZ {R[f'{loc}_{law}']['prepost']['logZ']:.1f}"
        print(loc,law,'shared logZ %.1f nrmse %s | separate logZ %.1f nrmse %s'%(sh['log_evidence_laplace'],np.round(R[f'{loc}_{law}']['shared']['nrmse'],3),R[f'{loc}_{law}']['separate']['logZ'],np.round(R[f'{loc}_{law}']['separate']['nrmse'],3))+extra,flush=True)
json.dump(R,open('results/item3_damperlaw.json','w'),indent=1,default=float)
