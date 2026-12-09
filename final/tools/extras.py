# -*- coding: utf-8 -*-
"""기말고사 페이지 덧붙이기 — 핵심 정리 상자 + PDF로 뽑기(문제·정답·해설 / 문제지 / 핵심 정리)."""
import json
from summary import SUMMARY

CHS = ['5', '6', '7']

CSS = r'''
/* ── 핵심 정리 · PDF로 뽑기 ── */
.xbox{margin-top:18px; padding:16px 16px 18px;}
.xbox h2{font-size:17px; margin:0 0 4px; color:var(--amber);}
.xbox .sub{font-size:11.5px; color:var(--dim); line-height:1.8; margin-bottom:12px;}
.seg{display:flex; flex-wrap:wrap; gap:8px; margin:6px 0 12px;}
.seg button{padding:7px 12px; border-radius:8px; border:2px solid var(--line); background:var(--panel2); color:var(--text); font-size:12.5px;}
.seg button[aria-pressed="true"]{border-color:var(--amber); color:var(--amber);}
.pdfbtns{display:grid; grid-template-columns:repeat(3,1fr); gap:10px;}
@media (max-width:560px){.pdfbtns{grid-template-columns:1fr;}}
.pdfbtns button{text-align:left; padding:12px; border-radius:8px; border:3px solid var(--line); background:var(--panel2); color:var(--text);}
.pdfbtns button:hover{border-color:var(--green);}
.pdfbtns b{display:block; font-size:14px; margin-bottom:3px;}
.pdfbtns span{font-size:11px; color:var(--dim); line-height:1.6;}
.xnote{font-size:11px; color:var(--dim); line-height:1.8; margin-top:10px;}
.xnote a{color:var(--blue);}
.sm details{border:2px solid var(--line); border-radius:8px; background:var(--panel2); margin:8px 0;}
.sm summary{cursor:pointer; padding:10px 12px; font-size:14px; font-weight:700;}
.sm .sm-body{padding:0 14px 14px; font-size:12.5px; line-height:1.85;}
.sm .lead{color:var(--amber); margin:2px 0 8px;}
.sm h4{font-size:13px; color:var(--blue); margin:14px 0 6px;}
.sm ul{padding-left:18px;} .sm li{margin:3px 0;}
.sm .flow{background:var(--panel); border:1px dashed var(--line); border-radius:6px; padding:6px 10px; font-weight:700;}
.sm .warn{color:var(--pink);}
.sm-t{width:100%; border-collapse:collapse; margin:6px 0; font-size:12px;}
.sm-t th,.sm-t td{border:1px solid var(--line); padding:5px 7px; text-align:left; vertical-align:top;}
.sm-t th{background:var(--panel); color:var(--amber);}
.sm .tw{overflow-x:auto;}
.sm-t th:first-child,.sm-t td:first-child{white-space:nowrap;}
#print-root{display:none;}
@media print{
  html.printing,html.printing body{background:#fff !important; background-image:none !important; min-height:0 !important;}
  html.printing body > *:not(#print-root){display:none !important;}
  html.printing #print-root{display:block !important;}
}
#print-root{font-family:'Noto Sans KR','Noto Sans CJK KR','Malgun Gothic','Apple SD Gothic Neo',sans-serif; color:#1d2230; font-size:10.5pt; line-height:1.65; background:#fff;}
#print-root h1{font-size:20pt; margin:0 0 2pt;}
#print-root .p-sub{font-size:11pt; font-weight:700; margin:0 0 3pt;}
#print-root .p-meta{font-size:8.5pt; color:#667; border-bottom:1.5px solid #222; padding-bottom:5pt; margin-bottom:12pt;}
#print-root h2{font-size:14pt; margin:16pt 0 6pt; padding-bottom:3pt; border-bottom:2px solid #1d2230; break-after:avoid;}
#print-root h3{font-size:12pt; margin:12pt 0 6pt; color:#2b4bb0; break-after:avoid;}
#print-root .chap{break-before:page;} #print-root .chap.first{break-before:auto;}
#print-root .q{break-inside:avoid; margin:0 0 10pt; padding-bottom:8pt; border-bottom:1px dashed #d5d8e0;}
#print-root .qh{font-weight:800;} #print-root .qh .st{color:#c47c00; font-size:9pt;}
#print-root .qt{font-weight:700; margin:1pt 0 3pt;}
#print-root .bogibox{display:block; border:1px solid #bbc; border-radius:4px; padding:4pt 8pt; margin:4pt 0; font-weight:400; background:#f6f7fa;}
#print-root .opts div{margin:1pt 0 1pt 4pt;}
#print-root .ans{font-weight:800; margin-top:3pt;} #print-root .ex{margin-top:2pt;}
#print-root .loc{display:block; color:#7a5a00; font-size:8.5pt; margin-top:2pt;} #print-root .loc a{color:#7a5a00;}
#print-root .blank{height:22pt; border-bottom:1px solid #999; margin:4pt 0 2pt; width:70%;}
#print-root .key{width:100%; border-collapse:collapse; font-size:9.5pt; margin:4pt 0 10pt;}
#print-root .key td,#print-root .key th{border:1px solid #bbb; padding:3pt 5pt; text-align:left;}
#print-root .key th{background:#eef0f6;}
#print-root .sm-t{width:100%; border-collapse:collapse; margin:5pt 0; font-size:9.5pt; break-inside:avoid;}
#print-root .sm-t th,#print-root .sm-t td{border:1px solid #bbb; padding:3pt 5pt; text-align:left; vertical-align:top;}
#print-root .sm-t th{background:#eef0f6;}
#print-root .lead{background:#fff7e0; border-left:4px solid #e0a800; padding:5pt 8pt; margin:4pt 0 8pt;}
#print-root .flow{border:1px dashed #99a; border-radius:4px; padding:4pt 8pt; font-weight:700; break-inside:avoid;}
#print-root .warn{color:#b0205a;}
#print-root ul{padding-left:16pt; margin:3pt 0;} #print-root li{margin:2pt 0;}
#print-root .sec{break-inside:avoid;}
#print-root .p-end{text-align:center; color:#667; font-size:9pt; margin-top:16pt;}
'''


