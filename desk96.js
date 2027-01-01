/* STOCK | presentation only. Falls back to the original site if this asset is missing. */
(()=>{
'use strict';
const root=document.querySelector('body>main'), last=o=>Object.keys(o||{}).sort().pop(), d=last(F92.days), m=F92.days[d],total=m.up+m.flat+m.down;
if(!root||!total)return;
const safe=v=>String(v??'待核').replace(/[&<>"']/g,x=>'&#'+x.charCodeAt(0)+';');
const css=document.createElement('style');
css.textContent=`
body{background:#f4f6f2}
#desk,#rail{max-width:1100px;margin:auto;padding:0 26px;color:#183c36;font:15px/1.65 system-ui,"PingFang SC",sans-serif;font-variant-numeric:tabular-nums}
#desk a,#rail a{text-decoration:none;font-weight:600}
#desk a:focus-visible,#rail a:focus-visible,#desk summary:focus-visible{outline:3px solid #a07524;outline-offset:3px}
body.hub>main,body.hub #rail,body:not(.hub) #desk,body.hasDesk>main>header,body.hasDesk>main>.note,body.hasDesk>main>#v96-entry,body.hasDesk>main>#tabs{display:none!important}
body.hasDesk>main{padding-top:0}
#rail .line,#desk .line,.hbar,.hlinks{display:flex;align-items:center;gap:15px;flex-wrap:wrap}
#rail .line,#desk .line{padding:22px 0;justify-content:space-between}
#rail .line{border-bottom:1px solid #d9e3dc}
#desk .brand,#rail .brand{font-weight:750;font-size:20px;display:flex;align-items:center;gap:10px;letter-spacing:.03em}
#desk .hz-credit{display:block;white-space:nowrap;color:#526c63;font:500 11px/1.5 "Avenir Next",system-ui,sans-serif;letter-spacing:.045em}
#desk .hz-credit span{margin-left:3px;font:italic 500 clamp(19px,2.2vw,22px)/1.35 "Snell Roundhand","Apple Chancery","Segoe Script","Palatino Linotype",Georgia,serif;letter-spacing:0;color:#125846}
#desk svg,#rail svg{display:block;width:23px;height:23px;flex:none}
#desk .mark,#rail .mark{display:grid;place-items:center;color:#ccf0b0;background:#104c40;border-radius:11px;width:36px;height:36px}
.hlinks a{font-size:14px;color:#37645c}
#desk .market{background:linear-gradient(110deg,#103c36,#18524b);color:white;padding:27px 32px;border-radius:20px;display:grid;grid-template-columns:1fr 1.1fr;gap:40px;align-items:center}
#desk .eyebrow{color:#c6ddd4;font-size:13px;letter-spacing:.05em}
#desk .market h1{font-size:clamp(26px,4vw,35px);line-height:1.3;margin:9px 0;font-weight:650}
#desk .market a{font-size:14px;color:#d2efaa}
#desk .meter{display:flex;border-radius:6px;overflow:hidden;gap:3px;height:10px;margin:16px 0 10px}
#desk .hbar{justify-content:space-between;gap:6px}
#desk .value{font-size:28px;font-weight:630}
#desk .dot{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px}
#desk h2{font-size:19px;margin:25px 0 12px}
#desk .three{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
#desk .tile,#desk .row{border:1px solid #dbe5dd;background:white;border-radius:17px;min-width:0}
#desk .tile{padding:20px;display:flex;flex-direction:column;gap:10px;color:#173f37}
#desk .tile:hover,#desk .row:hover{border-color:#83a899;box-shadow:0 4px 13px #12382c08}
#desk .tile strong{font-size:21px;line-height:1.4}
#desk .ico{display:grid;place-items:center;width:42px;height:42px;border-radius:13px;background:#e1f2e6;color:#23694e}
#desk .tile:nth-child(2) .ico{background:#faf0dc;color:#956221}
#desk .tile:nth-child(3) .ico{background:#e8eef8;color:#355d8d}
#desk .tag{font-size:12px;color:#855524;background:#fff1d8;padding:3px 9px;border-radius:12px}
#desk .desc,#desk .sub{color:#587069;font-weight:400;font-size:14px}
#desk .desc{flex:1}
#desk .foot{display:flex;justify-content:space-between;border-top:1px solid #e4ebe6;padding-top:12px;font-size:13px;color:#15624d}
#desk .rows{display:grid;grid-template-columns:1fr 1fr;gap:12px;align-items:start}
#desk .row{padding:17px 20px}
#desk .title{font-weight:650;font-size:17px;display:flex;gap:11px;align-items:center;margin-bottom:7px}
#desk .num{font-size:12px;letter-spacing:.08em;color:#59897b}
#desk .quick{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
#desk .quick a{color:#236254;font-size:13px;background:#edf5ef;border-radius:8px;padding:6px 11px}
#desk .quick a:hover,#desk .tile:hover .foot{color:#073e31;text-decoration:underline}
#desk summary{cursor:pointer;color:#205d50;font-size:14px;margin-top:10px}
#desk .fine{color:#63766e;font-size:13px;margin:20px 0 36px}
body.hub #desk .row details[open]{display:block}
@media(max-width:740px){#desk,#rail{padding:0 14px}#desk .market{grid-template-columns:1fr;padding:20px;gap:13px}#desk .three,#desk .rows{grid-template-columns:1fr;gap:10px}#desk .tile{padding:16px;display:grid;grid-template-columns:40px 1fr;gap:6px 12px}#desk .tile .hbar{display:contents}#desk .tile .ico{grid-column:1;grid-row:1/3}#desk .tile strong{font-size:18px;grid-column:2;grid-row:1}#desk .tile .desc,#desk .tile .foot{grid-column:2}#desk .tile .tag{grid-column:2;grid-row:2;justify-self:start}#desk .tile .foot{padding-top:7px}#desk .brand,#rail .brand{font-size:17px}#desk .line,#rail .line{gap:9px;padding:15px 0}.hlinks{gap:12px}#desk .meter{margin:7px 0}#desk .hbar{font-size:13px}#desk .market h1{margin:5px 0}#desk h2{margin:18px 0 10px}#desk .row{padding:15px}body.hasDesk main .cards{grid-template-columns:1fr}body.hasDesk main section{max-width:100%;overflow-wrap:anywhere}body.hasDesk main select{max-width:100%}}
`;
const icon=p=>'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+p+'"/></svg>';
const wave=icon('M2 17l6-7 5 4 8-10m-6 0h6v6M3 21h18');
const glyph=[icon('M21 12a9 9 0 1 1-9-9m5 9a5 5 0 1 1-5-5m0 5 9-9m-4 0v4h4'),icon('M5 3v18m-3-6h6V9H2v6M13 1v20m-3-9h6V5h-6v7m10-4v14m-2-4h4v-6h-4v6'),icon('M9 4H5v17h14V4h-4M9 2h6v5H9zM8 14l3 3 5-6')];
const brand='<span class="mark">'+wave+'</span><span>沪深盘后观察<small class="hz-credit" lang="en">Developed by <span>Harry Zheng</span></small></span>';
const links=kv=>'<div class="quick">'+kv.map(([t,url])=>'<a href="'+url+'">'+t+'</a>').join('')+'</div>';
const top='<div class="hlinks"><a href="./yijing.html">易经与行业研究</a><a href="/stock-daily/pk.html">比赛中心</a><a href="#kline">K 线分析</a><a href="#guide">新手讲解</a><a href="#ask">问答助手</a></div>';
const txt=['今日潜力股','妖股启动观察','昨日复盘'],href=['./v96.html#picks','./v95-watch.html','./v96.html#review'];
function tile(i,subtitle,stamp){return '<a class="tile" href="'+href[i]+'"><span class="hbar"><span class="ico">'+glyph[i]+'</span>'+(i===0?'<span class="tag">V9.6 实验模型</span>':'')+'</span><strong>'+txt[i]+'</strong><span class="desc" id="desc'+i+'">'+safe(subtitle)+'</span><span class="foot"><span id="stamp'+i+'">'+safe(stamp)+'</span><span>查看 →</span></span></a>'}
const row=(i,t,info,body)=>'<div class="row"><div class="title"><span class="num">0'+i+'</span>'+t+'</div><div class="sub">'+safe(info)+'</div>'+body+'</div>';
const desk=document.createElement('div'),rail=document.createElement('div');
desk.id='desk';rail.id='rail';
const bar=[['上涨',m.up,'#fa9986'],['平盘',m.flat,'#b3c6bd'],['下跌',m.down,'#7cd6b0']];
const phase=src.daily[d]?.phase, day95=last(F95.days), f=F95.days[day95];
const all=keys.map((x,j)=>[x==='home'?'旧版对照 · 原每日精选':names[j],x==='home'?'#legacy':'#'+x]);
desk.innerHTML='<div class="line"><div class="brand">'+brand+'</div>'+top+'</div>'+
'<div class="market"><div><div class="eyebrow">北京时间　'+safe(d)+'　·　收盘行情</div><h1>市场情绪 · '+safe(phase)+'</h1><a href="#brief92">查看今日市场复盘 →</a></div><div><div class="hbar"><span>主板样本上涨占比</span><b class="value">'+(100*m.up/total).toFixed(2)+'%</b></div><div class="meter">'+bar.map(([t,n,c])=>'<span style="flex:'+n+';background:'+c+'"></span>').join('')+'</div><div class="hbar">'+bar.map(([t,n,c])=>'<span><i class="dot" style="background:'+c+'"></i>'+t+' '+n+'</span>').join('')+'</div></div></div>'+
'<h2>旧版观察与复盘</h2><div class="three">'+tile(0,'正在核对盘后锁定记录…','每日 0–3 只')+tile(1,'九阳、西安、一鸣、峨眉山四类形态。'+(f?'最新记录 '+f.cards.length+' 个观察案例。':''),day95||'四型观察')+tile(2,'按原始锁定名单，核对次日开盘、最高、最低和收盘。','按交易日核对')+'</div>'+
'<h2>市场与研究</h2><div class="rows">'+
row(4,'热点板块与政策新闻','新闻检查时间　'+(N91.at||'待更新'),links([['板块与市场','#brief92'],['重要新闻','#news91'],['政策风向','#pol91'],['个股公告','#stocks91']]))+
row(5,'风险预警','风险观察截至 '+(F94.latest||'待核')+'，查看形态风险和落选原因。',links([['风险预警','#v94'],['形态与止损','#v95'],['筛除原因','./v96.html#daily']]))+
row(6,'模拟账户与模型排名','比较胜率、收益和回撤。不同检验期分开看。',links([['模型成绩单','#score92'],['模拟账户','#history'],['同条件对比','./v96.html#study'],['新闻实验','#sim91']]))+
row(7,'历史版本与研发中心','保留历代模型、历史回测及原始观察名单。',links([['股票报告合集（含每日5只）','/stock-daily/hub.html'],['旧版对照','#legacy'],['AI 学习中心','#v90'],['历史检验','./v96.html#study']])+'<details><summary>展开全部版本与工具</summary>'+links(all.concat([['四型观察','./v95-watch.html'],['V9.6 实验模型','./v96.html']]))+'</details>')+
'</div><p class="fine">仅作模拟研究。V9.6 历史检验亏损，观察名单不代表买入建议。各模块以页面标注日期为准。</p>';
rail.innerHTML='<div class="line"><a class="brand" href="#home">← 返回首页</a>'+top+'</div>';
document.head.append(css);root.before(desk,rail);
function route(){
 const k=location.hash.slice(1);
 document.body.classList.toggle('hub',!k||k==='home');
 if(k&&k!=='home')rail.querySelector('.brand').textContent='← 首页　/　'+(k==='legacy'?'旧版对照':names[keys.indexOf(k)]||'报告');
 window.scrollTo(0,0)
}
route();document.body.classList.add('hasDesk');window.addEventListener('hashchange',route);
const set=(id,t)=>document.getElementById(id).textContent=t;
async function ledger(){
 let ctrl=new AbortController(),timer=setTimeout(()=>ctrl.abort(),8000);
 try{
 let r=await fetch('./v96-ledger.json',{cache:'no-store',signal:ctrl.signal});
 if(!r.ok)throw Error();
 let b=await r.json(),k=last(b.locks),p=b.locks[k],rev=last(b.reviews);
 if(!p)throw Error();
 set('stamp0',k+' · 已锁定');
 set('desc0',k!==d?'当日行情与锁定日期不同，请核对日期。':p.picks.length?'已锁定 '+p.picks.length+' 只 · '+p.picks.map(v=>v.name).join('、'):p.width<36?'今日 0 只。上涨占比低于 36%，暂停精选。':'今日 0 只。暂无符合条件的精选。');
 if(rev){let rows=b.reviews[rev].filter(x=>x.group==='精选'&&Number.isFinite(x.close));set('stamp2',rev+' · 信号日');set('desc2',rows.length?'次日上涨 '+rows.filter(x=>x.close>0).length+' / '+rows.length+' 只，查看逐只表现。':'上次没有可计算的精选结果。')}else{set('desc2','首份锁定记录尚无次日结果。预警与精选分开统计。');set('stamp2','等待下一交易日')}
 }catch{set('desc0','锁定数据暂未读到，请进入详情核对。')}finally{clearTimeout(timer)}
}
ledger();
})();
;(()=>{if(document.getElementById('harry97'))return;
const host=document.createElement('div');host.id='harry97';
const market=document.querySelector('#desk .market');
if(market)market.before(host);else{const main=document.querySelector('body>main');if(!main)return;main.before(host);const route=()=>host.hidden=!!location.hash&&location.hash!=='#home';route();addEventListener('hashchange',route)}
const old=document.querySelector('#desk a[href*="v97.html"]')?.parentElement?.parentElement;if(old?.querySelector('strong')?.textContent.startsWith('V9.7'))old.remove();
const panel=host.attachShadow({mode:'open'});panel.innerHTML="<style>\n*{box-sizing:border-box}:host{display:block;margin:auto;max-width:1100px;padding:0;background:transparent;color:#153e39;font:16px/1.65 system-ui,\"PingFang SC\",sans-serif}header,section{padding:clamp(16px,3vw,32px);border-radius:20px;background:white;margin:16px 0}header{background:#103f3d;color:#fff}header small{color:#a1e4ce}h1,h2,h3,p{margin:0 0 10px}h1{font-size:clamp(26px,5vw,38px)}h2{font-size:22px}nav{display:flex;gap:7px;flex-wrap:wrap}a,select{background:#e1eee9;padding:9px 12px;color:#105c4e;text-decoration:none;border-radius:9px;font-weight:600;border:0;font-size:15px}a:hover,a:focus{background:#b9e5d9}.line{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;align-items:center}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(265px,100%),1fr));gap:12px}article{border:1px solid #dfeae7;padding:15px;border-radius:14px}small,.sub{color:#536963;font-size:14px}.warn{background:#fff4dc;color:#78420f;padding:12px;border-radius:9px}.scroll{overflow:auto;margin:10px 0}table{border-collapse:collapse;white-space:nowrap;font-size:14px;width:100%;font-variant-numeric:tabular-nums}td,th{border-bottom:1px solid #e2ebe7;padding:10px;text-align:right}th{background:#edf5f2}td:first-child,th:first-child{position:sticky;left:0;background:#f7faf8;text-align:left}summary{cursor:pointer;font-weight:600;padding:10px 0}b{color:#00725a}section:target{outline:2px solid #13987b}\n\n:host{margin:0 auto 20px}header{background:#103f3d;padding:18px 22px;border-radius:18px 18px 0 0;margin:0}header h2{margin:0;font-size:22px}header small{display:block;font-size:13px}#status{font-size:14px;color:#d6f7ed}\n.controls{background:white;padding:12px 18px}#lists{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:#d7e5df}section{border-radius:0;margin:0;padding:16px;min-width:0}section h2{font-size:17px;margin:0}section b{font-size:13px}.grid{display:flex;flex-direction:column;font-size:14px}article{padding:10px}article h3{font-size:16px}details{background:white;padding:0 16px;border-top:1px solid #e4ede7}summary{color:#105c4e}#study,#review{padding:6px 0 14px}details:last-child{border-radius:0 0 16px 16px}button{font:inherit;color:#105c4e;border:0;background:#e1eee9;padding:8px;border-radius:8px;cursor:pointer}select{max-width:100%}@media(max-width:740px){#lists{grid-template-columns:1fr}header,section{padding:12px 14px}header h2{font-size:19px}section p{margin:2px 0}.controls{padding:10px 14px}article{max-width:100%}}\n</style><header><h2>V9.7 · 震仓与破位观察</h2><div id=\"status\" aria-live=\"polite\">正在读取锁定记录…</div><small>独立实验 · 三组历史模拟均亏损，仅供观察</small></header><div class=\"controls\"><div class=\"line\"><label for=\"days\">查看锁定日</label><select id=\"days\"><option>等待首次锁定</option></select></div><div id=\"note\" class=\"sub\"></div></div><div id=\"lists\"></div><details><summary>锁定复盘　·　第 1、3、5、10 日</summary><section id=\"review\"><div id=\"result\"></div><p class=\"sub\">以信号收盘为基准，按市场交易日计算。网站用原始价格，除权可能影响结果。— 表示尚未到期或数据不全。涨幅不等于模拟交易收益。</p></section>\n</details><details><summary>回测对比与新手讲解</summary><section id=\"study\"><div id=\"stats\"></div>\n<p>金健米业 · 2026 年 8 月 11 日进入震仓组，12、13 日进入潜伏组。14 日收盘 5.87 元，仍在 5.80 元支撑之上，但估计破位率 34.32%，未通过过滤。17 日高开 7.67%，超出模拟准入范围。本例参与了规则设计，不能用它证明预测有效。</p>\n<details><summary>新手讲解 · 如何理解风险和收益？</summary>\n<p>先找放量突破前 20 日高点、距涨停 3–12 日、股价 5–20 元的主板股票。支撑取涨停开盘与前平台高点中的较高者。用板后成交峰值衡量缩量。量价不能证明有人洗盘。</p>\n<p>未来五天任一收盘低于支撑 2% 以上或较信号跌至少 6% 算破位。没有破位且第五天收涨至少 3% 算修复。其他为未定向。按离支撑距离、缩量、收盘位置、放量和新低等六项分组，历史频率用本组总体 40 个等效样本平滑。破位率高于组均值则过滤，再按修复率减破位率排序。估计值并非个股的确定概率。</p>\n<p>2010 年起每年用过去三年训练，剔除不足五日的标签。旧版复用原始信号。每组独立模拟，最多 15 仓，每笔最多 1/15，次日开盘在 −2% 至 +3% 范围内、未触及止损且可交易才入场。单边成本 0.25%，收盘触发止损、12% 止盈或 8% 回撤后次日尝试退出，通常第五日收盘退出。停牌与跌停可能延后。仓位差异影响回撤。</p>\n<p>历史缺逐日总市值，未套用实时市值筛选。线上只锁定可核实名称、价格、非 ST 且总市值不超过 100 亿的股票，缺失不补猜。网站日线缺历史 ST 和除权标记，线上与回测有差异。锁定窗口为收盘 15:15 至下一交易日 09:15 前（北京时间），未收到数据不补造。2027 年起沿用截至 2026-12-25 的参数，直至另行训练。</p></details></section>\n</details>";

const $=id=>panel.getElementById(id),names=['今日潜力股','妖股潜伏观察','疑似最后震仓'],ids=['picks','watch','shake'],info=['已转强 · 最多 3 只','缩量回调，等待确认 · 最多 15 只','回落 2%–6%，可能继续跌 · 最多 10 只'],esc=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;'),pct=x=>x==null?'—':x.toFixed(2)+'%',price=x=>(x/100).toFixed(2);
function table(head,rows){return '<div class="scroll"><table><thead><tr>'+head.map(x=>'<th>'+x+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map(x=>'<td>'+esc(x)+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>'}
function render(b,d){
let a=b.locks[d],rev=b.reviews[d]||{},rows=[];
$('note').textContent=a?'锁定于 '+a.time+' · 行情 '+a.valid+' 只 · 资料未核实 '+a.missing+' 只 · 参数 '+a.year:'暂无事前锁定，请勿将历史回测当成今日名单';
$('lists').innerHTML=names.map((n,i)=>{
let g=a?.groups[i]||[];
return '<section id="'+ids[i]+'"><div class="line"><h2>'+n+'</h2><b>'+(a?g.length+' 只':'待锁定')+'</b></div><p class="sub">'+info[i]+'</p><div class="grid">'+(g.map(x=>{
let r=rev[x.code]||{};rows.push([x.name,n,...[1,3,5,10].map(h=>pct(r[h])),r.outcome||'—']);
return '<article><h3>'+esc(x.name)+' <small>'+esc(x.code.slice(2))+'</small></h3>收盘 '+price(x.p)+' 元　'+pct(x.change)+'<br>支撑 '+price(x.base)+' 元 · 板后 '+x.age+' 日<br>成交量为前期峰值的 '+pct(x.vol)+'<br><small>同类 '+x.n+' 例 · 平滑后五日估计</small><br>修复 '+pct(x.rise)+'　破位 '+pct(x.fall)+'</article>'}).join('')||(a?'本日没有通过筛选的股票。':'等待首次有效记录。'))+'</div></section>'}).join('');
$('result').innerHTML=rows.length?table(['股票','名单','次日','3 日','5 日','10 日','五日判定'],rows):'所选日期暂无可复盘股票。'
}
async function get(f){let r=await fetch(f,{cache:'no-store'});if(!r.ok)throw Error();return r.json()}
function jump(){}
render({locks:{},reviews:{}},'');
get('v97-ledger.json').then(b=>{
let days=Object.keys(b.locks).sort().reverse();$('status').textContent='行情截至 '+(b.through||'等待同步')+' · 最近锁定 '+(days[0]||'暂无')+(b.pending?' · '+b.pending.date+' 有 '+b.pending.count+' 只资料待核':'');
if(days.length){$('days').replaceChildren(...days.map(d=>new Option(d,d)));$('days').onchange=()=>render(b,$('days').value);render(b,days[0])}
let prev=days.find(d=>d<b.through&&b.locks[d].groups.some(g=>g.length));
if(prev){let btn=document.createElement('button');btn.textContent='查看上次有名单的复盘 · '+prev;btn.onclick=()=>{$('days').value=prev;render(b,prev);$('review').scrollIntoView()};$('review').prepend(btn)}
jump()}).catch(()=>$('status').textContent='锁定记录读取失败，请刷新重试');
get('study97.json').then(s=>{
let map={'95P':'V9.5 严选 P','95Y':'V9.5 预警 Y','96':'V9.6 实验精选'};
$('stats').innerHTML='<p>'+s.start+' 至 '+s.last+' · 14 个年度窗口</p><p class="warn">过滤减少了破位样本，但没有提高震仓组交易胜率。提前发现不代表能够买入。</p>'+table(['独立组别','信号','平仓','胜率','净收益','最大回撤','平均仓位','次日四板','可入场四板','提前1–5日'],Object.entries(s.models).map(([k,x])=>[map[k]||k,x.signals,x.closed,pct(x.win),pct(x.total),pct(x.dd),pct(x.exp),x.hits4,x.entered4,x.lead5]))+'<p class="sub">四板按连续四个涨停的首日计，提前 1–5 日按事件去重。手机可横滑表格。</p>'+table(['震仓样本','可判断','五日破位','五日修复'],['震仓未过滤',names[2],'震仓被排除'].map(k=>[k,s.models[k].mature,pct(s.models[k].broken),pct(s.models[k].repair)]));jump()
}).catch(()=>$('stats').textContent='回测表加载失败')
})();

;(()=>{
if(document.getElementById('e-paper'))return
const anchor=document.querySelector('#harry97')||document.querySelector('#desk .market')||document.querySelector('body>main')
if(!anchor)return
const host=document.createElement('div');host.id='e-paper';anchor.before(host)
if(!host.closest('#desk')){const route=()=>host.hidden=!!location.hash&&location.hash!=='#home';route();addEventListener('hashchange',route)}
const el=host.attachShadow({mode:'open'})
el.innerHTML=`<style>
:host{display:block;max-width:1160px;margin:16px auto;color:#153847;font:14px/1.6 system-ui,sans-serif}:host([hidden]){display:none}
section{background:white;border:1px solid #ccdeda;border-radius:17px;padding:clamp(12px,2vw,23px);text-align:left}
header,.row{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;align-items:center}
b{font-size:19px}small,p{color:#506974;font-size:13px;margin:5px 0}em{font-style:normal;background:#dff5ec;color:#12614a;padding:3px 10px;border-radius:9px}
.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:9px;margin:12px 0}
article{padding:11px;background:#f2f7f8;border-radius:11px;font-variant-numeric:tabular-nums}
strong{display:block;font-size:21px}summary{color:#006863;cursor:pointer;font-weight:650;padding:6px 0}details{border-top:1px solid #dae6e6;padding-top:4px}
select{padding:6px;border-radius:6px;background:white;color:#173e45}h4{margin:12px 0 2px}a{color:#006863}
@media(max-width:760px){.grid{grid-template-columns:1fr 1fr}article{padding:8px}strong{font-size:18px}}
.bright{margin:12px 0;padding:13px;background:#fff9eb;border:1px solid #eed9aa;border-radius:12px}.bright b{font-size:16px;color:#724008}.winner{padding-top:10px;margin:9px 0;border-top:1px solid #eed9aa}.winner strong{color:#ad381d;font-size:18px}</style><section><header><b>E组模拟实验中心</b><em>2027 上半年 · 仅模拟</em></header><div id="content">正在核对模拟账本…</div></section>`
const out=el.querySelector('#content'),esc=x=>String(x).replace(/[&<>"']/g,s=>'&#'+s.charCodeAt(0)+';'),money=x=>x.toLocaleString('zh-CN',{minimumFractionDigits:2,maximumFractionDigits:2}),pct=x=>(x*100).toFixed(2)+'%'
const titles=['E1 波动率＋相关性','E2 中盘组','E3 中盘增配','E4 组合组']
function bright(row,i){
 const stocks=new Map()
 for(const [k,a] of (row?.accounts||[]).slice(0,3).entries()){
  for(const [c,z] of Object.entries(a.book)){
   if(!stocks.has(c))stocks.set(c,{c,name:z.name,lines:[],cost:0,value:0})
   const x=stocks.get(c)
   if(a.events.some(s=>s.startsWith(c+' 缺报价'))||!(z.price>0&&z.units>0&&z.cost>0)){x.skip=true;continue}
   x.cost+=z.cost;x.value+=z.units*z.price/100;x.price=z.price/100
   x.lines.push('E'+(k+1)+' · '+esc(z.date)+' 买入 · 持有 '+(i-z.start+1)+' 个交易日')
  }
 }
 const valid=[...stocks.values()].filter(x=>!x.skip&&x.cost>0)
 for(const x of valid)x.gain=x.value*.9975/x.cost-1
 const hot=valid.filter(x=>x.gain>=.05-1e-12).sort((a,b)=>b.gain-a.gain||a.c.localeCompare(b.c))
 const info=!stocks.size?'暂时空仓，模拟买入后开始跟踪。':!valid.length?'持仓报价待补齐，暂停排名。':!hot.length?'暂无持仓达到 5%。':hot.length+' 只达标，按收益率展示前 3 名。'
 return '<div class="bright"><div class="row"><b>表现亮眼的股票</b><small>'+esc(row?.day||'等待首笔持仓')+'</small></div><p>'+info+(stocks.size>valid.length?' 已排除 '+(stocks.size-valid.length)+' 只缺少有效报价的股票。':'')+'</p>'+
 hot.slice(0,3).map(x=>'<div class="winner"><div class="row"><b>'+esc(x.name)+' <small>'+esc(x.c.slice(2))+'</small></b><strong>'+(x.gain>=.10-1e-12?'重点关注 · ':'')+'+'+pct(x.gain)+'</strong></div>收盘 '+money(x.price)+' 元 · 估算净浮盈 '+money(x.value*.9975-x.cost)+' 元<p>'+x.lines.join('<br>')+'</p></div>').join('')+
 '<small>持仓估算净收益率 ≥5% 上榜，≥10% 重点标记。按收盘价估算，扣双边费用。E1–E3 同股按投入合并，E4 跟随仓不重复计。仅供复盘。</small></div>'
}
fetch('./paper-e.json',{cache:'no-store'}).then(r=>{if(!r.ok)throw Error();return r.json()}).then(({days,log})=>{
 const last=log.at(-1),next=days[log.length],cn=new Date(Date.now()+28800000).toISOString(),late=next&&cn>next+'T18:00'
 const start=titles.map(()=>({cash:100000,nav:100000,change:0,dd:0,book:{},events:[]}))
 const status=!next?'已结束 · 期末估值':late?'等待 '+next+' 完整行情或同步，请检查更新':!last?'等待首个交易日 '+next:'下一记账日 '+next
 const cards=a=>a.map((x,i)=>`<article><div>${titles[i]}</div><strong>¥${money(x.nav)}</strong>累计 ${pct(x.nav/1e5-1)}<p>当日 ${money(x.change)} 元<br>最大回撤 ${pct(x.dd)}<br>仓位 ${pct(1-x.cash/x.nav)}</p></article>`).join('')
 out.innerHTML=`<p>${last?'已记账至 '+esc(last.day)+' · ':''}${esc(status)} · ${log.length}/${days.length} 个交易日</p>
 ${bright(last,log.length-1)}
 <div class="grid">${cards(last?.accounts||start)}</div>
 <p>每户初始 10 万元 · 月末锁定，次日开盘模拟 · 首次计划 1 月 29 日锁定</p>
 <details><summary>查看锁定名单、持仓与逐日复盘</summary>
 <div class="row">复盘日期 <select aria-label="复盘日期">${log.length?log.map((r,i)=>'<option value="'+i+'">'+esc(r.day)+'</option>').reverse().join(''):'<option>尚未开始</option>'}</select></div><div id="review"></div></details>
 <details><summary>四个账户怎么比？数据有哪些限制？</summary>
 <p>E1 按波动率分配，相关性达到 0.65 时新仓减半，最多 9 只。E2 再限定估算总市值大于 100 亿且不超过 300 亿元。E3 在同一中盘范围内最多 3 只，建仓预算 60%，每只最多占买前净值 20%，保留相关性折扣。E4 初始用 7.5 万跟随 E1，2.5 万跟随 E2，分账持有，不再平衡。</p>
 <p>主板按低波动、低换手排序，趋势缩量符合后取前 3 名，再过滤财务和高风险。月末收盘锁定，最迟次个交易日北京时间 09:15，错过不补选。次日开盘须在 5–20 元且跳空在 −2% 至 +3%。持有 60 个交易日后尝试开盘退出。买卖各扣 0.25%，允许零碎份额，不借钱。期末按收盘估值。</p>
 <p>采用网站日线、当前名称过滤 ST，成交额按收盘价估算。股本和财务筛查参考 2024 年报，财务未知保留。换手按 2026 年 12 月 25 日估算流通股本计算。股本变化、停牌、缺价、除权分红及实际成交限制可能造成偏差。沪深300缺失时用主板等权近似。六个月结果不能证明年化达标。</p>
 <a href="./paper-e.json">查看原始账本</a></details>`
 const sel=el.querySelector('select'),review=el.querySelector('#review')
 function draw(){
  const i=Number(sel.value),r=log[i]
  if(!r){review.textContent='四户均为空仓。首次记账后可按日期查看，不补填过去的交易。';return}
  const lock=log.slice(0,i+1).reverse().find(z=>days[days.indexOf(z.day)+1]?.slice(0,7)!==z.day.slice(0,7)&&z.day!==days.at(-1))
  review.innerHTML=bright(r,i)+'<p>'+esc(r.status)+' · 北京时间 '+esc(r.stamp.slice(0,16).replace('T',' '))+'</p>'+
  (lock?'<h4>最近调仓日 '+esc(lock.day)+'</h4>'+esc(lock.status)+
  (lock.picks.map(x=>'<p>'+esc(x.name+' '+x.code)+' · '+money(x.close/100)+' 元 · 约 '+x.cap.toFixed(1)+' 亿 · '+esc(x.reason||(x.cap>100&&x.cap<=300?'E1、E2、E3 候选':'仅 E1 候选'))+(x.quality===0?' · 财务待核':'')+'</p>').join('')||'<p>无锁定候选</p>'):'<p>尚未到首次调仓日</p>')+
  r.accounts.map((a,k)=>'<h4>'+titles[k]+' · 累计 '+pct(a.nav/1e5-1)+'</h4><p>净值 '+money(a.nav)+' · 现金 '+money(a.cash)+' · 当日 '+money(a.change)+' · 最大回撤 '+pct(a.dd)+'</p>'+ 
  (a.events.map(x=>'<div>'+esc(x)+'</div>').join('')||'当日无交易')+
  (Object.entries(a.book).map(([c,z])=>'<p>'+esc(c+' '+z.name)+' · 持有 '+(i-z.start+1)+' 日 · 成本 '+money(z.cost)+' · 市值 '+money(z.units*z.price/100)+'</p>').join('')||'<p>空仓</p>')).join('')
 }
 sel.onchange=draw;draw()
}).catch(()=>out.textContent='暂时无法读取 E 组账本，请稍后刷新。未显示的收益不计作零。')
})();

;(()=>{
if(document.getElementById('s-paper'))return
const anchor=document.querySelector('#e-paper')||document.querySelector('#desk .market')||document.querySelector('body>main')
if(!anchor)return
const host=document.createElement('div');host.id='s-paper';anchor.id==='e-paper'?anchor.after(host):anchor.before(host)
if(!host.closest('#desk')){const route=()=>host.hidden=!!location.hash&&location.hash!=='#home';route();addEventListener('hashchange',route)}
const el=host.attachShadow({mode:'open'})
el.innerHTML=`<style>
:host{display:block;margin:16px auto;max-width:1160px;color:#17354a;font:14px/1.6 system-ui,sans-serif}:host([hidden]){display:none}
section{border:1px solid #cedbea;border-radius:16px;background:white;padding:clamp(12px,2vw,22px);text-align:left}
header{display:flex;align-items:center;justify-content:space-between;gap:6px;flex-wrap:wrap}b{font-size:19px}small,p{font-size:13px;color:#506576;margin:6px 0}
em{font-style:normal;color:#144c81;background:#eaf3ff;border-radius:9px;padding:4px 10px}
.warn{background:#fff2e5;color:#853d0d;padding:9px 12px;border-radius:9px}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px;margin:10px 0}
article{background:#f1f6fb;border-radius:12px;padding:13px}strong{font-size:20px;display:block}h4{margin:10px 0 3px}summary{color:#155385;cursor:pointer;font-weight:650;padding:9px 0}
details{border-top:1px solid #dae6e6}select{font:inherit;background:white;color:#17354a;border-radius:6px;padding:4px}.scroll{overflow:auto}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;white-space:nowrap;font-size:13px}th,td{padding:6px;text-align:right;border-bottom:1px solid #e1e9ec}td:first-child,th:first-child{text-align:left}th{background:#edf4fa}mark{background:#ffefc8;color:#733b06;padding:3px;border-radius:4px}
@media(max-width:660px){.grid{grid-template-columns:1fr}strong{font-size:18px}article{padding:10px}}
</style><section><header><b>短线潜力股追踪中心</b><em>2027 上半年 · 模拟观察</em></header>
<p class="warn">三组历史扣费后均亏损。名单只用于验证，不代表买入建议。</p><div id="s">正在读取锁定记录…</div><div id="bt"></div></section>`
const $=id=>el.getElementById(id),esc=x=>String(x).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),money=x=>x.toLocaleString('zh-CN',{minimumFractionDigits:2,maximumFractionDigits:2}),pct=x=>x==null?'—':(100*x).toFixed(2)+'%',num=x=>x==null?'—':x.toFixed(2)+'%'
const title=['S1 短线潜伏','S2 强势回调','S3 趋势跟踪'],sub=['接近突破 · 3–5 日','涨停后缩量 · 5–10 日','已突破 · 10–20 日']
const get=async path=>{const r=await fetch('./'+path,{cache:'no-store'});if(!r.ok)throw Error();return r.json()}
function table(head,rows){return '<div class="scroll"><table><thead><tr>'+head.map(h=>'<th>'+esc(h)+'</th>').join('')+'</tr></thead><tbody>'+rows.map(row=>'<tr>'+row.map(x=>'<td>'+esc(x)+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>'}
get('short-study.json').then(({stats,annual})=>{
 $('bt').innerHTML='<details><summary>短线与 E 组历史成绩 · 2015–2026</summary>'+table(['组别','年化','最大回撤','累计收益','平仓','胜率','零费年化'],Object.entries(stats).map(([k,x])=>[k,num(x[0]),num(x[1]),num(x[2]),x[3]??'—',num(x[4]),num(x[5])]))+
 '<p>2010–2014 首次校准，此后每年用前五年市场宽度达标日的单组最高候选分中位数设门槛，空名单日不参与。信号规则固定，资金跨年连续。历史曾反复研究，仍有选择偏差。</p>'+
 table(['年份',...Object.keys(annual)],Array.from({length:12},(_,i)=>[2015+i,...Object.values(annual).map(a=>num(a[i]))]))+
 '<p>主板历史含退市股，Baostock 至 2026-12-25，网站补至 12-30。E 组沿用同期间归档净值，E4 不重复统计交易。以收盘净值计回撤，持仓期末估值。盘中高低为模拟持有期相对成本的估计值，不代表成交收益。手机可横滑。</p></details>'+
 '<details><summary>怎样选、怎样卖、什么时候暂停？</summary><p>按 S1、S2、S3 顺序，每组每天最多锁一只，组间同日去重。主板近 40 日连续、5–20 元、估计成交额至少 1000 万元，上涨占比低于 36% 暂停。S1 缩量贴近前 20 日高点，S2 近 2–10 日涨停后回调守住启动开盘价且量缩至一半，S3 放量突破且均线向上。</p><p>次日开盘 5–20 元且跳空 −2% 至 +3% 才模拟买入。每户最多 3 只，单笔最多昨净值 20%。单边费 0.25%，允许碎股，不借款。收盘亏约 5% 或跌破锁定支撑，或收盘浮盈曾达 6% 后回落 3%，下一交易日开盘尝试卖出。达到持有下限未盈利则退出，达到上限退出。停牌、接近跌停可顺延。止损无法保证成交价。</p><p>北京时间次日开盘前 09:15 截止，迟到不补选。网站按当前简称识别 ST，缺少除权参考价时采用前收，缺价沿用上次估值。财报、新闻和市值不参与三组打分。实验与比赛分账。</p></details>'
}).catch(()=>$('bt').textContent='历史比较暂未加载')
Promise.all([get('paper-s.json'),get('paper-e.json').catch(()=>null)]).then(([s,e])=>{
 const {days,log}=s,last=log.at(-1),next=days[log.length],cn=new Date(Date.now()+28800000).toISOString()
 const latest=!next?'已结束':cn>next+'T18:00'?'等待行情同步 '+next:'下次记账 '+next
 const init=title.map(()=>({nav:100000,dd:0,cash:100000,book:{},events:[]}))
 $('s').innerHTML='<p>'+esc(latest)+' · '+log.length+'/'+days.length+' 个交易日 · 每户初始 10 万元</p><label>查看锁定日 <select aria-label="短线锁定日">'+(log.map((r,i)=>'<option value="'+i+'">'+esc(r.day)+'</option>').reverse().join('')||'<option>等待首日</option>')+'</select></label><div id="daily"></div>'
 const sel=el.querySelector('select')
 function draw(){
 const i=Number(sel.value),r=log[i],accounts=r?.accounts||init,stock=c=>esc((r?.names[c]||'')+' '+c.slice(2)),ref=e?.log.find(z=>z.day===r?.day)
 $('daily').innerHTML='<p>'+esc(r?r.status+' · 北京时间 '+r.stamp.slice(0,16).replace('T',' ')+' · 上涨 '+pct(r.breadth[1]/r.breadth[0]):'等待首个交易日，不补填历史交易。')+'</p><div class="grid">'+accounts.map((a,k)=>{
 const x=r?.picks[k]
 return '<article>'+title[k]+'<p>'+sub[k]+'</p><strong>¥'+money(a.nav)+'</strong>累计 '+pct(a.nav/1e5-1)+' · 回撤 '+pct(a.dd)+'<p>仓位 '+pct(1-a.cash/a.nav)+' · 平仓 '+(a.closed||0)+' 笔</p>'+(x?'<mark>'+stock(x.code)+'</mark><p>锁定收盘 '+money(x.close/100)+' 元 · 支撑 '+money(x.line/100)+' 元</p>':r?'无新增锁定':'尚未锁定')+'</article>'
 }).join('')+'</div><details><summary>持仓、盈利保护与模拟成交</summary>'+accounts.map((a,k)=>'<h4>'+title[k]+'</h4>'+
 (Object.entries(a.book).map(([c,z])=>'<p>'+stock(c)+' · '+esc(z.date)+' 买入 '+money(z.buy/100)+' 元 · 持有 '+(i-z.start+1)+' 日 · 估算净浮盈率 '+pct(z.value*.9975/z.cost-1)+' · 最高 '+pct(z.hi)+' · 最低 '+pct(z.lo)+' · '+esc(z.exit?'待卖出 '+z.exit:z.peak>=1.06?'移动止盈已启动':'跟踪中')+'</p>').join('')||'空仓')+
 a.events.map(z=>'<p>'+ (typeof z==='string'?esc(z):stock(z.code)+' · '+esc(z.why)+' · 卖出 '+money(z.sell/100)+' 元 · 净收益 '+pct(z.net)+' · 最高 '+pct(z.high)+' · 最低 '+pct(z.low))+'</p>').join('')).join('')+'</details>'+
 '<details><summary>昨日名单复盘与漏选大涨股</summary><p>按前收计算涨幅，和账户成交盈亏分开记录。</p>'+
 (r?.review.map(([c,o,p])=>'<p>'+stock(c)+' · 开盘 '+pct(o)+' · 收盘 '+pct(p)+'</p>').join('')||'无前日名单')+
 '<h4>当日涨幅至少 7%，昨日未选且未持有</h4>'+(r?.missed.map(([c,p,w])=>'<p>'+stock(c)+' · '+pct(p)+' · '+esc(w)+'</p>').join('')||(log[i-1]?.status.startsWith('已锁定')?'没有符合条件的股票':'昨日未开展筛选，跳过统计'))+'</details>'+
 '<details><summary>七个账户同日收益对比</summary>'+(ref?table(['账户','净值（元）','累计收益','最大回撤'],[...accounts,...ref.accounts].map((a,k)=>[k<3?title[k]:'E'+(k-2),money(a.nav),pct(a.nav/1e5-1),pct(a.dd)])):'等待两组同日记录')+'</details>'
 }
 sel.onchange=draw;draw()
}).catch(()=>$('s').textContent='暂时无法读取短线账本，请稍后刷新。')
})();
