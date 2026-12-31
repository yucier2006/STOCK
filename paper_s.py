"""Independent short-horizon research. Prices in cents. Only paper-s.json is written."""
import sys,json,datetime as dt,math,statistics as st
from pathlib import Path
from collections import defaultdict
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
import V96 as v
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as sw
fee=.0025
def mov(a,n,fn=np.mean):
    return np.r_[np.zeros(n-1),fn(sw(a,n),axis=1)]
def scan(rows,offset,c,pools,breadth):
    if len(rows)<41:return
    o,h,l,p,b,vol,stflag=rows.T
    valid=(b>0)&(vol>0)&(l>0)&(stflag==0)&(l<=np.minimum(o,p))&(np.maximum(o,p)<=h)
    same=np.abs(np.roll(p,1)-b)<=1
    b=np.maximum(b,1)
    ch=p/b-1
    valid &= abs(ch)<=.111
    sl=slice(offset,offset+len(rows))
    breadth[sl,0]+=valid;breadth[sl,1]+=valid&(p>b)
    ok=(mov(valid,40,np.sum)==40)&(mov(same,39,np.sum)==39)&(p>=500)&(p<=2000)&(p*vol>=1e9)&(h>l)
    top=np.roll(mov(h,20,np.max),1);floor=mov(l,5,np.min)
    m=mov(p,20);m5=mov(p,5);vr=vol/np.maximum(mov(vol,20),1)
    pos=(p-l)/np.maximum(h-l,1)
    gap=1-p/np.maximum(top,1)
    upper=(p==np.floor((11*b+5)/10))&(p>=b*1.095)
    # S1 quiet near resistance, S2 last limit-up support, S3 advancing trend.
    a=ok&(m5>=m)&(m>=np.roll(m,5))&(gap>=0)&(gap<=.04)&(vr<.85)&(ch>=-.015)&(ch<.025)&(pos>=.5)&(mov(upper,10,np.sum)==0)
    score1=pos-vr-10*gap-5*mov(ch,10,np.std)
    lag=np.arange(len(p))-np.maximum.accumulate(np.where(upper,np.arange(len(p)),-100))
    ix=np.maximum(0,np.arange(len(p))-lag)
    pull=p/np.maximum(p[ix],1)-1;ratio=vol/np.maximum(vol[ix],1)
    held=np.where(lag==0,np.inf,l-o[ix])
    support=np.ones(len(p),bool)
    for k in range(10):support&=(lag<=k)|(np.roll(held,k)>=0)
    f=ok&(lag>=2)&(lag<=10)&support&(pull<=0)&(pull>=-.085)&(ratio<=.5)&(pos>=.5)&(ch>=-.02)&(ch<=.03)
    score2=pos-ratio+pull*4-.02*lag
    t=ok&(m>np.roll(m,5))&(p>=m5)&(m5>m)&(gap<=0)&(ch>.005)&(ch<=.05)&(vr>=1.1)&(vr<=2.5)&(pos>=.65)&(p<=m*1.12)
    score3=pos-abs(vr-1.45)*.3+5*(m/np.maximum(np.roll(m,5),1)-1)-ch*3
    for k,(mask,score,sup) in enumerate(((a,score1,floor),(f,score2,o[ix]),(t,score3,m))):
        for j in np.flatnonzero(mask):
            pools[offset+j][k].append((round(float(score[j]),7),c,int(p[j]),int(sup[j])))
def choose(pool,b,cut):
    signals=[];used=set()
    for k,items in enumerate(pool):
        z=None
        if b[0] and b[1]/b[0]>=.36:
            for score,c,price,line in sorted(items,key=lambda x:(-x[0],x[1])):
                if score<cut[k]:break
                if c not in used:
                    z=dict(code=c,close=price,line=line,score=score);used.add(c);break
        signals.append(z)
    return signals
def initial():
    return dict(nav=100000,cash=100000,peak=100000,dd=0,book={},closed=0,wins=0)
