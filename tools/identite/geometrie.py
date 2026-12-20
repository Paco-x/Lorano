import math
def tail(phi0, rh=7.0, rt=46.0, sweep=115, h=15.0, n=70, expo=0.85, gamma=1.0):
    # ligne centrale : spirale qui part du centre (tête) et sort vers l'extérieur
    c=[]
    for i in range(n+1):
        t=i/n
        r=rh+(rt-rh)*(t**gamma)
        a=math.radians(phi0+t*sweep)
        c.append((50+r*math.cos(a),50+r*math.sin(a),h*(1-t)**expo))
    L=[];R=[]
    for i,(x,y,w) in enumerate(c):
        x0,y0,_=c[max(i-1,0)]; x1,y1,_=c[min(i+1,n)]
        dx,dy=x1-x0,y1-y0; m=math.hypot(dx,dy) or 1
        nx,ny=-dy/m,dx/m
        L.append((x+nx*w,y+ny*w)); R.append((x-nx*w,y-ny*w))
    pts=L+R[::-1]
    d='M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+' Z'
    hx,hy,hw=c[0]
    return d,hx,hy,hw
def mark(size=120,color='#fff',ring=False,**kw):
    g=''
    for k in range(3):
        d,hx,hy,hw=tail(-90+k*120,**kw)
        g+=f'<path d="{d}"/><circle cx="{hx:.2f}" cy="{hy:.2f}" r="{hw}"/>'
    r='<circle cx="50" cy="50" r="49" fill="none" stroke="currentColor" stroke-width="1.5" opacity=".45"/>' if ring else ''
    return f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" fill="currentColor" style="color:{color}">{r}{g}</svg>'
if __name__=='__main__':
    h='<body style="background:#051236;margin:0;padding:24px;display:flex;gap:24px;align-items:center;flex-wrap:wrap;width:1000px">'
    for kw in [dict(),dict(sweep=95,h=13),dict(sweep=140,h=14,rh=6),dict(rh=10,h=17,sweep=120),dict(sweep=120,h=15,rt=44,gamma=0.8)]:
        h+=mark(190,'#fff',False,**kw)
    h+='</body>'
    open('t2.html','w').write(h)
