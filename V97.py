"""Independent research. Price fields in cents. No order execution."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from V96 import *
GROUPS=['今日潜力股','妖股潜伏观察','疑似最后震仓']
LIMIT=[3,15,10]
def feature(c,w):
    o,h,l,p,b,v,*_=w[-1]
    if not 500<=p<=2000:return
    k=next((j for j in range(-4,-14,-1) if w[j][3]==up(w[j][4])),None)
    if k is None or any(r[3]==up(r[4]) for r in w[-3:]):return
    first=w[k];pre=w[k-20:k];tail=w[k+1:];top=max(r[1] for r in pre)
    mult=first[5]*5/sum(r[5] for r in pre[-5:])
    if mult<2 or first[3]<=top:return
    peak=max(r[5] for r in tail[:-1])
    dry=min(r[5] for r in tail[1:])/peak
    support=max(first[0],top)
    if p<support or min(r[2] for r in tail)<first[0] or p>first[3]*1.06:return
    pos=(p-l)/max(1,h-l);ch=p/b-1
    shock=-.06<=ch<=-.02 and p<w[-3][3] and peak>=first[5]*1.3 and dry<=.40
    if shock:g=2
    elif ch>0 and p>=o and pos>=.65 and ch<=.05 and p>=sum(r[3] for r in w[-5:])/5 and dry<=.7:g=0
    elif ch<=.02 and dry<=.55:g=1
    else:return
    key=str(g)+''.join(str(int(x)) for x in [p<=support*1.04,v<=.5*peak,dry<=.35,pos>=.35,peak>=1.3*first[5],l<min(r[2] for r in tail[:-1])])
    return dict(code=c,p=p,g=g,key=key,base=support,age=-k-1,dry=pct(dry),vol=pct(v/peak),change=pct(ch),stop=max(min(r[2] for r in w[-3:])-1,math.ceil(p*.94-1e-6)))
def scan(ds,ts,live=False):
    pools=C.defaultdict(list);events=set()
    for c,t in ts.items():
        w=[];last=-100;streak=0
        for i in range(max(t.start,len(ds)-60 if live else 0),len(ds)):
            r=t.at(i)
            if not good(r):w=[];streak=0;continue
            if r[3]==up(r[4]):
                last=i;streak+=1
                if streak==4 and len(w)>=4:events.add((i-3,c))
            else:streak=0
            if w and abs(r[4]-w[-1][3])>1:w=[]
            w.append(r)
            if len(w)>60:w.pop(0)
            if len(w)==60 and 3<=i-last<=12 and (not live or i==len(ds)-1):
                a=feature(c,w)
                if a:pools[i].append(a)
    return pools,events
def label(t,i,a):
    rows=[t.at(i+j) for j in range(1,6)]
    if not all(map(good,rows)):return
    prev=a['p']
    for r in rows:
        if abs(r[4]-prev)>1:return
        prev=r[3]
    hard=any(r[3]<a['base']*.98 or r[3]<=a['p']*.94 for r in rows)
    recover=not hard and rows[-1][3]>=a['p']*1.03
    return int(recover),int(hard)
def fit(ds,ts,pools,i):
    m=C.defaultdict(lambda:[0,0,0])
    for j in range(i-5):
        if int(ds[j][:4])<int(ds[i][:4])-3:continue
        for a in pools.get(j,[]):
            y=label(ts[a['code']],j,a)
            if y is None:continue
            for k in [a['key'][:1],a['key']]:
                v=m[k];v[0]+=1;v[1]+=y[0];v[2]+=y[1]
    return dict(m)
def ranked(pool,m):
    out=[]
    for a in pool:
        k=a['key'];n,u,d=m.get(k[:1],[0,0,0]);b,x,y=m.get(k,[0,0,0])
        if n<30:continue
        rise=(x+40*u/n)/(40+b);fall=(y+40*d/n)/(40+b)
        out.append(dict(a,n=b,rise=pct(rise),fall=pct(fall),score=pct(rise-fall),passrisk=fall<=d/n))
    return sorted(out,key=lambda a:(-a['score'],a['code']))
def select(r):
    return [[a for a in r if a['g']==g and a['passrisk']][:l] for g,l in enumerate(LIMIT)]

def refresh(book,ds,ts,page,now):
    d=ds[-1];i=len(ds)-1
    if d<book.get('through',''):raise ValueError('stale data')
    valid=sum(good(t.at(i)) for t in ts.values())
    if valid<3000:raise ValueError('partial market')
    locks=book.setdefault('locks',{});reviews=book.setdefault('reviews',{})
    if d not in locks and window(d,now):
        models=json.loads((ROOT/'weights97.json').read_text())
        year=max(y for y in models if y<=d[:4])
        pool,_=scan(ds,ts,True)
        r=ranked(pool[i],models[year])
        caps,*_=public_meta(page,d)
        caps.update(quotes([x['code'] for x in r],d))
        ok=[];missing=0
        for a in r:
            c=a['code'];name,cap,price,pre=caps.get(c,('',None,0,0))
            if not name or not cap or price!=a['p'] or (pre and pre!=ts[c].at(i)[4]):
                missing+=1;continue
            if 0<cap<=100 and not re.search('ST|退|^N|^C|ＳＴ',name.upper()):
                ok.append(dict(a,name=name[:18],cap=round(cap,2)))
        if not window(d,dt.datetime.now(CN)):raise ValueError('late lock')
        if missing and (missing==len(r) or now<dt.datetime.combine(dt.date.fromisoformat(d),dt.time(22,30),CN)):
            book['pending']=dict(date=d,count=missing)
        else:
            locks[d]=dict(time=dt.datetime.now(CN).isoformat(timespec='seconds'),year=year,valid=valid,missing=missing,groups=select(ok))
            book.pop('pending',None)
    ix={x:j for j,x in enumerate(ds)}
    for day,x in locks.items():
        if day not in ix:continue
        j=ix[day]
        if j>=i:continue
        daily=reviews.setdefault(day,{})
        for group in x['groups']:
            for a in group:
                c=a['code'];t=ts.get(c)
                if not t or not t.at(j) or t.at(j)[3]!=a['p']:continue
                stat=daily.setdefault(c,{})
                for h in (1,3,5,10):
                    if j+h>i or str(h) in stat:continue
                    v=forward(t,j,h)
                    if v is not None:stat[str(h)]=pct(v)
                if j+5<=i and (y:=label(t,j,a)) is not None:
                    stat.setdefault('outcome','破位' if y[1] else '修复' if y[0] else '未定向')
    book['through']=d
    return book
def publish():
    seq,page,_=public();ds=jsobj(page,'const [kd,kdata]=')[0];ts={}
    for c,r in seq:
        if r:ts[c]=Tape(r)
    ix={d:i for i,d in enumerate(ds)}
    for t in ts.values():t.align(ds,ix)
    f=ROOT/'v97-ledger.json';old=json.loads(f.read_text())
    book=refresh(json.loads(plain(old)),ds,ts,page,dt.datetime.now(CN))
    assert all(book['locks'][d]==x for d,x in old['locks'].items())
    for x in book['locks'].values():
        assert len(x['groups'])==3 and all(len(g)<=n for g,n in zip(x['groups'],LIMIT))
    print(ds[-1],len(book['locks']),book.get('pending'))
    tmp=f.with_suffix('.tmp');tmp.write_text(plain(book));tmp.replace(f)
if __name__=='__main__':publish()
