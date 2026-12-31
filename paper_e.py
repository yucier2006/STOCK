"""Isolated 2027 H1 paper ledger. Only paper-e.json is written."""
import sys, datetime as dt, statistics as st, json, urllib.request, math
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
import V96 as v
D=dt.date.fromisoformat
days=[(D('2027-01-01')+dt.timedelta(days=i)).isoformat() for i in range(181)]
days=[d for d in days if D(d).weekday()<5 and d[5:] not in ('01-01','04-05','06-09') and not '02-05'<=d[5:]<='02-13' and not '05-01'<=d[5:]<='05-05']
rules=json.loads((root/'paper-e-rules.json').read_text())
ledger=root/'paper-e.json'
avg=st.fmean
def bench(ds):
    url='https://web.ifzq.gtimg.cn/appstock/app/fqkline/get?param=sh000300,day,,,60,qfq'
    try:
        with urllib.request.urlopen(url,timeout=10) as f:
            a=json.load(f)['data']['sh000300']
        px={r[0]:float(r[2]) for r in (a.get('day') or a['qfqday'])}
        x=[px[d] for d in ds[-21:]]
        if all(0<p<1e6 for p in x):return x[-1]/x[0]-1,x[-1]/max(x[1:])-1
    except Exception as e:print(type(e).__name__)
    return None
def select(ds,market,names):
    pool={};wide=[[] for _ in range(20)]
    for c,m in market.items():
        if 'ST' in names[c].upper() or '退' in names[c]:continue
        rows=[m.get(d) for d in ds[-60:]]
        for a,b in zip(wide,rows[-20:]):
            if b:a.append(b[3]/b[4]-1)
        factor=rules['stocks'].get(c[2:])
        if not factor or not all(rows):continue
        fl,tot,q=factor
        o,h,l,p,b,vol,am,*_=zip(*rows)
        if not(fl>0 and 500<=p[-1]<=2000 and am[-1]>=1e7 and h[-1]>l[-1] and .35<=vol[-1]/(100*fl)<=22):continue
        ret=[p[i]/b[i]-1 for i in range(-20,0)]
        ma=avg(p[-20:])
        trend=p[-1]>=ma>avg(p) and ma>avg(p[-30:-10]) and abs(p[-1]/p[-6]-1)<=.03 and avg(vol[-5:])<avg(vol[-20:])
        features=[p[-1]/b[-20]-1,avg((h[i]-l[i])/b[i] for i in range(-5,0)),avg(min(0,r)**2 for r in ret)**.5,avg(vol[-5:])/avg(vol[-20:]),sum(w for w,r in zip(vol[-20:],ret) if r<0)/sum(vol[-20:]),p[-1]/max(h)-1,p[-1]/ma-1]
        pool[c]=(st.pstdev(ret),avg(vol[-20:])/fl,trend,features,tot*p[-1]/1e6,q,p[-1])
    if len(pool)<100 or min(map(len,wide))<2000:return [],'样本不足，暂停'
    ind=bench(ds);src='沪深300'
    if ind is None:
        x=[1]
        for a in wide:x.append(x[-1]*(1+avg(a)))
        ind=x[-1]-1,x[-1]/max(x[1:])-1
        src='沪深300缺失，采用主板等权近似'
    breadth=avg(avg(r>0 for r in a) for a in wide[-10:])
    rank={c:0 for c in sorted(pool)}
    for k in (0,1):
        for i,c in enumerate(sorted(rank,key=lambda c:pool[c][k])):rank[c]+=i
    picks=[]
    for c in sorted(rank,key=rank.get):
        vol,_,trend,f,cap,q,p=pool[c]
        if not trend:continue
        f.extend([ind[0],breadth,ind[1]])
        score=rules['beta'][0]+sum(w*max(-3,min(3,(x-m)/s)) for x,m,s,w in zip(f,rules['mu'],rules['sd'],rules['beta'][1:]))
        reason='财务未通过' if q<0 else '风险偏高' if score>=rules['cut'] else ''
        picks.append(dict(code=c,name=names[c],cap=cap,quality=q,vol=vol,close=p,reason=reason))
        if len(picks)==3:break
    return picks,src+' · 初筛 '+str(len(pool))+' 只'
def correlated(c,q,hist,market):
    pairs=[(market[c][d],market[q][d]) for d in hist[-60:] if d in market[c] and d in market[q]]
    if len(pairs)<40:return False
    try:return st.correlation(*[[a[i][3]/a[i][4]-1 for a in pairs] for i in (0,1)])>=.65
    except st.StatisticsError:return False
