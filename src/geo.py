import json,math
L0,B1=2.222,48.906;K=7650;C=math.cos(math.radians(48.86))
P=lambda p:((p[0]-L0)*C*K,(B1-p[1])*K)
def rdp(p,e):
    if len(p)<3:return p
    (x1,y1),(x2,y2)=p[0],p[-1];dx,dy=x2-x1,y2-y1;n=math.hypot(dx,dy);m=i=0
    for k in range(1,len(p)-1):
        d=abs(dy*(p[k][0]-x1)-dx*(p[k][1]-y1))/n if n else math.hypot(p[k][0]-x1,p[k][1]-y1)
        if d>m:m,i=d,k
    return rdp(p[:i+1],e)[:-1]+rdp(p[i:],e) if m>e else [p[0],p[-1]]
f1=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
def path(p,z=False):
    s='M'+' '.join(f1(x)+','+f1(y) for x,y in p[:1]);q=p[0]
    for a in p[1:]:
        s+='L'+f1(a[0])+','+f1(a[1])
    return s+('Z' if z else '')
def ring(r,e,pf=P):
    q=[pf(a) for a in r];h=len(q)//2;return rdp(q[:h+1],e)[:-1]+rdp(q[h:],e)
out={}
arr=json.load(open('arr.geojson'));out['arr']=''.join(path(ring(f['geometry']['coordinates'][0],.5),1) for f in arr['features'] )
eau=json.load(open('eau2.json'));s=''
for f in eau['features']:
    g=f['geometry'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in ps:
        for r in p:
            q=ring(r,.25)
            if len(q)>3: s+=path(q,1)
out['eau']=s
V=json.load(open('voie2.json'));HL={'Rue la Fayette':'lafayette','Avenue de Wagram':'wagram','Rue du Faubourg Saint-Denis':'faubourg','Rue Saint-Dominique':'dominique'}
small='';big='';hl={v:'' for v in HL.values()};names=set()
for f in V['features']:
    g=f.get('geometry')
    if not g: continue
    n=f['properties']['l_longmin']
    if 'riph' in n: continue
    ls=[g['coordinates']] if g['type']=='LineString' else g['coordinates'] if g['type']=='MultiLineString' else []
    for l in ls:
        q=[P(a) for a in l]
        if max(x for x,y in q)-min(x for x,y in q)+max(y for x,y in q)-min(y for x,y in q)<4: continue
        q=rdp(q,.5);d=path(q)
        if n in HL: hl[HL[n]]+=d
        if n.startswith(('Boulevard','Avenue','Quai')) or n in HL or n in('Rue de Rivoli','Rue Saint-Jacques','Rue Saint-Denis','Rue Saint-Martin','Rue de Rennes','Rue Royale','Rue Saint-Antoine','Rue Réaumur','Rue de Châteaudun','Rue de Maubeuge','Rue des Écoles'): big+=d
        else: small+=d
out.update(small=small,big=big,hl=hl)
W=lambda p:((p[0]+34)*9.2,(58-p[1])*10.5)
land=json.load(open('land.json'));s=''
for f in land['features']:
    r=f['geometry']['coordinates'][0]
    if not any(-40<a[0]<60 and -32<a[1]<62 for a in r): continue
    s+=path(ring(r,.3,W),1)
out['land']=s
json.dump(out,open('geo.json','w'));print({k:len(str(v)) for k,v in out.items()})
