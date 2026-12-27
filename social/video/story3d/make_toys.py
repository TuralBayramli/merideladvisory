# Bath toys as smooth-blended shapes -> meshes (high and low), saved as compact JSON
import numpy as np, json, base64
from skimage import measure
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def ell(P,c,r): 
    q=(P-np.array(c))/np.array(r); k0=np.sqrt((q**2).sum(-1)); k1=np.sqrt(((q/np.array(r))**2).sum(-1)); return k0*(k0-1)/np.maximum(k1,1e-6)
def rot(P,c,ax,a):
    c=np.array(c); Q=P-c; s,co=np.sin(a),np.cos(a); i,j=[(1,2),(2,0),(0,1)][ax]; R=Q.copy(); R[...,i]=co*Q[...,i]+s*Q[...,j]; R[...,j]=-s*Q[...,i]+co*Q[...,j]; return R+c
def mir(P): Q=P.copy(); Q[...,2]=np.abs(Q[...,2]); return Q
# x forward, y up, z side
def duck(P):
    d=ell(P,(0,0,0),(1.0,.62,.72)); d=smin(d,ell(rot(P,(-.95,.38,0),2,-.75),(-.95,.38,0),(.42,.2,.36)),.35)
    d=smin(d,ell(P,(.55,.55,0),(.42,.6,.42)),.28); d=smin(d,ell(P,(.66,1.12,0),(.56,.53,.53)),.12)
    M=mir(P); d=smin(d,ell(rot(M,(-.12,.12,.66),2,-.25),(-.12,.12,.66),(.55,.33,.15)),.06)
    return np.maximum(d,-(P[...,1]+.5))
def duckb(P): 
    M=rot(P,(1.2,1.02,0),2,-.12); return np.minimum(ell(M,(1.2,1.08,0),(.36,.09,.3)),ell(rot(P,(1.12,.95,0),2,.18),(1.12,.95,0),(.27,.07,.22)))
def turtle(P):
    d=np.maximum(ell(P,(0,-.1,0),(.98,.85,.86)),-(P[...,1]+.2)); d=np.minimum(d,ell(P,(0,-.2,0),(1.08,.16,.96)))
    d=smin(d,ell(P,(1.2,.2,0),(.42,.38,.36)),.18); M=mir(P)
    for c,a in(((.68,-.25,.95),.5),((-.7,-.25,.9),-.5)): d=smin(d,ell(rot(M,c,1,a),c,(.26,.13,.45)),.1)
    return np.maximum(d,-(P[...,1]+.42))
def frog(P):
    d=ell(P,(-.1,0,0),(.95,.62,.8)); d=smin(d,ell(P,(.5,.42,0),(.66,.48,.7)),.2); M=mir(P)
    d=smin(d,ell(M,(.62,.88,.36),(.24,.26,.24)),.08); d=smin(d,ell(M,(-.45,-.05,.75),(.55,.42,.3)),.12); d=smin(d,ell(M,(.62,-.3,.62),(.35,.16,.24)),.1)
    return np.maximum(d,-(P[...,1]+.45))
def beaver(P):
    d=ell(P,(-.1,.05,0),(.9,.66,.68)); d=smin(d,ell(P,(.62,.66,0),(.55,.5,.5)),.2); d=smin(d,ell(P,(1.0,.5,0),(.27,.23,.32)),.1); M=mir(P)
    d=smin(d,ell(M,(.42,1.1,.38),(.15,.17,.12)),.05); d=smin(d,ell(rot(P,(-1.25,.0,0),2,-.25),(-1.25,0,0),(.62,.1,.42)),.12); d=smin(d,ell(M,(.55,-.2,.6),(.28,.16,.2)),.1)
    return np.maximum(d,-(P[...,1]+.45))
def mesh(f,n):
    lo,hi=-2.1,2.1; g=np.linspace(lo,hi,n); P=np.stack(np.meshgrid(g,g,g,indexing='ij'),-1); v,fa,no,_=measure.marching_cubes(f(P),0,spacing=(g[1]-g[0],)*3); v=v+lo
    e=1e-3; N=np.stack([f(v+e*np.eye(3)[i])-f(v-e*np.eye(3)[i]) for i in range(3)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9
    fa=fa[:,::-1] if np.einsum('ij,ij->i',np.cross(v[fa[:,1]]-v[fa[:,0]],v[fa[:,2]]-v[fa[:,0]]),N[fa[:,0]]).mean()<0 else fa
    q=lambda a,s: base64.b64encode((a*s).round().astype('<i2').tobytes()).decode()
    return dict(p=q(v,10000),n=q(N,32767),i=base64.b64encode(fa.astype('<u4').tobytes()).decode()),len(v)
out={}
for k,f,hi,lo in(('duck',duck,84,26),('duckb',duckb,96,34),('turtle',turtle,76,24),('frog',frog,76,24),('beaver',beaver,76,24)):
    out[k],a=mesh(f,hi); out[k+'Lo'],b=mesh(f,lo); print(k,a,b)
import os; os.makedirs('social/video/story3d',exist_ok=True)
s='export default '+json.dumps(out)+';\n'; open('social/video/story3d/toys.js','w').write(s); print(len(s)//1024,'KB')
