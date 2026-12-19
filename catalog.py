# SPDX-License-Identifier: MIT
"""Render a portable, self-contained reference library. No task execution."""
import base64 as _b64
import hashlib as _hashlib
import json as _json

__all__ = ["render"]

_STYLE = """
*{box-sizing:border-box}
:root{color-scheme:light;--ink:#13352e;--sub:#466059;--edge:#cbd6cd;--paper:#f4f5ef;--pine:#0a5044}
body{margin:0;color:var(--ink);background:var(--paper);font:16px/1.65 system-ui,sans-serif}
main{width:min(92%,1260px);margin:auto;padding:26px 0 54px}
header,.bar,.meta,.end{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
header{padding-bottom:18px;border-bottom:1px solid var(--edge)}
.brand{font:600 .83rem ui-monospace,monospace;letter-spacing:.12em;display:flex;align-items:center;gap:12px}
.brand:before{content:"";width:17px;height:17px;background:var(--pine);border-radius:50% 50% 0 50%;transform:rotate(45deg)}
h1{font:500 clamp(2.1rem,5.1vw,4.6rem)/1.15 Georgia,serif;letter-spacing:-.025em;margin:32px 0 14px}
p,h2,dl,dd{margin:0}
#status{display:inline-block;color:#7e3613;background:#f9e4cd;border-radius:5px;font-weight:650;padding:4px 12px}
#guide{max-width:80ch;margin:10px 0 22px;color:var(--sub)}
input,select,button{font:inherit;color:inherit;border:1px solid #899d93;border-radius:7px;background:#fff;padding:9px 14px;min-height:46px}
input,select{width:100%}button,select{cursor:pointer}button:hover{background:#e6ede6}
:focus-visible{outline:3px solid #ae4816;outline-offset:3px}
.filters{display:grid;grid-template-columns:1fr minmax(230px,30%) auto;gap:12px;align-items:end}
label{display:block;font-size:.91rem;font-weight:600;margin-bottom:4px}
.bar{margin:20px 0 12px;font-size:.92rem;color:var(--sub)}
#cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:18px;align-items:stretch}
article{display:flex;flex-direction:column;min-width:0;padding:22px;background:#fff;border-radius:10px;border:1px solid var(--edge);overflow-wrap:anywhere}
article:only-child{max-width:760px}
.meta{font-size:.86rem;color:var(--sub)}.num{color:var(--pine);font:600 1rem ui-monospace,monospace}
h2{font-size:1.33rem;line-height:1.35;margin:15px 0 10px}
dl{flex:1}dt{font-size:.87rem;font-weight:700;color:var(--pine);margin:13px 0 3px}
dd{color:#2d4c44}dd.refs{font-size:.9rem;font-variant-numeric:tabular-nums}
.end{border-top:1px solid var(--edge);padding-top:15px;margin-top:19px}
code{font-size:.89rem;white-space:pre-wrap}.end button{background:var(--pine);color:#fff;border-color:var(--pine);font-size:.9rem}
.end button:hover{background:#123b33}
#bundle{color:var(--pine);border-color:currentColor;font-weight:600}
#bundle:disabled{opacity:.5;cursor:default}
#pending[hidden]{display:none}
#pending:not([hidden]){position:sticky;bottom:0;background:var(--paper);padding:12px 0;border-top:2px solid var(--pine)}
#pending span{flex:1 1 240px}
#save{background:var(--pine);color:white}
#notice{pointer-events:none}
#empty{padding:22px 0}#notice{position:fixed;bottom:12px;left:5%;background:var(--ink);color:white;border-radius:6px;max-width:90%}
#notice:not(:empty){padding:10px 16px}
@media(max-width:700px){.filters{grid-template-columns:minmax(0,1fr) auto}.search{grid-column:1/-1}article{padding:18px}main{padding-top:16px}}
@media(max-width:400px){.filters{grid-template-columns:100%}header{gap:6px}.brand{letter-spacing:.06em}}
@media print{.filters,button,#notice,#pending:not([hidden]){display:none}article{break-inside:avoid}#cards{display:block}}
"""

_BODY = """
<main><header><div class="brand">PSYVERSE CONTINUITY　/　01–30</div><button id="lang" type="button" lang="en">English</button></header>
<h1 id="heading">离线任务目录</h1><p id="status">仅供参考 · 未启用</p><p id="guide"></p>
<div class="filters" role="search">
<div class="search"><label id="qlabel" for="q"></label><input type="search" id="q" autocomplete="off" spellcheck="false"></div>
<div><label id="clabel" for="category"></label><select id="category"></select></div>
<button type="button" id="clear"></button></div>
<div class="bar"><output id="count" aria-live="polite"></output><span id="hint"></span><button type="button" id="bundle"></button></div>
<section id="cards" aria-labelledby="heading"></section><p id="empty" hidden></p><div id="pending" class="bar" hidden><span id="queued" role="status"></span>
<button type="button" id="save"></button><button type="button" id="discard"></button></div>
<div role="status" id="notice"></div>
<noscript>请开启本地脚本以浏览任务卡。 Enable JavaScript to browse the offline cards.</noscript></main>
"""

