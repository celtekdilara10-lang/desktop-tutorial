import numpy as np,json,re
from PIL import Image,ImageDraw
from scipy import ndimage as N
from scipy.spatial import cKDTree
z=7;H=np.zeros((6*256,9*256))
for i,x in enumerate(range(72,81)):
    for j,y in enumerate(range(46,52)):
        a=np.asarray(Image.open(f'dem/{x}-{y}.png').convert('RGB')).astype(float);H[j*256:j*256+256,i*256:i*256+256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
np.save('dem.npy',H)
d=json.load(open('map.json'));S=2
def polys(p):return [np.array(re.findall(r'-?\d+\.?\d*',s),float).reshape(-1,2) for s in p.split('M') if s.strip()]
P=[q for p in [d['land'],*d['il'].values()] for q in polys(p)]
im=Image.new('L',(1080*S,660*S));D=ImageDraw.Draw(im)
for q in P:D.polygon([tuple(v*S) for v in q],fill=255,outline=255)
m=N.binary_closing(np.pad(np.asarray(im)>0,20),iterations=4)[20:-20,20:-20]
b=m&~N.binary_erosion(m);ys,xs=np.nonzero(b);V=np.c_[xs,ys]/S;V=V[::3]
sea=H<=0;lab,n=N.label(sea);sz=N.sum(sea,lab,range(n+1));sea=sz[lab]>400
c=~sea&N.binary_dilation(sea);cy,cx=np.nonzero(c);T=cKDTree(np.c_[cx,cy])
px=lambda lon,lat:((lon+180)/360*128*256-72*256,(1-np.arcsinh(np.tan(np.radians(lat)))/np.pi)/2*128*256-46*256)
x0,y0=px(25.67,42.107);x1,y1=px(44.82,35.81)
def F(v):x,y=(v[:,0]-525)/500,(v[:,1]-365)/220;return np.c_[np.ones(len(v)),x,y,x*x,x*y,y*y,x**3,x*x*y,x*y*y,y**3]

h,n=N.label(~m);hs=[(k,(h==k).sum()/4,np.array(N.center_of_mass(h==k))[::-1]/S) for k in range(1,n+1) if 300<(h==k).sum()<60000]
hs.sort(key=lambda t:-t[1]);print([(round(a),c.round()) for _,a,c in hs[:5]])
van=[c for _,a,c in hs if c[0]>850][0];tuz=[c for _,a,c in hs if 380<c[0]<520][0]
W=V[np.argmin(V[:,0])];E_=V[np.argmax(V[:,0])];No=V[np.argmin(V[:,1])];Su=V[np.argmax(V[:,1])];print(W,E_,No,Su)
LS=np.array([van,tuz,W,E_,No,Su]);LD=np.array([px(*p) for p in [(42.95,38.63),(33.37,38.78),(25.67,40.13),(44.78,37.2),(26.95,42.107),(36.15,35.81)]])
def solve(X,Y,w,n):B=F(X)[:,:n]*w[:,None];return np.linalg.lstsq(B,Y*w[:,None],rcond=None)[0]
C=solve(LS,LD,np.ones(6),4);A=F(V)[:,:4]@C;print('lm',np.abs(F(LS)[:,:4]@C-LD).max(1).round(1))
for it in range(80):
    t=max(5,45*.93**it);dd,ii=T.query(A);k=dd<t;n_=6 if it<45 else 10
    C=solve(np.r_[V[k],LS],np.r_[T.data[ii[k]],LD],np.r_[np.ones(k.sum()),np.full(6,8. if it<40 else 4.)],n_);A=F(V)[:,:n_]@C
print(k.sum(),len(k),np.median(dd[k]),dd[k].mean(),'lm',np.abs(F(LS)[:,:n_]@C-LD).max(1).round(1))
np.save('C.npy',C)
for n,lon,lat in [('Van',43.38,38.5),('Ankara',32.86,39.93),('Edirne',26.55,41.67),('Hatay',36.16,36.2),('Igdir',44.04,39.92)]:
    q=np.array(px(lon,lat));g=np.stack(np.meshgrid(np.arange(1060.),np.arange(620.)),-1).reshape(-1,2);print(n,g[np.argmin(((F(g)@C-q)**2).sum(1))])
o=np.clip(H/3000*255,0,255);o=np.dstack([o,o,np.where(H<=0,160,o)]).astype('uint8')
I=Image.fromarray(o);D=ImageDraw.Draw(I);[D.point((x,y),fill=(255,0,0)) for x,y in A];I.crop((450,150,2250,1150)).save('fit.png')
