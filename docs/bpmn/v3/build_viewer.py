"""Build viewer.html (bpmn-js inline) from presentation/ and detailed/.

Needs bpmn-js installed somewhere:  npm i bpmn-js@17  then
    python3 build_viewer.py /path/to/node_modules
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NM = sys.argv[1] if len(sys.argv) > 1 else 'node_modules'
js = open(f'{NM}/bpmn-js/dist/bpmn-navigated-viewer.production.min.js', encoding='utf-8').read()
css = (open(f'{NM}/bpmn-js/dist/assets/diagram-js.css', encoding='utf-8').read()
       + open(f'{NM}/bpmn-js/dist/assets/bpmn-js.css', encoding='utf-8').read())
names = {'P1': 'P1 รับผ้าเข้า', 'P2': 'P2 ซักและตาก', 'P3': 'P3 รีดและจัดเก็บ', 'P4': 'P4 แจ้งลูกค้าและนัดรับ',
         'P5': 'P5 ส่งมอบและชำระเงิน', 'P6': 'P6 ตอบคำถามสถานะผ้า', 'P7': 'P7 คิดค่าแรง'}
data = {}
for lvl in ('presentation', 'detailed'):
    for p in names:
        for v in ('as-is', 'to-be'):
            data[f'{lvl}/{p}-{v}'] = open(f'{HERE}/{lvl}/{p}-{v}.bpmn', encoding='utf-8').read()

html = f'''<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><title>BPMN · ศรีบริสุทธิ์ ซักแห้ง</title>
<style>{css}
body{{margin:0;font-family:-apple-system,"Sukhumvit Set","Noto Sans Thai",sans-serif;background:#fff;color:#1d2330}}
header{{padding:10px 18px;border-bottom:1px solid #e3e6ea;display:flex;flex-wrap:wrap;gap:8px;align-items:center}}
h1{{font-size:17px;margin:0 12px 0 0}}
.grp{{display:inline-flex;gap:4px;margin-right:10px}}
button{{font:inherit;font-size:13px;border:1px solid #c8d0da;background:#fff;border-radius:6px;padding:5px 10px;cursor:pointer}}
button.on{{background:#1d2330;color:#fff;border-color:#1d2330}}
.leg{{display:flex;gap:12px;font-size:12px;align-items:center;padding:8px 18px;border-bottom:1px solid #eef0f2;flex-wrap:wrap}}
.sw{{display:inline-block;width:22px;height:12px;border-radius:3px;vertical-align:middle;margin-right:4px;border:1px solid #0002}}
#c{{height:calc(100vh - 112px)}}
body.print header,body.print .leg{{display:none}} body.print #c{{height:100vh}}
.bjs-powered-by{{display:none}}
</style></head><body>
<header><h1>BPMN 2.0</h1><span class="grp" id="lvl"></span><span class="grp" id="ver"></span><span class="grp" id="tabs"></span>
<button id="dl">ดาวน์โหลด .bpmn</button></header>
<div class="leg" id="leg"></div><div id="c"></div>
<script>{js}</script>
<script>
const X={json.dumps(data, ensure_ascii=False)};
const N={json.dumps(names, ensure_ascii=False)};
const LEG={{'as-is':[['#C8D0DA','งานปัจจุบัน'],['#FF4D4D','Pain point']],
 'to-be':[['#C8D0DA','เหมือนเดิม'],['#5CE1E6','ปรับปรุง'],['#FFD84D','ใหม่'],['#C1FF72','ระบบทำ']],
 'to-be-presentation':[['#FFFFFF','เหมือนเดิม'],['#5CE1E6','ปรับปรุงจากเดิม'],['#A6E36E','ใหม่']]}};
const q=new URLSearchParams(location.search);
if(q.has('print'))document.body.classList.add('print');
let cur=q.get('d')||'presentation/P1-as-is';
const v=new BpmnJS({{container:'#c'}});
async function show(id){{cur=id;await v.importXML(X[id]);v.get('canvas').zoom('fit-viewport','auto');render();}}
function parts(){{const [lvl,rest]=cur.split('/');const p=rest.slice(0,2);const ver=rest.slice(3);return [lvl,p,ver];}}
function btn(on,label,id){{return `<button class="${{on?'on':''}}" onclick="show('${{id}}')">${{label}}</button>`;}}
function render(){{
 const [lvl,p,ver]=parts();
 document.getElementById('lvl').innerHTML=btn(lvl=='presentation','นำเสนอ (สั้น)',`presentation/${{p}}-${{ver}}`)+btn(lvl=='detailed','ละเอียด',`detailed/${{p}}-${{ver}}`);
 document.getElementById('ver').innerHTML=btn(ver=='as-is','As-Is',`${{lvl}}/${{p}}-as-is`)+btn(ver=='to-be','To-Be',`${{lvl}}/${{p}}-to-be`);
 document.getElementById('tabs').innerHTML=Object.keys(N).map(k=>btn(k==p,k,`${{lvl}}/${{k}}-${{ver}}`)).join('');
 document.getElementById('leg').innerHTML='<b>'+N[p]+' · '+(ver=='as-is'?'As-Is':'To-Be')+' · '+(lvl=='presentation'?'ฉบับนำเสนอ':'ฉบับละเอียด')+'</b>'+(LEG[ver+'-'+lvl]||LEG[ver]).map(([c,t])=>`<span><i class="sw" style="background:${{c}}"></i>${{t}}</span>`).join('')+'<span>· มือ = งานมือ · คน = ทำบนระบบ · เฟือง = ระบบทำ · ซองทึบ = ระบบส่งข้อความ</span>';
}}
document.getElementById('dl').onclick=()=>{{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([X[cur]],{{type:'application/xml'}}));a.download=cur.replace('/','-')+'.bpmn';a.click();}};
window.addEventListener('resize',()=>v.get('canvas').zoom('fit-viewport','auto'));
show(cur);
</script></body></html>'''
open(f'{HERE}/viewer.html', 'w', encoding='utf-8').write(html)
print('viewer.html', len(html))
