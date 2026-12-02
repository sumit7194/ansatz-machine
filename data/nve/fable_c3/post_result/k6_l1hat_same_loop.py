import os, sys, math, numpy as np
os.environ.update(NVE_SPIN='9/10', C3_R0='1.2639', C3_U0='-0.4', EPS_R0='1.2639')
sys.path.insert(0,'/Users/sumit/Github/conjecture_machine-nkh8/scripts')
import fable_c3_bound as B
import _nve_eps_certify as EC
poly,_=EC.capsule_polygon()
def polypieces(n_per=40):
    out=[]
    for P0,P1 in zip(poly[:-1],poly[1:]):
        n=max(1,int(math.ceil(abs(P1-P0)/0.001)))
        out+= [("line",P0+(P1-P0)*i/n,P0+(P1-P0)*(i+1)/n) for i in range(n)]
    return out
sg=[1.0]*4; Ub,_,_=B.U_to(complex(B.R0),0j,sg)
for name,pcs in (("arc capsule (grade)",B.pieces_lasso(5)[0]),("registered polygon",polypieces())):
    Zl,DZl,sql,Ul,_=B.frame_on(pcs,Ub,sg)
    q1l,_=B.qorders(Zl)
    rec=B.json.load(open('/Users/sumit/Github/conjecture_machine-nkh8/data/nve/fable_c3/bound_9_10.json'))['roots']
    rho1=complex(*rec['rho1']); pi1=complex(*rec['pi1'])
    al1=-(pi1-rho1)/(B.pp-B.rp); be1=-rho1-al1*B.rp
    qh1=q1l-2*al1*B.qK(Zl)-(al1*Zl+be1)*B._dqK(Zl)
    print(name, 'l1hat float =', B.integ_abs(qh1*B.psi(sql,Ul),DZl))
