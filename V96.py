"""Harry V9.6. Read-only market inputs, paper research only, Python 3.10+."""
import base64, collections as C, csv, datetime as dt, gzip, io, json, math, re, struct, sys, zipfile
from pathlib import Path
from statistics import mean
from zoneinfo import ZoneInfo

ROOT=Path(__file__).resolve().parent
CN=ZoneInfo("Asia/Shanghai")
def codeof(s):
    s=str(s).lower().replace('.','')
    m=re.search(r'(?<!\d)(60[0135]\d{3}|00[0123]\d{3})(?!\d)',s)
    return ('sh' if m[1][0]=='6' else 'sz')+m[1] if m else ''
def plain(x):return json.dumps(x,ensure_ascii=False,allow_nan=False,separators=(',',':'))
def cents(x):return int(float(x)*100+.500001)
def pct(x):return None if x is None else round(100*x,3)
def avg(a):return mean(a) if a else None
def ratio(n,d):return pct(n/d) if d else None
def up(p):return (11*p+5)//10
def down(p):return (9*p+5)//10
def good(r):return bool(r and r[7]==1 and r[8]==0 and r[4]>0 and r[2]>0 and r[5]>0 and r[2]<=min(r[0],r[3])<=max(r[0],r[3])<=r[1])
def jsobj(s,key):
    i=s.index(key)+len(key)
    return json.JSONDecoder().raw_decode(s[i:].lstrip())[0]