_SCRIPT = r"""
'use strict';
const tasks = __TASKS__;
const groups = [
 ['创作与改编','Creation and adaptation','05 06 09 12 16 18 23'],
 ['产品与工具','Products and tools','01 03 07 08 19'],
 ['研究与验证','Research and validation','02 10 13 20 22'],
 ['站点与渠道','Sites and channels','11 15 17 24'],
 ['审查与运营','Review and operations','04 14 21 25 26'],
 ['审计与交接','Audit and handoff','27 28 29 30']
];
const $=id=>document.getElementById(id), group=t=>groups.findIndex(g=>g[2].split(' ').includes(t.id));
let en=false, timer;
const tr=(a,b)=>en?b:a, lang=()=>tr('zh','en'), title=t=>String(t[lang()]);
const badge=()=>tr('仅供参考 · 未启用','Reference only · Inactive');
const rules=()=>tr('仅生成本地草稿。禁止外联、发送、上传、部署或付费。未经审核和明确授权不得发布。真实记录与模拟数据分开保存，缺失值标为未知。',
 'Create local drafts only. No external requests, messages, uploads, deployments or purchases. Never publish without review and explicit approval. Keep real and simulated data separate. Mark missing values as unknown.');
const refs=t=>t.inputs.map(id=>{const r=tasks.find(x=>x.id===id);return r?id+' '+title(r):id}).join(' · ')||tr('无','None');
const fields=t=>[[tr('任务目标','Goal'),t['goal_'+lang()]],[tr('验收条件','Acceptance checks'),t['check_'+lang()]],[tr('参考任务','References'),refs(t)]];
const freq=()=>tr('示例时间表（五字段 cron，UTC+08:00，未启用）','Example schedule (five-field cron, UTC+08:00, inactive)');
const manual=()=>tr('仅人工交接','Manual handoff only');
const safe=s=>String(s).replace(/[\u0000-\u001f\u007f]/g,' ').replace(/[\\`*_{}\[\]()<>#!|~]/g,'\\$&');
function brief(t){
 const data=['# '+safe(t.id+' '+title(t)),badge(),rules(),...fields(t).map(([k,v])=>'## '+k+'\n\n'+safe(v)),t.cron===null?manual():freq()+'\n\n    '+String(t.cron).replace(/[\r\n]/g,' ')].join('\n\n')+'\n';
 return ['task-'+String(t.id).replace(/[^0-9]/g,'')+'-'+lang()+'.md',data];
}
// ZIP32, stored entries. At most 30 public briefs per language, no library or network.
function archive(entries){
 const utf8=new TextEncoder(),parts=[],directory=[];
 let offset=0,size=0;
 for(const [name,contents] of entries){
  const file=utf8.encode(name),body=utf8.encode(contents);
  let crc=0xffffffff;
  for(const byte of body){
   crc^=byte;
   for(let bit=0;bit<8;bit++)crc=(crc>>>1)^((crc&1)?0xedb88320:0);
  }
  const header=new DataView(new ArrayBuffer(30));
  header.setUint32(0,0x04034b50,true);
  header.setUint16(4,20,true);
  header.setUint16(6,0x0800,true);
  header.setUint16(12,33,true); // 1980-01-01
  header.setUint32(14,~crc,true);
  header.setUint32(18,body.length,true);
  header.setUint32(22,body.length,true);
  header.setUint16(26,file.length,true);
  const record=new DataView(new ArrayBuffer(46));
  record.setUint32(0,0x02014b50,true);
  record.setUint16(4,20,true);
  new Uint8Array(record.buffer,6,26).set(new Uint8Array(header.buffer,4));
  record.setUint32(42,offset,true);
  parts.push(header,file,body);directory.push(record,file);
  offset+=30+file.length+body.length;size+=46+file.length;
 }
 const end=new DataView(new ArrayBuffer(22));
 end.setUint32(0,0x06054b50,true);
 end.setUint16(8,entries.length,true);end.setUint16(10,entries.length,true);
 end.setUint32(12,size,true);end.setUint32(16,offset,true);
 return new Blob([...parts,...directory,end],{type:'application/zip'});
}
function save(name,blob){
 const a=document.createElement('a'),url=URL.createObjectURL(blob);
 a.href=url;a.download=name;document.body.append(a);a.click();a.remove();
 setTimeout(()=>URL.revokeObjectURL(url),30000);clearTimeout(timer);$('notice').textContent=tr('已请求下载 ','Download requested for ')+name;
 timer=setTimeout(()=>{$('notice').textContent=''},3000);
}
const pending=new Map();
let recent=[],visible=[];
function showPending(){
 const n=pending.size;
 $('pending').hidden=!n;
 $('queued').textContent=tr('连续导出已改为打包。待保存 '+n+' 份，重复项已合并。','Rapid exports grouped. '+n+' unique files ready to save.');
 $('save').textContent=tr('保存待下载 ZIP','Save queued ZIP');
 $('discard').textContent=tr('清空待下载','Clear queue');
 if(n)$('notice').textContent='';
}
function download(t){
 const now=performance.now(),[name,data]=brief(t);
 recent=recent.filter(ts=>now-ts<1000);
 // Keep the rest visible for an explicit save instead of starting a burst of downloads.
 if(pending.size||recent.length>=4){
  pending.set(name,data);showPending();return;
 }
 recent.push(now);
 save(name,new Blob([data],{type:'text/markdown;charset=utf-8'}));
}
$('save').onclick=()=>{
 if(!pending.size)return;
 save('psyverse-selected-'+pending.size+'.zip',archive([...pending]));
 pending.clear();showPending();
};
$('discard').onclick=()=>{pending.clear();showPending()};
$('bundle').onclick=()=>{
 if(visible.length)save('psyverse-tasks-'+lang()+'-'+visible.length+'.zip',archive(visible.map(brief)));
};
function node(tag,txt='',cls=''){const e=document.createElement(tag);e.textContent=txt;e.className=cls;return e}
function draw(){
 const q=$('q').value.trim().toLowerCase().split(/\s+/),cat=$('category').value,box=$('cards');
 box.replaceChildren();visible=[];
 for(const t of tasks){
  const gi=group(t),g=groups[gi]||['其他','Other'];
  const hay=[t.id,t.zh,t.en,t.goal_zh,t.goal_en,t.check_zh,t.check_en,g[0],g[1]].join(' ').toLowerCase();
  if((cat!=='all'&&String(gi)!==cat)||!q.every(k=>hay.includes(k)))continue;
  visible.push(t);
  const a=node('article'),meta=node('div','','meta'),dl=node('dl'),end=node('div','','end'),btn=node('button',tr('导出 Markdown','Save Markdown'));
  a.dataset.id=t.id;meta.append(node('span','#'+t.id,'num'),node('span',g[Number(en)]));
  for(const [i,[k,v]] of fields(t).entries())dl.append(node('dt',k),node('dd',v,i===2?'refs':''));
  btn.type='button';btn.className='export';btn.setAttribute('aria-label',btn.textContent+' · '+t.id+' '+title(t));btn.onclick=()=>download(t);
  const c=node('code',t.cron??manual());if(t.cron!==null)c.setAttribute('aria-label',freq()+' '+t.cron);end.append(c,btn);
  a.append(meta,node('h2',title(t)),dl,end);box.append(a);
 }
 $('bundle').disabled=!visible.length;
 $('bundle').textContent=tr('打包当前 '+visible.length+' 张卡 · ZIP','Save '+visible.length+' shown · ZIP');
 $('count').textContent=box.childElementCount+' / '+tasks.length+tr(' 项任务',' tasks');$('empty').hidden=!!box.childElementCount;
}
function localize(){
 document.documentElement.lang=tr('zh-CN','en');document.title=tr('离线任务目录','Offline task library');
 $('heading').textContent=document.title;$('status').textContent=badge();$('guide').textContent=rules();
 $('lang').textContent=tr('English','中文');$('lang').lang=tr('en','zh-CN');$('notice').textContent='';
 $('qlabel').textContent=tr('搜索任务','Search tasks');$('q').placeholder=tr('编号、标题或关键词','Number, title or keyword');
 $('clabel').textContent=tr('分类','Category');$('clear').textContent=tr('清空','Reset');
 $('hint').textContent=freq();$('empty').textContent=tr('没有匹配项，请清空筛选。','No matches. Reset the filters to see all tasks.');
 const s=$('category'),prior=s.value||'all';s.replaceChildren(new Option(tr('全部分类','All categories'),'all'));
 groups.forEach((g,i)=>s.add(new Option(g[Number(en)],String(i))));s.value=prior;draw();showPending();
}
$('q').oninput=draw;$('category').onchange=draw;$('lang').onclick=()=>{en=!en;localize()};
$('clear').onclick=()=>{$('q').value='';$('category').value='all';draw();$('q').focus()};
localize();
"""


def render(tasks) -> str:
    """Return an offline bilingual catalogue for the public task schema."""
    data = _json.dumps(tasks, ensure_ascii=True, allow_nan=False, separators=(",", ":"))
    data = data.replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
    js = _SCRIPT.replace("__TASKS__", data)

    def digest(text):
        return _b64.b64encode(_hashlib.sha256(text.encode()).digest()).decode("ascii")

    policy = ("default-src 'none'; base-uri 'none'; form-action 'none'; connect-src 'none'; "
              f"style-src 'sha256-{digest(_STYLE)}'; script-src 'sha256-{digest(js)}'")
    return ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
            f'<meta http-equiv="Content-Security-Policy" content="{policy}">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>离线任务目录</title><style>' + _STYLE + '</style></head><body>'
            + _BODY + '<script>' + js + '</script></body></html>')