def box_html():
    parts = []
    for ch in CHS:
        title, lead, secs = SUMMARY[ch]
        body = f'<p class="lead">{lead}</p>' + ''.join(f'<h4>{h}</h4><div class="tw">{b}</div>' for h, b in secs)
        parts.append(f'<details><summary>{title}</summary><div class="sm-body">{body}</div></details>')
    return f'''
    <div class="pxbox xbox" id="x-summary">
      <h2>📚 핵심 정리 — 제5·6·7장</h2>
      <p class="sub">시험 전에 장마다 꼭 알아야 할 내용입니다. 장 제목을 누르면 펼쳐집니다. ★ 표시는 출제 비중이 큰 부분입니다.</p>
      <div class="sm">{''.join(parts)}</div>
    </div>
    <div class="pxbox xbox" id="x-pdf">
      <h2>📄 PDF로 뽑기</h2>
      <p class="sub">범위를 고르고 버튼을 누르면 인쇄 창이 열립니다. 대상(프린터)을 <b>"PDF로 저장"</b>으로 고르면 PDF 파일이 됩니다.</p>
      <div class="seg" role="group" aria-label="범위">
        <button aria-pressed="true" data-scope="all">전체 (5·6·7장 · 75문항)</button>
        <button aria-pressed="false" data-scope="5">제5장</button>
        <button aria-pressed="false" data-scope="6">제6장</button>
        <button aria-pressed="false" data-scope="7">제7장</button>
      </div>
      <div class="pdfbtns">
        <button onclick="printDoc('full')"><b>📝 문제 · 정답 · 해설</b><span>문항마다 정답과 해설, 교안 쪽 표시까지</span></button>
        <button onclick="printDoc('sheet')"><b>✏️ 문제지</b><span>정답 없이 문제만 — 맨 끝에 빠른 정답표</span></button>
        <button onclick="printDoc('summary')"><b>📚 핵심 정리</b><span>위의 핵심 정리를 인쇄용으로</span></button>
      </div>
      <p class="xnote">미리 만든 PDF: <a href="pdfs/final-quiz-all.pdf">문제·정답·해설 (전체)</a> · <a href="pdfs/final-worksheet-all.pdf">문제지 (전체)</a> · <a href="pdfs/final-summary.pdf">핵심 정리 (전체)</a> · 장별 해설집 <a href="pdfs/mock-final-ch5.pdf">5장</a> · <a href="pdfs/mock-final-ch6.pdf">6장</a> · <a href="pdfs/mock-final-ch7.pdf">7장</a></p>
    </div>
'''