def trade(k,old,pick,i,d,bar,rate=fee):
    events=[];book={};cash=old['cash'];closed=old['closed'];wins=old['wins']
    for c,a in old['book'].items():
        z=a.copy();r=bar(c)
        if not r:
            events.append(c+' 缺报价，沿用上次估值');book[c]=z;continue
        o,h,l,p,b,stflag=r
        if z['exit'] and o>((95*b+50)//100 if stflag else v.down(b))+1:
            sale=z['value']*o/b*(1-rate);cash+=sale
            closed+=1;wins+=int(sale>z['cost'])
            events.append(dict(code=c,why=z['exit'],entry=z['date'],sell=o,net=sale/z['cost']-1,high=max(z['hi'],z['value']*o/b/z['cost']-1),low=min(z['lo'],z['value']*o/b/z['cost']-1)))
            continue
        if z['exit']:events.append(c+' 开盘接近跌停，卖出顺延')
        z['value']*=p/b;z['line']*=b/z['price'];z['price']=p
        book[c]=z
    if pick:
        c=pick['code'];r=bar(c)
        if c in book or len(book)>=3:events.append(c+' 已有持仓或满仓')
        elif not r or r[5] or abs(r[4]-pick['close'])>1:events.append(c+' 停牌、缺价或状态变化，跳过')
        elif not (500<=r[0]<=2000 and .98*pick['close']<=r[0]<=1.03*pick['close'] and v.down(r[4])+1<r[0]<v.up(r[4])-1):events.append(c+' 开盘价格超限，跳过')
        else:
            w=min(old['nav']*.2,cash)
            if w>.01:
                cash-=w
                book[c]=dict(date=d,start=i,cost=w,value=w/(1+rate)*r[3]/r[0],price=r[3],buy=r[0],line=pick['line'],peak=0,hi=0,lo=0,exit='')
                events.append(f"{c} 开盘模拟买入 {r[0]/100:.2f} 元")
    for c,z in book.items():
        r=bar(c)
        if not r:continue
        o,h,l,p,b,_=r
        mult=z['value']/z['cost']
        z['hi']=max(z['hi'],mult*h/p-1);z['lo']=min(z['lo'],mult*l/p-1)
        z['peak']=max(z['peak'],mult)
        age=i-z['start']+1
        if not z['exit']:
            if mult<=.95 or p<z['line']:z['exit']='止损或破位'
            elif z['peak']>=1.06 and mult<=z['peak']*.97:z['exit']='移动止盈'
            elif age>=(5,10,20)[k]:z['exit']='到期'
            elif age>=(3,5,10)[k] and mult<=1:z['exit']='弱势退出'
    nav=cash+sum(z['value'] for z in book.values());peak=max(old['peak'],nav)
    assert 0<nav and cash>=-.0001
    return dict(nav=nav,cash=cash,peak=peak,dd=max(old['dd'],1-nav/peak),book=book,closed=closed,wins=wins,events=events)
def advance(log,days,now,dates,market,names,cut):
    for i in range(len(log),len(days)):
        d=days[i]
        if now<dt.datetime.fromisoformat(d+'T15:15:00+08:00') or d not in dates:break
        window=dates[:dates.index(d)+1][-61:]
        if len(window)<41 or (i and window[-2]!=days[i-1]):raise ValueError('交易日序列缺失')
        def bar(c):
            r=market.get(c,{}).get(d)
            if not r:return None
            return (*r[:5],int('ST' in names[c].upper() or '退' in names[c]))
        active=[c for c in market if bar(c) and not bar(c)[5]]
        if len(active)<2700:break
        prev=log[-1] if log else dict(accounts=[initial() for _ in range(3)],picks=[None]*3)
        accounts=[trade(k,a,prev['picks'][k],i,d,bar) for k,a in enumerate(prev['accounts'])]
        trained=defaultdict(lambda:[[],[],[]])
        breadth=np.zeros((len(window),2),int)
        for c in active:
            arr=np.array([(*market[c][day][:6],0) if day in market[c] else (0,)*7 for day in window],float)
            scan(arr,0,c,trained,breadth)
        b=breadth[-1];pool=trained[len(window)-1]
        if b[0]<2600:break
        status='已锁定'
        if i==len(days)-1:status='期末按收盘估值，停止开仓'
        elif now>=dt.datetime.fromisoformat(days[i+1]+'T09:15:00+08:00'):status='错过截止时间，不补选'
        elif b[1]/b[0]<.36:status='上涨占比低于36%，暂停选股'
        picks=choose(pool,b,cut) if status=='已锁定' else [None]*3
        if status=='已锁定' and not any(picks):status='已锁定空名单'
        prior={x['code'] for x in prev['picks'] if x}
        owned={c for a in prev['accounts'] for c in a['book']}
        review=[]
        for c in sorted(prior):
            r=bar(c)
            review.append([c,r[0]/r[4]-1 if r else None,r[3]/r[4]-1 if r else None])
        missed=[]
        if log and prev['status'].startswith('已锁定'):
            for c in active:
                r=bar(c)
                if c in prior or c in owned or not 1.07<=r[3]/r[4]<=1.111:continue
                why='昨日形态未通过'
                if not 500<=r[4]<=2000:why='昨日价格越界'
                elif c in prev['eligible']:why='分数或名额限制'
                missed.append([c,r[3]/r[4]-1,why])
            missed.sort(key=lambda z:(-z[1],z[0]))
        keys=prior|owned|{x['code'] for x in picks if x}|{z[0] for z in missed}
        log.append(dict(day=d,stamp=now.isoformat(timespec='seconds'),status=status,accounts=accounts,picks=picks,review=review,missed=missed,names={c:names.get(c,c) for c in sorted(keys)},eligible=sorted({x[1] for bucket in pool for x in bucket}),breadth=list(map(int,b))))
def main():
    now=dt.datetime.now(v.CN)
    path=root/'paper-s.json'
    state=json.loads(path.read_text());days=state['days'];log=state['log']
    assert days==json.loads((root/'paper-e.json').read_text())['days'] and [r['day'] for r in log]==days[:len(log)]
    n=len(log)
    if n==len(days) or now<dt.datetime.fromisoformat(days[n]+'T15:15:00+08:00'):
        print('Complete' if n==len(days) else 'Waiting for '+days[n]);return
    seq,page,names=v.public()
    dates=v.jsobj(page,'const [kd,kdata]=')[0]
    if days[n] in dates:
        first=dates[max(0,dates.index(days[n])-60)]
        market={c:{d:r for d,r in m.items() if d>=first} for c,m in seq}
        cut=json.loads((root/'short-study.json').read_text())['cuts']['2027']
        advance(log,days,now,dates,market,names,cut)
    if len(log)>n:
        tmp=path.with_suffix('.tmp');tmp.write_text(v.plain(state));tmp.replace(path)
        print('Recorded through',log[-1]['day'])
    if len(log)<len(days) and days[len(log)]<=now.date().isoformat():print('::warning::等待完整行情 '+days[len(log)])
if __name__=='__main__':main()
