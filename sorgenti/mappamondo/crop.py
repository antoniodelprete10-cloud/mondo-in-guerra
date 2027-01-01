import sys,re,json,math,os
src=open('/home/claude/ras/ritagli.py').read()
os.chdir('/home/claude/ras')
pre=src[:src.index("V=json.load(open('/home/claude/at/viste.json'))")]
sys.argv=['x'];exec(pre)
V=json.load(open('/home/claude/mg/viste.json'))
for k,(w0,t1,w1,t0) in V.items():
    f=f'/home/claude/mg/jpg/{k}.webp'
    if os.path.exists(f):continue
    dw,dh=w1-w0,t1-t0;cs=math.cos(math.radians((t1+t0)/2));z=6
    while dw*512*2**(z+1)/360>5200:z-=1
    pd=512*2**(z+1)/360;X0,X1=(w0+180)*pd,(w1+180)*pd;Y0,Y1=(90-t1)*pd,(90-t0)*pd
    T=[(x,y) for x in range(int(X0//512),int(X1//512)+1) for y in range(int(Y0//512),int(Y1//512)+1)]
    with TP(12) as e:ims=list(e.map(lambda q:tile(z,*q),T))
    ox,oy=T[0][0]*512,T[0][1]*512;M=Image.new('RGB',(T[-1][0]*512+512-ox,T[-1][1]*512+512-oy))
    for (x,y),im in zip(T,ims):M.paste(im,(x*512-ox,y*512-oy))
    OW=2000;OH=round(OW*dh/(dw*cs))
    if OH>1900:OW=round(OW*1900/OH);OH=1900
    M=M.resize((OW,OH),Image.LANCZOS,box=(X0-ox,Y0-oy,X1-ox,Y1-oy));M=grado(M,(w0,t1,w1,t0))
    M=ImageEnhance.Contrast(M).enhance(1.08).filter(ImageFilter.UnsharpMask(2,80,2));M.save(f,quality=50,method=6);print(k,z,OW,OH,os.path.getsize(f)//1000,flush=True)