def js():
    sm = {ch: SUMMARY[ch] for ch in CHS}
    return '<script>\nconst SUMMARY=' + json.dumps(sm, ensure_ascii=False) + r''';
let pdfScope="all";
document.querySelectorAll('#x-pdf .seg button').forEach(b=>b.addEventListener('click',()=>{
  pdfScope=b.dataset.scope;
  document.querySelectorAll('#x-pdf .seg button').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));
}));
function pScopeList(s){return s==="all"?["5","6","7"]:[s];}
function pStar(s){return s?` <span class="st">${s}</span>`:"";}
function buildPrint(kind,scope){
  const N=["①","②","③","④"], chs=pScopeList(scope);
  const scopeName=scope==="all"?"제5·6·7장 전체":`제${scope}장`;
  const KIND={full:"문제 · 정답 · 해설",sheet:"문제지",summary:"핵심 정리"}[kind];
  let h=`<h1>기말고사 대비 — ${KIND}</h1><p class="p-sub">생성형 AI의 활용전략 · ${scopeName}</p>`;
  if(kind==="summary"){
    h+=`<p class="p-meta">교안 PDF의 쪽 번호를 함께 적었습니다 · ★ 표시는 출제 비중이 큰 부분</p>`;
    chs.forEach((c,i)=>{const [t,lead,secs]=SUMMARY[c];
      h+=`<div class="chap${i?"":" first"}"><h2>${t}</h2><p class="lead">${lead}</p>`+secs.map(([hh,b])=>`<div class="sec"><h3>${hh}</h3>${b}</div>`).join("")+`</div>`;});
  }else{
    const n=chs.length*25;
    h+=`<p class="p-meta">객관식 ${12*chs.length} · OX ${5*chs.length} · 단답식 ${8*chs.length} — 총 ${n}문항${kind==="full"?" ｜ 해설 끝의 📍는 교안 PDF의 쪽":" ｜ 정답은 맨 끝 빠른 정답표"}</p>`;
    const keys=[];
    chs.forEach((c,i)=>{const R=RAW["ch"+c]; const k={c,mc:[],ox:[],short:[]};
      h+=`<div class="chap${i?"":" first"}"><h2>제${c}장 ${R.title}</h2>`;
      h+=`<h3>📘 객관식 (12문항)</h3>`;
      R.mc.forEach((q,j)=>{k.mc.push(N[q.ans-1]);
        h+=`<div class="q"><div class="qh">${c}-객${String(j+1).padStart(2,"0")}${pStar(q.star)}</div><div class="qt">${q.q}</div><div class="opts">${q.opts.map((o,m)=>`<div>${N[m]} ${esc(o)}</div>`).join("")}</div>`;
        if(kind==="full") h+=`<div class="ans">정답: ${N[q.ans-1]} ${esc(q.opts[q.ans-1])}</div><div class="ex">해설: ${q.expl}</div>`;
        h+=`</div>`;});
      h+=`<h3>⭕ OX (5문항)</h3>`;
      R.ox.forEach((q,j)=>{k.ox.push(q.ans);
        h+=`<div class="q"><div class="qh">${c}-OX${String(j+1).padStart(2,"0")}</div><div class="qt">${q.q} <span style="font-weight:400">( O / X )</span></div>`;
        if(kind==="full") h+=`<div class="ans">정답: ${q.ans}</div><div class="ex">해설: ${q.expl}</div>`;
        h+=`</div>`;});
      h+=`<h3>✏️ 단답식 (8문항)</h3>`;
      R.short.forEach((q,j)=>{k.short.push(q.ans);
        h+=`<div class="q"><div class="qh">${c}-단${String(j+1).padStart(2,"0")}${pStar(q.star)}</div><div class="qt">${q.q}</div>`;
        h+= kind==="full"?`<div class="ans">정답: ${esc(q.ans)}</div><div class="ex">해설: ${q.expl}</div>`:`<div class="blank"></div>`;
        h+=`</div>`;});
      h+=`</div>`; keys.push(k);});
    if(kind==="sheet"){
      h+=`<div class="chap"><h2>빠른 정답표</h2>`+keys.map(k=>`<h3>제${k.c}장</h3><table class="key"><tr><th>객관식</th><td>${k.mc.map((a,i)=>`${i+1}. ${a}`).join(" · ")}</td></tr><tr><th>OX</th><td>${k.ox.map((a,i)=>`${i+1}. ${a}`).join(" · ")}</td></tr><tr><th>단답식</th><td>${k.short.map((a,i)=>`${i+1}. ${esc(a)}`).join("<br>")}</td></tr></table>`).join("")+`</div>`;
    }
  }
  h+=`<p class="p-end">— 생성형 AI의 활용전략 · 기말고사 시뮬레이션 https://adminmrobo.github.io/Gen_AI_Hannam_univ/final/ —</p>`;
  const root=document.getElementById("print-root"); root.innerHTML=h;
  document.documentElement.classList.add("printing");
  document.title=`기말고사 ${KIND} — ${scopeName}`;
}
const BASE_TITLE=document.title;
function endPrint(){document.documentElement.classList.remove("printing");document.title=BASE_TITLE;}
window.addEventListener("afterprint",endPrint);
function printDoc(kind){ if(typeof SFX!=="undefined")SFX.click(); buildPrint(kind,pdfScope); setTimeout(()=>{window.print();},60); }
</script>
'''


def apply(s):
    s = s.replace('.notice a{color:var(--blue);}', '.notice a{color:var(--blue);}' + CSS, 1)
    anchor = '      </div>\n    </div>\n  </section>\n\n  <!-- ══ QUIZ'
    assert anchor in s
    s = s.replace(anchor, '      </div>\n    </div>\n' + box_html() + '  </section>\n\n  <!-- ══ QUIZ', 1)
    s = s.replace('<body>', '<body>\n<div id="print-root" aria-hidden="true"></div>', 1)
    s = s.replace('<!-- lab-kg:body -->', js() + '<!-- lab-kg:body -->', 1)
    s = s.replace('장별 해설집 PDF: <a href="pdfs/mock-final-ch5.pdf">',
                  '<a href="#x-summary">📚 핵심 정리</a> · <a href="#x-pdf">📄 PDF로 뽑기</a> · 장별 해설집 PDF: <a href="pdfs/mock-final-ch5.pdf">', 1)
    return s