def public():
    page=(ROOT/'index.html').read_text(encoding='utf8')
    base=(ROOT/'stock-history.txt').read_text(encoding='utf8')
    key='const [kd,kdata]='
    d0,b=jsobj(base,key)
    dates,k=jsobj(page,key)
    tail=jsobj(page,', patches=')
    order=sorted(k)
    if sorted(b)!=order or len(order)<3000 or dates[:len(d0)]!=d0:raise ValueError('网站底图不匹配')
    extra={}
    for f,ver,days in tail:
        if not re.fullmatch(r'stock-bars-[\d-]+\.json',f):raise ValueError('未知行情文件')
        z=json.loads((ROOT/f).read_text('utf8'))
        for day in days:
            raw=base64.b64decode(z[day],validate=True)
            if len(raw)!=17*len(order) or day in extra:raise ValueError('补丁行数异常')
            extra[day]=raw
    if dates!=d0+list(extra) or dates!=sorted(set(dates)):raise ValueError('交易日序列不匹配')
    names={c:k[c][0] for c in order}
    def seq():
        for j,c in enumerate(order):
            if codeof(c)!=c:continue
            buf=base64.b64decode(b[c][1])+b''.join(v[j*17:j*17+17] for v in extra.values())
            if len(buf)%17 or len(buf)>17*len(dates):raise ValueError('底图长度')
            out={};prev=0
            for i in range(0,len(buf),17):
                o,h,l,p=[int.from_bytes(buf[q:q+3],'little') for q in range(i,i+12,3)]
                v=int.from_bytes(buf[i+12:i+17],'little')
                if v and p and l and prev and l<=min(o,p)<=max(o,p)<=h:
                    out[dates[(i-len(buf))//17]]=(o,h,l,p,prev,v,v*p/100,1,0,None)
                prev=p or 0
            yield c,out
    return seq(),page,names
def histories(path,audit):
    def items():
        if path.is_dir():
            for f in sorted(path.rglob('*')):
                if f.is_file() and not f.is_symlink() and not f.name.startswith('.'):yield f.name,f.read_bytes
        else:
            with zipfile.ZipFile(path) as z:
                for f in z.infolist():
                    if f.is_dir() or f.filename.startswith('__MACOSX') or Path(f.filename).name.startswith('.'):continue
                    if f.file_size>16000000:raise ValueError('异常大文件 '+Path(f.filename).name)
                    yield Path(f.filename).name,lambda:z.read(f)
    seen=set()
    for name,read in items():
        expected=codeof(name)
        if not expected:continue
        raw=read()
        if raw[:2]==b'\x1f\x8b':raw=gzip.decompress(raw)
        if raw.startswith(b'\x80'):raise ValueError('发现序列化对象，禁止自动执行。请先导出日线 CSV')
        try:s=raw.decode('utf-8-sig')
        except UnicodeError:s=raw.decode('gb18030')
        r=csv.DictReader(io.StringIO(s),delimiter='\t' if '\t' in s[:160] else ',')
        r.fieldnames=[t.strip().lower() for t in r.fieldnames or []]
        if not set('date code open high low close preclose volume amount tradestatus isst'.split())<=set(r.fieldnames):
            raise ValueError('缺少必要的原始行情列 '+name)
        rows={};bad=set()
        for x in r:
            c=codeof(x.get('code',''))
            if not c or c!=expected:
                audit['wrong_code']+=1;continue
            d=str(x['date']).replace('-','')[:8]
            if not d.isdigit() or len(d)!=8 or d<'20100101':continue
            d=d[:4]+'-'+d[4:6]+'-'+d[6:]
            if d in bad:continue
            try:
                status=int(float(x['tradestatus']))
                st=int(float(x['isst']))
                a=tuple(cents(x[k]) for k in ('open','high','low','close','preclose'))+(int(float(x['volume'] or 0)),float(x['amount'] or 0),status,st,float(x.get('turn') or 0))
                if status not in (0,1) or st not in (0,1) or (status and (a[2]<=0 or not a[2]<=min(a[0],a[3])<=max(a[0],a[3])<=a[1] or a[4]<=0 or a[5]<=0)):raise ValueError()
            except (ValueError,TypeError,OverflowError):
                audit['invalid']+=1;continue
            if d in rows:
                if rows[d]!=a:del rows[d];bad.add(d);audit['conflict']+=1
                else:audit['duplicate']+=1
            else:rows[sys.intern(d)]=a
        if not rows:continue
        if expected in seen:raise ValueError('同一股票有多份文件 '+expected)
        seen.add(expected)
        yield expected,rows
FMT=struct.Struct('<5IQdBBf')
class Tape:
    def __init__(self,rows):
        self.first=min(rows);self.end=max(rows)
        self.raw=b''.join(FMT.pack(*a[:9],-1 if a[9] is None else a[9]) for a in rows.values())
        self.keys=list(rows)
    def align(self,dates,ix):
        self.start=ix[self.first];n=ix[self.end]-self.start+1
        if len(self.keys)!=n or self.keys!=dates[self.start:self.start+n]:
            v=bytearray(n*FMT.size);sz=FMT.size
            for j,d in enumerate(self.keys):
                z=(ix[d]-self.start)*sz;v[z:z+sz]=self.raw[j*sz:j*sz+sz]
            self.raw=v
        del self.keys
    def at(self,i):
        j=(i-self.start)*FMT.size
        if 0<=j<len(self.raw):
            a=FMT.unpack_from(self.raw,j)
            if a[3]:return a

def signal(c,w,hist,kd,prevhist):
    o,h,l,p,b,v,m,_,_,turn=w[-1]
    if not 500<=p<=2000:return '价格超出 5–20 元'
    if m<1e7 or h<=l or (turn>=0 and (turn<.35 or turn>22)):return '成交不足或过热'
    ch=p/b-1
    if ch<=0 or p<o or ch>.065 or h>=up(b) or l<=down(b):return '收盘未转强或已过热'
    pos=(p-l)/(h-l)
    if pos<.65 or (h-l)/b>.105:return '冲高回落或振幅过大'
    a=w[-6:-1];ma=sum(x[3] for x in w[-5:])/5
    if p<ma or p<w[-2][3] or w[-2][3]<w[-3][3]<w[-4][3]<w[-5][3]:return '均线下方或此前连跌'
    if hist<=prevhist or kd[0]<kd[1] or kd[0]>90:return 'MACD 或 KDJ 未确认'
    vr=v*5/sum(x[5] for x in a)
    if not .55<=vr<=2.5:return '量能过弱或放量过度'
    five=p/a[0][3]-1
    if not -.09<five<.145 or min(x[3]/x[4] for x in a)<.915:return '五日波动或急跌风险'
    high=max(q[1] for q in a)
    if p<high*.90 or any(q[3]<q[0] and q[5]>1.8*v and q[3]<q[4]*.955 for q in a[-3:]):return '高位深跌或放量卖压'
    z=[j for j in range(-11,-1) if w[j][3]==up(w[j][4])]
    if z and min(q[2] for q in w[z[-1]+1:])<w[z[-1]][0]:return '跌破最近涨停启动价'
    pair=False
    if len(z)>=2:
        i,j=z[-2:];mid=w[i+1:j]
        pair=(3<=len(mid)<=7 and min(q[2] for q in mid)>=w[i][0] and
              2*sum(q[5] for q in mid)<w[i][5]*len(mid) and w[j][5]>w[i][5])
    if z and z[-1]<=-3 and sum(q[5] for q in w[z[-1]+1:-1])<=w[z[-1]][5]*(-z[-1]-2)*.70:kind='九阳 · 板后缩量'
    elif min(q[2] for q in a[-3:])<=high*.925 and p>w[-2][1] and vr>=1:kind='西安 · 急跌修复'
    elif vr<.90 and w[-2][3]<w[-4][3] and p>w[-2][3] and l>=w[-2][2]:kind='一鸣 · 缩量止跌'
    elif p>=high and vr>=1.2:kind='峨眉 · 放量突破'
    elif w[-2][3]<=w[-2][4] and p>w[-2][1] and vr>=.9:kind='启明 · 弱转强'
    else:return '五类形态均未确认'
    score=42+pos*12+min(ch,.04)*200+min(vr,1.5)*4+min(len(z),2)*2+5*pair+4*(p>=high)+3*(p>sum(q[3] for q in w[-20:])/20)
    stop=max(min(q[2] for q in w[-3:])-1,math.ceil(p*.94-1e-6))
    return dict(code=c,kind=kind,p=p,stop=stop,base=round(score,2),vr=round(vr,2),day=pct(ch),five=pct(five),
                pos=pct(pos),boards=len(z),pair=pair,hot=round(200*ch+3*min(vr,2)+len(z)*4+5*pair,2))
def build(seq,audit):
    tapes={};pool=C.defaultdict(list);width=C.defaultdict(lambda:[0,0])
    reject=C.defaultdict(C.Counter);events=set();last=''
    for c,rows in seq:
        if not rows:continue
        tapes[c]=Tape(rows);audit['rows']+=len(rows)
        for d,r in rows.items():
            n=width[d]
            if good(r):n[0]+=int(r[3]>r[4]);n[1]+=1
    dates=sorted(width);ix={d:i for i,d in enumerate(dates)}
    if len(dates)<100:raise ValueError('历史长度不够')
    for c,t in tapes.items():
        t.align(dates,ix)
        w=[];streak=0
        for i in range(t.start,ix[t.end]+1):
            r=t.at(i)
            if not good(r):w=[];streak=0;continue
            p=r[3]
            streak=streak+1 if p==up(r[4]) else 0
            if streak==4 and len(w)>=4:events.add((i-3,c))
            if not w:e12=e26=p;dea=hist=0;k=d=50
            if w and abs(r[4]-w[-1][3])>1:
                # do not compare unadjusted support levels through a corporate action
                w=[];e12=e26=p;dea=hist=0;k=d=50
            w.append(r)
            if len(w)>60:w.pop(0)
            e12+=(p-e12)*2/13;e26+=(p-e26)*2/27;dea+=(e12-e26-dea)*.2
            prevhist=hist;hist=e12-e26-dea
            top=max(x[1] for x in w[-9:]);bot=min(x[2] for x in w[-9:])
            k=(2*k+(100*(p-bot)/(top-bot) if top>bot else 50))/3;d=(2*d+k)/3
            if len(w)<60:
                if i==len(dates)-1:reject[i]['连续行情不足或除权隔离']+=1
                continue
            a=signal(c,w,hist,(k,d),prevhist)
            if isinstance(a,str):
                if i==len(dates)-1:reject[i][a]+=1
            else:pool[i].append(a)
    audit['symbols']=len(tapes);audit['first']=dates[0];audit['through']=dates[-1];audit['sessions']=len(dates)
    return dates,tapes,pool,[a/max(n,1) for a,n in (width[d] for d in dates)],events,reject
def forward(t,i,h):
    r=t.at(i);mult=1
    if not good(r):return
    for j in range(i+1,i+h+1):
        r=t.at(j)
        if not good(r):return
        mult*=r[3]/r[4]
    return mult-1
def group(a,breadth):
    return (a['kind'],int(breadth>=.55),int(a['boards']>0))
def train(data,start):
    dates,tapes,pool,width,events,_=data
    stats=C.defaultdict(list);yr=int(dates[start][:4])
    for i in range(start-5):
        if int(dates[i][:4])<yr-5:continue
        for a in pool.get(i,()):
            x=tapes[a['code']];r=x.at(i+1);ret=forward(x,i,5)
            if ret is None or abs(r[4]-a['p'])>1 or not .98<=r[0]/a['p']<=1.03:continue
            gain=(1+ret)*r[4]/r[0]-1
            stats[group(a,width[i])].append(max(-.18,min(.18,gain))-.005-.05*(gain<=-.08)+.035*((i+1,a['code']) in events))
    return {k:(round(200*sum(v)/(len(v)+120),3),len(v)) for k,v in stats.items()}
def rank(data,i,model):
    dates,tapes,pool,width,events,reject=data
    ranked=[]
    for a in pool.get(i,()):
        adj,n=model.get(group(a,width[i]),(0,0))
        ranked.append(dict(a,score=round(a['base']+adj,2),trained=n))
    return sorted(ranked,key=lambda a:(-a['score'],a['code']))
def strong(r,width):
    return width>=.36 and r['score']>=65 and (width>=.45 or (r['base']>=69 and r['day']>=2))
def admissible(r,a):
    return good(r) and abs(r[4]-a['p'])<=1 and .98<=r[0]/a['p']<=1.03 and r[0]>a['stop'] and down(r[4])+1<r[0]<up(r[4])-1 and 500<=r[0]<=2000
def simulate(data,plans,start,fee=.0025):
    dates,tapes,pool,width,events,_=data
    cash=nav=peak=free=1.;worst=0;pos={};pl=[];exposure=[];years={};last=1;hits=0;failed=0;skipped=0
    for i in range(start,len(dates)):
        exits=[]
        for c,q in list(pos.items()):
            r=tapes[c].at(i)
            if not r or not r[7] or not r[5]:
                if dates[i]>tapes[c].end:
                    pl.append(-1);failed+=1;del pos[c]
                continue
            q['units']*=q['last']/r[4];q['last']=r[3]
            line=down(r[4]) if not r[8] else (95*r[4]+50)//100
            can=q['sell'] and r[0]>line+1
            if can:
                v=q['units']*(r[0] if can else r[3])*(1-fee)
                cash+=v;pl.append(v/q['cost']-1);del pos[c]
            else:
                if i-q['buy']>=4 and r[3]>line+1:exits.append(c)
                val=q['units']*r[3]/q['gross'];q['high']=max(val,q['high'])
                q['sell']|=val<=q['stop'] or val>=1.12 or val<=q['high']*.92 or i-q['buy']>=4
        for a in plans.get(i-1,[]):
            c=a['code'];r=tapes[c].at(i)
            # only prior close equity and uncommitted cash, no use of today's close proceeds
            cost=min(nav/15,cash,free if i>start else cash)
            if c in pos or len(pos)>=15 or cost<=.00001 or not admissible(r,a):
                skipped+=1;continue
            gross=cost/(1+fee);cash-=cost;free-=cost
            pos[c]=dict(units=gross/r[0],last=r[3],cost=cost,gross=gross,buy=i,high=max(1,r[3]/r[0]),stop=max(.94,a['stop']/r[0]),sell=r[3]/r[0]<=max(.94,a['stop']/r[0]) or r[3]/r[0]>=1.12)
            hits+=int((i,c) in events)
        for c in exits:
            q=pos.pop(c);v=q['units']*q['last']*(1-fee);cash+=v;pl.append(v/q['cost']-1)
        free=cash;nav=cash+sum(q['units']*q['last'] for q in pos.values())
        exposure.append(1-cash/nav if nav else 0)
        peak=max(peak,nav);worst=max(worst,1-nav/peak)
        if i+1==len(dates) or dates[i][:4]!=dates[i+1][:4]:
            years[dates[i][:4]]=pct(nav/last-1) if last else None;last=nav
    return dict(closed=len(pl),win=ratio(sum(x>0 for x in pl),len(pl)),total=pct(nav-1),dd=pct(worst),exp=pct(avg(exposure)),
                losses=sum(x<=-.1 for x in pl),ending=len(pos),stress=failed,entered4=hits,skipped=skipped,years=years)

def evaluate(data,plans,start):
    dates,tapes,pool,width,events,_=data
    a=[(i,s['code']) for i,g in plans.items() for s in g]
    y={h:[f for i,c in a if (f:=forward(tapes[c],i,h)) is not None] for h in (1,3,5)}
    ev=[(i,c) for i,c in a if i+4<len(dates) and forward(tapes[c],i,4) is not None]
    hits=sum((i+1,c) in events for i,c in ev)
    n=len(y[1])
    return dict(signals=len(a),days=len([1 for g in plans.values() if g]),n=n,
        up=ratio(sum(f>1e-9 for f in y[1]),n),plus3=ratio(sum(f>=.03-1e-9 for f in y[1]),n),
        plus5=ratio(sum(f>=.05-1e-9 for f in y[1]),n),minus5=ratio(sum(f<=-.05+1e-9 for f in y[1]),n),
        mean1=pct(avg(y[1])),mean3=pct(avg(y[3])),mean5=pct(avg(y[5])),n3=len(y[3]),n5=len(y[5]),
        eligible4=len(ev),hits4=hits,hitRate=ratio(hits,len(ev)),**simulate(data,plans,start),
        noCost=simulate(data,plans,start,0)['total'],doubleCost=simulate(data,plans,start,.005)['total'])
def research(data,audit,full):
    dates,tapes,pool,width,events,_=data
    start=next(i for i,d in enumerate(dates) if int(d[:4])>=(2013 if full else int(dates[0][:4])+1))
    if full and (dates[0][:4]!='2010' or len(tapes)<3200 or len(dates)<4000 or len({d[:4] for d in dates})<17):raise ValueError('档案不足以标记为全期')
    paths={k:{} for k in ('fixed','single','select','alert')};folds={}
    for i in range(start,len(dates)):
        yr=dates[i][:4]
        if yr not in folds:
            model=train(data,i)
            folds[yr]=dict(start=dates[i],lastTrain=dates[i-6],n=sum(t[1] for t in model.values()))
        ranked=rank(data,i,model)
        short=[a for a in ranked if strong(a,width[i])][:3]
        paths['fixed'][i]=sorted(ranked,key=lambda a:(-a['base'],a['code']))[:3]
        paths['single'][i]=short[:1];paths['select'][i]=short
        paths['alert'][i]=sorted(ranked,key=lambda a:(-a['hot'],a['code']))[:3]
    return dict(version='9.6',source='BS' if full else 'AK',audit=dict(audit),start=dates[start],end=dates[-1],folds=folds,
                total4=sum(i>=start for i,c in events),models={k:evaluate(data,x,start) for k,x in paths.items()})
def review(data,record):
    dates,tapes,*_=data
    if record['date'] not in dates:return []
    i=dates.index(record['date']);out=[]
    if i>=len(dates)-1:return []
    for a in record['picks']+record['alerts']:
        t=tapes.get(a['code']);r=t.at(i+1) if t else None
        row=dict(code=a['code'],name=a['name'],group='精选' if a in record['picks'] else '预警',date=dates[i+1])
        if not good(r) or r[4]!=a['p']:row['missing']=True
        else:
            row.update(open=pct(r[0]/a['p']-1),high=pct(r[1]/a['p']-1),low=pct(r[2]/a['p']-1),close=pct(r[3]/a['p']-1),
                       intraday=pct(r[3]/r[0]-1),possible=admissible(r,a),d3=pct(forward(t,i,3)),d5=pct(forward(t,i,5)))
        out.append(row)
    return out
def public_meta(page,day):
    s=jsobj(page,'const src=')
    more=jsobj(page,'for(let [k,v] of Object.entries(')
    for k,v in more.items():s[k].update(v)
    caps={};sector={};news=C.defaultdict(list);power={}
    for row in s['daily'].get(day,{}).get('picks',[]):
        caps[row[2]]=(row[3],row[6],cents(row[5]),0);sector[row[2]]=row[4]
    for a in s['v89'].get(day,{}).get('combined',[]):caps[a[0]]=(a[1],a[4],cents(a[3]),0)
    for r in jsobj(page,'const F95=').get('days',{}).get(day,{}).get('cards',[]):
        c=r['c'];sector[c]=r['industry'].split(' · ')[0]
        n=re.search(r'其他成分上涨 (\d+)%',r['industry'])
        if n:power[c]=int(n[1])
        news[c].extend(x for x in r['news'] if not x.startswith('无匹配'))
    n91=jsobj(page,'const N91=')
    for item in n91.get('items',[]):
        if not item.get('c') or str(item.get('seen',item.get('d','')))[:10]>day:continue
        if day>=item.get('d','')[:10]>=(dt.date.fromisoformat(day)-dt.timedelta(days=3)).isoformat():
            news[item['c']].append(item['t'][:100])
    return caps,sector,power,news
def quotes(wanted,day):
    import urllib.request
    z={}
    for j in range(0,len(wanted),30):
        batch=wanted[j:j+30]
        try:
            with urllib.request.urlopen('https://qt.gtimg.cn/q='+','.join(batch),timeout=9) as f:
                raw=f.read(700000).decode('gb18030')
            for line in raw.split(';'):
                b=line.strip().split('~')
                if len(b)<46 or b[30][:8]!=day.replace('-','') or b[30][8:12]<'1500':continue
                c=codeof(b[2])
                if c in batch:z[c]=(b[1],float(b[45]),cents(b[3]),cents(b[4]))
        except Exception:continue
    return z
def today(data,page,names,now):
    dates,tapes,pool,width,events,rej=data
    i=len(dates)-1;day=dates[i];m=train(data,next(j for j,d in enumerate(dates) if d[:4]==day[:4]))
    ranked=rank(data,i,m);caps,sector,power,news=public_meta(page,day)
    valid=sum(good(t.at(i)) for t in tapes.values())
    if valid<3000:raise ValueError('收盘数据不完整')
    cut=rej[i].copy();watch=[];reject=[];missing=0;verified=0
    q=quotes([a['code'] for a in ranked],day)
    caps.update(q)
    for a in ranked:
        c=a['code'];name,cap,price,pre=caps.get(c,('',None,0,0))
        items=list(dict.fromkeys(news[c]))[:6];sector_up=power.get(c)
        bad=any(re.search('立案|拟减持|预亏|退市|被处罚|业绩下修|债务逾期|重大诉讼',x) for x in items)
        r=tapes[c].at(i)
        if not name or not cap or price!=a['p'] or (pre and pre!=r[4]):
            reason='当日市值、名称或价格待核';missing+=1
        elif not 0<cap<=100 or re.search(r'ST|退|^N|^C|ＳＴ',name.upper()):reason='ST、退市风险或市值超限'
        elif bad:reason='负面公告关键词'
        elif sector_up is not None and sector_up<45:reason='行业上涨占比低于 45%'
        else:
            verified+=1
            boost=(2 if sector_up is not None and sector_up>=60 else 0)
            a=dict(a,name=name[:18],cap=round(cap,2),sector=sector.get(c,'待核'),power=sector_up,news=items[:2],score=round(a['score']+boost,2))
            watch.append(a);continue
        cut[reason]+=1
        if len(reject)<8:reject.append(dict(name=names.get(c,c),code=c,why=reason))
    watch.sort(key=lambda x:(-x['score'],x['code']))
    picks=[x for x in watch if strong(x,width[i])][:3]
    alerts=sorted([x for x in watch if x not in picks and (x['boards'] or x['day']>=3)],key=lambda x:-x['hot'])[:3]
    cut['仅观察或未进前三']=len(watch)-len(picks)
    return dict(date=day,asof=now.isoformat(timespec='seconds'),width=pct(width[i]),valid=valid,candidates=len(ranked),verified=verified,
                pending=missing,picks=picks,alerts=alerts,excluded=reject,counts=dict(cut))
# SSE 2025/45 and 2026/4229. Weekends stay closed even on make-up workdays.
_HOLIDAYS = {
    2026: ((1,1,3),(2,15,23),(4,4,6),(5,1,5),(6,19,21),(9,25,27),(10,1,7)),
    2027: ((1,1,3),(2,5,13),(4,3,5),(5,1,5),(6,9,9),(9,15,15),(10,1,7)),
}
def _session(day):
    return day.weekday()<5 and not any(m==day.month and a<=day.day<=b
        for m,a,b in _HOLIDAYS[day.year])

def window(d,now):
    day=dt.date.fromisoformat(d)
    if day.year not in _HOLIDAYS or not _session(day):return False
    nxt=day+dt.timedelta(days=1)
    while nxt.year in _HOLIDAYS and not _session(nxt):
        nxt+=dt.timedelta(days=1)
    if nxt.year not in _HOLIDAYS:
        raise ValueError(f'请先核对并补充 {nxt.year} 年沪深休市安排')
    return dt.datetime.combine(day,dt.time(15,15),CN)<=now<dt.datetime.combine(nxt,dt.time(9,15),CN)
def daily(data,page,names,now,ledger):
    dates,tapes,*_=data
    d=dates[-1];locks=ledger.setdefault('locks',{})
    if d not in locks and window(d,now):
        a=today(data,page,names,now)
        if a['pending'] and not a['picks'] and now<dt.datetime.combine(dt.date.fromisoformat(d),dt.time(22,30),CN):
            ledger['wait']=d
        else:
            locked=dt.datetime.now(CN)
            if not window(d,locked):raise ValueError('late lock')
            a['asof']=locked.isoformat(timespec='seconds')
            locks[d]=a;ledger.pop('wait',None)
    if d not in locks and not window(d,now):ledger['wait']=d
    ledger['through']=d
    ledger['reviews']={k:review(data,v) for k,v in locks.items() if k<d}
    return ledger

def local_report(result):
    def pc(x):return '—' if x is None else ('%.2f%%'%x)
    def make(labels,rows):
        return '<div><table><thead><tr>'+''.join('<th>'+t+'</th>' for t in labels.split())+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in r)+'</tr>' for r in rows)+'</tbody></table></div>'
    a=result['audit'];models=result['models'];groups=[('fixed','固定形态'),('single','滚动单只'),('select','潜力精选'),('alert','连板排序')]
    doc="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>V9.6 本地历史检验</title>
    <style>body{background:#f4f6f2;color:#193932;max-width:1100px;margin:32px auto;font:16px/1.7 system-ui;padding:0 16px}header{color:white;background:#153e41;padding:24px;border-radius:16px}div{overflow:auto}table{background:white;border-collapse:collapse;width:100%;white-space:nowrap;text-align:right;font-variant-numeric:tabular-nums}th,td{padding:12px;border-bottom:1px solid #dce3e0}th{background:#e4ede7}tr>:first-child{text-align:left}tbody tr:nth-child(3){background:#d4f1df}h2{margin-top:30px}small{color:#446658}</style>
    <header>HARRY　 /　 V9.6　·　本机计算<h1>潜力精选历史检验</h1>"""
    doc+=f"原始日线 {a['first']} 至 {a['through']}　·　{a['symbols']} 个代码　·　{a['sessions']} 个交易日<br>逐年检验 {result['start']} 至 {result['end']}</header>"
    doc+='<h2>扣费后是否盈利</h2>'+make('方案 平仓笔数 胜率 累计收益 最大回撤 平均仓位 无成本 双倍成本 亏损≥10%笔',[[label,t['closed']]+[pc(t[k]) for k in ('win','total','dd','exp','noCost','doubleCost')]+[t['losses']] for g,label in groups for t in [models[g]]])
    doc+='<h2>锁定信号后的涨跌</h2>'+make('方案 次日样本 上涨率 涨≥3% 涨≥5% 跌≥5% 次日平均 三日平均 五日平均 四板命中/样本 入场命中',[[label,t['n']]+[pc(t[k]) for k in ('up','plus3','plus5','minus5','mean1','mean3','mean5')]+[str(t['hits4'])+' / '+str(t['eligible4']),t['entered4']] for g,label in groups for t in [models[g]]])
    doc+='<p>次日及多日涨跌从信号日收盘起算，不代表能够买入。四板要求下一交易日起连续四日收于估算涨停价。</p>'
    doc+='<h2>训练隔离与年度收益</h2>'+make('年份 最后训练信号 训练样本 固定形态 滚动单只 潜力精选 连板排序',[[y,h['lastTrain'],h['n']]+[pc(models[k]['years'][y]) for k,label in groups] for y,h in result['folds'].items()])
    doc+='<h2>旧研究报告，仅供参照</h2><p>2013 年至 2026 年 12 月 25 日。V9.4 的 94T 胜率 42.47%，累计 −20.98%，最大回撤 35.08%。V9.5 的 95P 胜率 43.82%，累计 −6.75%，最大回撤 18.05%。日期、选股、仓位及成交规则可能有差异。</p>'
    doc+=f"<h2>数据和规则</h2><p>保留 {a['rows']} 行。串档排除 {a.get('wrong_code',0)} 行，异常 {a.get('invalid',0)} 行，冲突 {a.get('conflict',0)} 行，重复 {a.get('duplicate',0)} 行。不能据此证明没有整股或整日缺失。</p>"
    doc+='<p>仅有量价、ST 和停牌记录，未补造历史总市值、行业或新闻。每年用此前至多五年，隔离最后五个交易日。开盘区间 −2% 到 +3%，每笔前日净值 1/15，单边成本 0.25%，收盘风控触发后下一日尝试退出，通常不超过五个交易日。内部缺价冻结，样本提前结束归零压力处理。价格和涨停估算可能有误，实际成交受流动性、滑点和整手限制。已知案例参与设计，不能据此保证未来收益。</p><small>报告只保存在本机。需要核对结果时只需提供同目录的 v96-history.json。</small></html>'
    return doc

def check():
    r=(1000,1040,990,1030,1000,2000000,20000000,1,0,1)
    a={'p':1000,'stop':960,'code':'sh600000'}
    assert admissible(r,a) and not admissible((1040,)+r[1:],a)
    assert not good(r[:8]+(1,1)) and not codeof('sh.688888') and codeof('sz.001311')=='sz001311'
    assert not window('2026-12-30',dt.datetime(2026,12,31,9,15,tzinfo=CN))
    for d,nxt in [('2026-12-31','2027-01-04'),('2027-01-08','2027-01-11'),('2027-02-04','2027-02-15'),('2027-09-30','2027-10-08')]:
        end=dt.datetime.fromisoformat(nxt+'T09:15:00+08:00')
        assert window(d,end-dt.timedelta(seconds=1)) and not window(d,end)
    assert not window('2027-01-01',dt.datetime(2027,1,1,16,tzinfo=CN))
    ds=['2026-01-0'+str(i) for i in range(1,8)]
    t=Tape({d:r[:4]+((1030 if i>1 else 1000),)+r[5:] for i,d in enumerate(ds)})
    t.align(ds,{d:i for i,d in enumerate(ds)})
    obj=(ds,{'sh600000':t},{},[.5]*7,set(),{})
    test=simulate(obj,{0:[a]},0)
    assert test['closed']==1 and test['win']==100 and abs(test['total']-100*(1.03*.9975/1.0025-1)/15)<.001 and 0<test['dd']<.02,test
    assert abs(forward(t,0,1)-.03)<1e-6
    ledger={'locks':{ds[-1]:{'date':ds[-1],'picks':[],'alerts':[]}}}
    assert daily(obj,'',{},dt.datetime.now(CN),ledger)['locks']==ledger['locks']
    import tempfile
    with tempfile.TemporaryDirectory() as folder:
        f=Path(folder)/'tx.zip'
        with zipfile.ZipFile(f,'w') as arc:
            arc.writestr('tx/sh.600217.csv','date,code,open,high,low,close,preclose,volume,amount,turn,tradestatus,isST\n2010-01-04,sh.600216,10,11,10,11,10,1000,10101,1,1,0\n2010-01-05,sh.600217,10,11,10,11,10,1000,10101,1,1,0\n')
        audit=C.Counter();fixture=list(histories(f,audit))
        assert audit['wrong_code']==1 and len(fixture)==1 and good(fixture[0][1]['2010-01-05'])
    rec=dict(date=ds[0],picks=[dict(a,name='test')],alerts=[])
    assert review(obj,rec)[0]['close']==3 and review(obj,rec)[0]['possible']
    print('V9.6 simulator checks passed')
def main():
    if '--test' in sys.argv:check();return
    audit=C.Counter()
    if '--sample' in sys.argv or '--daily' in sys.argv:
        seq,page,names=public();data=build(seq,audit)
        if '--sample' in sys.argv:
            result=research(data,audit,False);print('V96RESULT '+plain(result),flush=True)
            assert '潜力精选' in local_report(result)
            print('daily schema',len(public_meta(page,data[0][-1])[0]),'shortlist',len(data[2][len(data[0])-1]))
            print('V96DAY '+plain(daily(data,page,names,dt.datetime.now(CN),{'version':'9.6'})))
        else:
            path=ROOT/'v96-ledger.json'
            old=json.loads(path.read_text('utf8')) if path.exists() else dict(version='9.6')
            path.write_text(plain(daily(data,page,names,dt.datetime.now(CN),old))+'\n',encoding='utf8')
        return
    src=Path(sys.argv[1]).expanduser() if len(sys.argv)>1 else Path.home()/'Desktop/STOCK/BS_History/tx'
    if not src.exists() and src.with_suffix('.zip').exists():src=src.with_suffix('.zip')
    if not src.exists():raise SystemExit('找不到 BS_History/tx 或 tx.zip，请核对 STOCK 文件夹')
    dest=Path.cwd()/('V96_'+dt.datetime.now().strftime('%Y%m%d_%H%M%S'))
    print('只读扫描历史日线，预计需要数分钟',flush=True)
    data=build(histories(src,audit),audit)
    result=research(data,audit,True)
    dest.mkdir(exist_ok=False)
    (dest/'v96-history.json').write_text(plain(result),encoding='utf8')
    with (dest/'年度比较.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['检验年度','训练信号截止','训练样本','固定形态收益%','滚动一只%','潜力精选%','连板观察%'])
        for y,h in result['folds'].items():w.writerow([y,h['lastTrain'],h['n']]+[t['years'][y] for t in result['models'].values()])
    output=dest/'V96_Report.html'
    output.write_text(local_report(result),encoding='utf8')
    print('全期检验完成，结果保存在',dest)
    if sys.platform=='darwin':
        import subprocess
        subprocess.run(['/usr/bin/open',str(output)],check=False)
if __name__=='__main__':main()