def step(k,old,prev,d,i,hist,market,names):
    cash=old['cash'];nav=old['nav'];book={};events=[];fee=.0025
    for c,pos in old['book'].items():
        r=market.get(c,{}).get(d);z=pos.copy()
        if i-z['start']>=60:
            if r and r[0]>((95*r[4]+50)//100 if 'ST' in names[c] else v.down(r[4]))+1:
                sale=z['units']*r[0]/100*(1-fee);cash+=sale
                events.append(f"{c} 到期卖出 {r[0]/100:.2f} 元，净损益 {sale-z['cost']:+.2f} 元");continue
            events.append(c+' 到期暂不可卖，顺延')
        if r:z['price']=r[3]
        else:events.append(c+' 缺报价，沿用上次估值')
        book[c]=z
    ok=[]
    for x in prev:
        c=x['code'];r=market.get(c,{}).get(d)
        if x['reason'] or (k and not 100<x['cap']<=300):continue
        if c in book:events.append(c+' 已持有');continue
        if not r or 'ST' in names[c].upper() or '退' in names[c] or r[4]!=x['close'] or not 500<=r[0]<=2000 or not .98*r[4]<=r[0]<=1.03*r[4]:
            events.append(c+' 无有效报价、状态异常或开盘超限，跳过');continue
        ok.append(x)
    high=k==2;slots=3 if high else 9
    room=max(0,cash-.4*nav) if high else cash
    budget=room/max(1,min(len(ok),slots-len(book))) if high else min(nav/9,cash/3)
    for x in ok:
        c=x['code'];r=market[c][d]
        mult=1 if high else max(.5,min(1.25,.015/max(x['vol'],1e-8)))
        if any(correlated(c,q,hist,market) for q in book):mult*=.5
        w=min(budget*mult,cash,room,nav*(.2 if high else 1.25/9))
        if len(book)>=slots or w<.01:events.append(c+' 无空位或预算');continue
        cash-=w;room-=w
        book[c]=dict(name=x['name'],units=w/(1+fee)*100/r[0],start=i,cost=w,price=r[3],date=d)
        events.append(f"{c} 开盘买入 {r[0]/100:.2f} 元，含费 {w:.2f} 元")
    return account(old,cash,book,events)
def account(old,cash,book,events):
    nav=cash+sum(z['price']*z['units']/100 for z in book.values())
    assert cash>=-1e-6 and nav>0 and math.isfinite(nav)
    peak=max(old['peak'],nav)
    return dict(nav=nav,cash=cash,book=book,events=events,peak=peak,dd=max(old['dd'],1-nav/peak),change=nav-old['nav'])
def advance(log,now,ds,market,names):
    today=now.date().isoformat()
    for i in range(len(log),len(days)):
        d=days[i]
        if d>today or d==today and (now.hour,now.minute)<(15,15):break
        if d not in ds or sum(d in m for m in market.values())<2700:break
        hist=[a for a in ds if a<d]
        if len(hist)<60 or i and hist[-1]!=days[i-1]:raise ValueError('行情日期缺口')
        prior=log[-1]['accounts'] if i else [dict(nav=1e5,cash=1e5,peak=1e5,dd=0,book={})]*4
        a=[step(k,prior[k],log[-1]['picks'] if i else [],d,i,hist,market,names) for k in range(3)]
        book={};events=[]
        for k,w in enumerate([.75,.25]):
            for c,z in a[k]['book'].items():
                book[c+'·E'+str(k+1)]=dict(z,units=w*z['units'],cost=w*z['cost'])
            events.extend('跟随 E'+str(k+1)+' '+s.split('，')[0] for s in a[k]['events'])
        a.append(account(prior[3],.75*a[0]['cash']+.25*a[1]['cash'],book,events))
        picks=[];status='非调仓日，维持策略'
        if i==len(days)-1:status='期末按收盘估值，停止新增'
        elif d[:7]!=days[i+1][:7]:
            if now>=dt.datetime.fromisoformat(days[i+1]+'T09:15:00+08:00'):status='错过锁定截止时间，空过本期'
            else:picks,status=select(hist+[d],market,names)
        log.append(dict(day=d,stamp=now.isoformat(timespec='seconds'),status=status,picks=picks,accounts=a))
def main():
    now=dt.datetime.now(v.CN)
    state=json.loads(ledger.read_text()) if ledger.exists() else dict(days=days,log=[])
    log=state['log']
    assert state['days']==days and [x['day'] for x in log]==days[:len(log)]
    if len(log)==len(days):return
    due=days[len(log)]
    if due<=now.date().isoformat():
        seq,page,names=v.public()
        ds=v.jsobj(page,'const [kd,kdata]=')[0]
        if due in ds:
            market={c:{d:r for d,r in m.items() if d>='2026-09-01'} for c,m in seq}
            advance(log,now,ds,market,names)
    content=v.plain(state)
    if not ledger.exists() or content!=ledger.read_text():
        tmp=ledger.with_suffix('.tmp');tmp.write_text(content);tmp.replace(ledger)
    print(len(log),'sessions, latest',log[-1]['day'] if log else 'waiting for '+days[0])
    if len(log)<len(days) and now>=dt.datetime.fromisoformat(days[len(log)]+'T21:00:00+08:00'):
        print('::warning::等待完整网站行情 '+days[len(log)])
if __name__=='__main__':main()
