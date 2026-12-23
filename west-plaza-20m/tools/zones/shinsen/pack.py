"""python3 pack.py scene: all.pkl을 bake가 읽는 자리에 둔다. python3 pack.py export: 층마다 나눠 공용 export.py로 저장한다"""
import pickle,os,sys,subprocess,shutil
W=os.environ.get('WORK','/tmp/w');T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../export.py')
if sys.argv[1]=='scene':shutil.copy(W+'/all.pkl',W+'/scene.pkl');sys.exit()
D=pickle.load(open(W+'/scene.pkl','rb'));K=pickle.load(open(W+'/bake.pkl','rb'));A=pickle.load(open(W+'/all.pkl','rb'));ps=[]
for p,ZJ in enumerate(A['zj']):
    w=f'{W}/p{p}';os.makedirs(w,exist_ok=True);z=(D if p==0 else D['zones'][p-1]);me={};nm=[];vc=[];ln=[];o=0
    for m,n in zip(K['names'],K['lens']):
        b,_,q=m.partition('|');o+=n
        if int(q or 0)!=p:continue
        g=dict(D['mesh'][m]);lm=g['lm'].copy();k=lm[:,0]>=0;lm[k,1]-=p;g['lm']=lm;me[b]=g;nm.append(b);ln.append(n);vc.append(K['vc'][o-n:o])
    import numpy as np
    s=dict(mesh=me,lamps=D['lamps'],tri=(sum(len(g['f']) for g in me.values()),0),zones=[],zone=ZJ,**{k:z[k] for k in('col','cols','raised','solids','outline')});pickle.dump(s,open(w+'/scene.pkl','wb'))
    pickle.dump(dict(lm=[K['lm'][p]],vc=np.concatenate(vc),env=[K['env'][p]],lens=ln,names=nm),open(w+'/bake.pkl','wb'));ps.append(subprocess.Popen([sys.executable,T],env={**os.environ,'WORK':w}))
sys.exit(max(p.wait() for p in ps))
