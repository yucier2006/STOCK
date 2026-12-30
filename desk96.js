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
const brand='<span class="mark">'+wave+'</span>沪深盘后观察';
const links=kv=>'<div class="quick">'+kv.map(([t,url])=>'<a href="'+url+'">'+t+'</a>').join('')+'</div>';
const top='<div class="hlinks"><a href="#kline">K 线分析</a><a href="#guide">新手讲解</a><a href="#ask">问答助手</a></div>';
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
'<h2>每日先看这三项</h2><div class="three">'+tile(0,'正在核对盘后锁定记录…','每日 0–3 只')+tile(1,'九阳、西安、一鸣、峨眉山四类形态。'+(f?'最新记录 '+f.cards.length+' 个观察案例。':''),day95||'四型观察')+tile(2,'按原始锁定名单，核对次日开盘、最高、最低和收盘。','按交易日核对')+'</div>'+
'<div style="margin-top:16px;padding:16px;background:#e1f1ed;border-radius:16px"><strong>V9.7　震仓与破位 · 实验研究</strong><p style="font-size:14px;margin:6px 0 12px">三组历史模拟均亏损，仅跟踪验证。上方仍为原版。</p>'+links([['今日潜力股','./v97.html#picks'],['妖股潜伏观察','./v97.html#watch'],['疑似最后震仓','./v97.html#shake'],['锁定复盘','./v97.html#review'],['回测对比','./v97.html#study']])+'</div>'+
'<h2>市场与研究</h2><div class="rows">'+
row(4,'热点板块与政策新闻','新闻检查时间　'+(N91.at||'待更新'),links([['板块与市场','#brief92'],['重要新闻','#news91'],['政策风向','#pol91'],['个股公告','#stocks91']]))+
row(5,'风险预警','风险观察截至 '+(F94.latest||'待核')+'，查看形态风险和落选原因。',links([['风险预警','#v94'],['形态与止损','#v95'],['筛除原因','./v96.html#daily']]))+
row(6,'模拟账户与模型排名','比较胜率、收益和回撤。不同检验期分开看。',links([['模型成绩单','#score92'],['模拟账户','#history'],['同条件对比','./v96.html#study'],['新闻实验','#sim91']]))+
row(7,'历史版本与研发中心','保留历代模型、历史回测及原始观察名单。',links([['旧版对照','#legacy'],['AI 学习中心','#v90'],['历史检验','./v96.html#study']])+'<details><summary>展开全部版本与工具</summary>'+links(all.concat([['四型观察','./v95-watch.html'],['V9.6 实验模型','./v96.html']]))+'</details>')+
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