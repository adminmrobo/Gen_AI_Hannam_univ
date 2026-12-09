# -*- coding: utf-8 -*-
"""기말고사 시뮬레이션 빌더.

  python3 build_final.py          # final/index.html (중간고사 시뮬레이션 엔진 재사용)
  python3 build_final.py --pdf    # + final/pdfs/mock-final-ch5·6·7.pdf 해설집

중간고사 페이지(../../index.html)의 스타일·효과음·타이머·표정 그림을 그대로 가져오고,
문제(bank.py)·장 이름·모드·지식 색인만 바꾼다.
"""
import os, re, sys, json, base64, io, html
from PIL import Image
import bank as B

HERE = os.path.dirname(os.path.abspath(__file__))
FINAL = os.path.dirname(HERE)
ROOT = os.path.dirname(FINAL)
MID = os.path.join(ROOT, 'index.html')
HERO = os.path.join(HERE, 'hero.jpg')             # 900×600, 픽셀아트
PDF_BASE = 'https://adminmrobo.github.io/generative-ai-prompt-strategy/docs/pdf/'
SITE = 'https://adminmrobo.github.io/Gen_AI_Hannam_univ/final/'
CHS = ['5', '6', '7']
TODAY = '2026-12-09'
FORBID = [bytes.fromhex(h).decode() for h in
          ['ec82aceb8ba4eba6ac', 'eab480ed86b5', 'ecb9b8', 'ec8898ed8faceca790', 'ed86b5ed8faceca790']]


def loc_html(loc):
    ch, page, where = loc
    url = f"{PDF_BASE}{B.CH[ch]['pdf']}#page={page}"
    return (f"<br><span class='loc'>📍 <a href='{url}' target='_blank' rel='noopener'>「제{ch}장 교안」 p.{page}</a>"
            f" · {where}</span>")


def loc_text(loc):
    ch, page, where = loc
    return f'「제{ch}장 교안」 p.{page} · {where}'


def raw_json():
    R = {}
    for ch in CHS:
        b = B.BANK[ch]
        assert len(b['mc']) == 12 and len(b['ox']) == 5 and len(b['short']) == 8, ch
        R['ch' + ch] = {
            'no': ch, 'title': B.CH[ch]['title'],
            'mc': [{'n': i + 1, 'star': s, 'q': q, 'opts': o, 'ans': a, 'expl': e + loc_html(l)}
                   for i, (s, q, o, a, e, l) in enumerate(b['mc'])],
            'ox': [{'n': i + 1, 'q': q, 'ans': a, 'expl': e + loc_html(l)}
                   for i, (q, a, e, l) in enumerate(b['ox'])],
            'short': [{'n': i + 1, 'star': s, 'q': q, 'ans': a, 'expl': e + loc_html(l)}
                      for i, (s, q, a, e, l) in enumerate(b['short'])],
        }
        for q in b['mc']:
            assert 1 <= q[3] <= 4 and len(q[2]) == 4
    return json.dumps(R, ensure_ascii=False)


KG_NODES = [
    ('lab:concept/five-step-startup', 'Concept', '창업 분석 5단계', 'five-step startup analysis', '아이디어 검증 → 시장 분석 → KPI 설계 → 손익 시뮬레이션 → 브랜딩 액션.', 'lab:topic/prompting'),
    ('lab:concept/conversion-funnel', 'Concept', '고객 전환 퍼널', 'conversion funnel', '유입 → 상품 조회 → 장바구니 → 결제 진행 → 구매 완료 → 재구매의 여섯 단계.', 'lab:topic/business-analysis'),
    ('lab:concept/break-even', 'Concept', '손익분기점', 'break-even point', '월 고정비를 메우는 데 필요한 최소 매출.', 'lab:topic/business-analysis'),
    ('lab:concept/rtp-ask-fc', 'Concept', 'RTP-ASK-FC 8요소', 'RTP-ASK-FC', '역할·맥락·과업·목적·청중·스타일·형식·지식(제5장).', 'lab:topic/prompting'),
    ('lab:concept/rtpaskfc-6', 'Concept', 'R·T·P·A·S·K·F·C 8뼈대', 'eight prompt skeleton', '역할·과업·정책·대상·스타일·지식·형식·제약(제6장).', 'lab:topic/prompting'),
    ('lab:method/smart', 'Method', 'SMART 목표', 'SMART goals', '구체적·측정 가능·달성 가능·연관성·시한.', 'lab:topic/prompting'),
    ('lab:method/react', 'Method', 'REACT', 'ReAct', '생각·행동·관찰을 반복해 문제를 푸는 기법.', 'lab:topic/prompting'),
    ('lab:method/rag', 'Method', 'RAG (검색 증강 생성)', 'retrieval-augmented generation', '외부 자료를 첨부해 팩트 기반으로 답하게 하는 기법.', 'lab:topic/prompting'),
    ('lab:method/thinktree', 'Method', '생각트리', 'ThinkTree', '큰 목표를 하위 요인으로 잘게 나눠 전략을 그리는 기법.', 'lab:topic/prompting'),
    ('lab:concept/character-six-elements', 'Concept', '캐릭터 프롬프트 6요소', 'six elements of a character prompt', '주제·표현·구도·조명·배경·제약조건.', 'lab:topic/image-prompting'),
    ('lab:concept/camera-angle', 'Concept', '시점과 앵글', 'POV and camera angle', '누가 어디서 보는지(POV)와 카메라 기울기(앵글)가 인상을 바꾼다.', 'lab:topic/image-prompting'),
    ('lab:method/rtsc', 'Method', 'R-T-S-C 마스코트 프레임', 'R-T-S-C mascot frame', '역할·타깃·스타일·제약으로 마스코트를 설계.', 'lab:topic/image-prompting'),
    ('lab:concept/json-schema', 'Concept', 'JSON 스키마', 'JSON Schema', '어떤 값이 들어가야 하는지 정한 규칙서. 불일치를 막는다.', 'lab:topic/image-prompting'),
]
TOPICS = [('lab:topic/prompting', '프롬프팅', 'Prompting'), ('lab:topic/business-analysis', '창업 분석', 'Business analysis'),
          ('lab:topic/image-prompting', '이미지 프롬프팅', 'Image prompting')]


def kg_raw():
    nodes, edges = [], []
    for nid, t, ko, en, d, broader in KG_NODES:
        nodes.append({'id': nid, 'type': t, 'label': {'ko': ko, 'en': en}, 'page': 'final', 'anchor': '#scr-title',
                      'level': 2, 'status': 'known', 'confidence': 'high', 'coverage': 'explained',
                      'domain': ['genai', 'llm'], 'match': [], 'definition': {'ko': d}})
        edges.append({'s': nid, 'p': 'lab:broader', 'o': broader, 'anchor': '#scr-title', 'confidence': 'high'})
    for tid, ko, en in TOPICS:
        nodes.append({'id': tid, 'type': 'Topic', 'label': {'ko': ko, 'en': en}, 'page': 'final', 'anchor': '#kg',
                      'level': 3, 'status': 'known', 'confidence': 'high', 'coverage': 'mentioned', 'domain': ['ai'], 'match': []})
    edges += [{'s': 'lab:concept/rtp-ask-fc', 'p': 'lab:prerequisiteOf', 'o': 'lab:concept/rtpaskfc-6', 'anchor': '#scr-title', 'confidence': 'medium'},
              {'s': 'lab:concept/rtpaskfc-6', 'p': 'lab:prerequisiteOf', 'o': 'lab:method/rtsc', 'anchor': '#scr-title', 'confidence': 'medium'}]
    return {'version': '1.0', 'page': 'final', 'nodes': nodes, 'edges': edges}


def kg_ld(kg):
    g = [{'@id': 'urn:lab:page/final', '@type': ['schema:LearningResource', 'schema:WebPage'],
          'schema:name': '기말고사 시뮬레이션 — 생성형 AI의 활용전략', 'schema:dateCreated': TODAY, 'schema:version': '1.0',
          'schema:about': [{'@id': n['id']} for n in kg['nodes'] if n['type'] != 'Topic'], 'schema:educationalLevel': '입문~중급'}]
    for n in kg['nodes']:
        d = {'@id': n['id'], '@type': ['lab:' + n['type'], 'skos:Concept'],
             'skos:prefLabel': [{'@value': n['label']['ko'], '@language': 'ko'}, {'@value': n['label']['en'], '@language': 'en'}]}
        if 'definition' in n:
            d['skos:definition'] = [{'@value': n['definition']['ko'], '@language': 'ko'}]
        g.append(d)
    ctx = {'@vocab': 'urn:lab:', 'lab': 'urn:lab:', 'skos': 'http://www.w3.org/2004/02/skos/core#', 'schema': 'https://schema.org/'}
    return {'@context': ctx, '@graph': g}


MODES = '''<div class="modes">
          <button class="mode" onclick="startExam('full')"><span class="k">★</span><h3>전체 모의고사 · 50문제</h3><p>3개 장에서 비율대로 뽑은 50문항(객관식 20 · 단답식 20 · OX 10, 실제 시험과 같은 구성) 매 실행마다 새 랜덤 구성</p></button>
          <button class="mode alt" onclick="startExam('5')"><span class="k">5</span><h3>제5장 · 25문제</h3><p>프롬프트 설계 — RTP-ASK-FC 8요소 · 문제 분해 7단계 · 활용 원칙 · 창업 기본 용어</p></button>
          <button class="mode alt" onclick="startExam('6')"><span class="k">6</span><h3>제6장 · 25문제</h3><p>고급 프롬프트 기법 — 8뼈대 · 자기일관성 · 샘플링 투표 · REACT · RAG · 생각트리 · 창업 기본 용어</p></button>
          <button class="mode alt" onclick="startExam('7')"><span class="k">7</span><h3>제7장 · 25문제</h3><p>캐릭터 디자인 프롬프트 — 6요소 · 시점·앵글 · 감정 강도 · R-T-S-C · 사양서 · 조명</p></button>
        </div>'''

NOTICE = ('<p class="notice"><b>플레이 방법</b> — 객관식은 클릭, OX는 O/X 버튼으로 응답하세요. 단답식은 [정답 확인] 후 스스로 채점합니다. '
          '문항마다 해설과 <b>교안 PDF의 쪽</b>이 함께 나오고, 쪽 표시를 누르면 그 쪽이 바로 열립니다. 타이머가 다 되면 오답 처리되니 서두르세요! '
          '단답식은 사례를 읽고 해당하는 개념·용어(명사)로 답합니다. 타이머·효과음은 토글로 언제든 끌 수 있습니다. 최종 점수에 따라 연구원의 표정이 달라집니다. (1~4번 키 · O/X · Enter 지원)</p>'
          '<p class="notice"><b>시험 범위</b> — 제5장 창업 업종분석 · 제6장 창업 프로세스 실습 · 제7장 캐릭터 디자인을 위한 프롬프트. '
          '장별 해설집 PDF: <a href="pdfs/mock-final-ch5.pdf">5장</a> · <a href="pdfs/mock-final-ch6.pdf">6장</a> · <a href="pdfs/mock-final-ch7.pdf">7장</a> · '
          '<a href="../">← 중간고사 시뮬레이션</a></p>')

TIERS = '''const TIERS=[
  {min:90,face:"joy",t:"🏆 완벽한 빛의 등장!",m:"눈에 별이 반짝인다. 기말고사를 예감시키는 실력이다 — 이대로 시험장으로."},
  {min:80,face:"smug",t:"😎 득의양양 스머그",m:"이 몸의 프롬프트 설계력, 느껴지는가? 방심은 금물 — 틀린 문항만 한 번 더 보자."},
  {min:70,face:"resolve",t:"✊ 결의의 주먹",m:"충분히 왔다. 틀린 문항의 교안 쪽 표시를 따라 다시 읽으면 90점도 가능하다."},
  {min:60,face:"shock",t:"😅 식은땀 경악",m:"커트라인은 넘었지만 위태롭다. 해설의 교안 쪽 표시를 따라 재복습하자."},
  {min:40,face:"sleep",t:"😴 졸면서 푼 거 아니지?",m:"멍해진 표정이 말해 준다. 오늘은 쉬고, 내일 해설집과 함께 다시 풀어 보자."},
  {min:0,face:"cry",t:"😭 눈물의 재도전",m:"괜찮다, 그래서 시뮬레이션이 있는 것이다. 틀린 문항 해설을 모두 보고 다시 도전!"}
];'''


REMAP_JS = r'''function remapExpl(e,order){
  const C="①②③④";
  e=e.replace(/[①②③④]/g,ch=>C[order.indexOf(C.indexOf(ch))]);
  return e.replace(/([①②③④])(은|는|이|가)/g,(m,c,p)=>{const b=(c==="①"||c==="③");
    const t=(p==="은"||p==="는")?(b?"은":"는"):(b?"이":"가"); return c+t;});
}
'''


def hero_data():
    im = Image.open(HERO).convert('RGB')
    b = io.BytesIO(); im.save(b, 'JPEG', quality=86, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()


def build_page():
    s = open(MID, encoding='utf-8').read()
    # 1) 언어 전환 장치·hreflang 제거 (기말고사는 한국어판 먼저)
    s = re.sub(r'<!-- i18n:switcher -->.*?<!-- /i18n:switcher -->', '', s, flags=re.S)
    s = re.sub(r'<link rel="alternate" hreflang=[^\n]*\n', '', s)
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">', '', s)
    # 2) 제목·메타
    s = s.replace('중간고사 시뮬레이션 — 생성형 AI의 활용전략', '기말고사 시뮬레이션 — 생성형 AI의 활용전략')
    s = s.replace('<span class="b">중간고사 시뮬레이션</span>', '<span class="b">기말고사 시뮬레이션</span>')
    s = s.replace('PIXEL LAB · MOCK EXAM', 'PIXEL LAB · FINAL MOCK EXAM')
    s = s.replace('content="2026-11-24"', f'content="{TODAY}"')
    # 3) 표지 그림
    s = re.sub(r'(<div class="hero">\s*<img class="px" src=")data:image/[a-z]+;base64,[A-Za-z0-9+/=]+(" alt=")[^"]*"',
               lambda m: m.group(1) + hero_data() + m.group(2) + '픽셀 연구실의 기말고사 준비 — 카페와 옷가게 사이에서 주문 카드를 옮기는 연구원들"', s, count=1)
    # 4) 모드·안내
    s = re.sub(r'<div class="modes">.*?</div>\s*(?=<div class="toggles">)', MODES + '\n        ', s, count=1, flags=re.S)
    s = re.sub(r'<p class="notice">.*?</p>', NOTICE, s, count=1, flags=re.S)
    # 5) 문제·장 이름·장 반복문
    s = re.sub(r'const RAW = \{.*?\};\n', lambda m: 'const RAW = ' + raw_json() + ';\n', s, count=1, flags=re.S)
    names = {c: f'제{c}장 {B.CH[c]["short"]}' for c in CHS}
    s = re.sub(r'const CH_NAME = \{.*?\};', 'const CH_NAME = ' + json.dumps(names, ensure_ascii=False) + ';', s, count=1)
    s = s.replace('["1","2","4"]', '["5","6","7"]')
    # 실제 시험지 구성(객관식 20 · 단답식 20 · OX 10)에 맞춘다
    s = s.replace('const plan={"1":{mc:8,short:5,ox:3},"2":{mc:8,short:5,ox:3},"4":{mc:8,short:6,ox:4}};',
                  'const plan={"5":{mc:7,short:7,ox:3},"6":{mc:7,short:7,ox:3},"7":{mc:6,short:6,ox:4}};')
    assert '"5":{mc:7,short:7,ox:3}' in s
    s = s.replace('const TSEC = {mc:30, ox:20, short:45};', 'const TSEC = {mc:30, ox:20, short:60};')
    s = s.replace('단답 45초', '단답 60초').replace('단답식 45초', '단답식 60초')
    s = s.replace('// 비율 배합: 객관식 24 + 단답식 16 + OX 10 = 50', '// 실제 시험 구성: 객관식 20 + 단답식 20 + OX 10 = 50')
    s = s.replace('const colors={"1":"#6f9bff","2":"#ff77b0","4":"#ffd166"};', 'const colors={"5":"#6f9bff","6":"#ff77b0","7":"#ffd166"};')
    s = re.sub(r'const TIERS=\[.*?\];', TIERS, s, count=1, flags=re.S)
    # 정답 번호(1~4)를 0부터 세는 셔플 순서와 맞춘다 (중간고사 엔진의 한 자리 밀림 수정)
    s = s.replace('it.shAns=order.indexOf(it.ans);', 'it.shAns=order.indexOf(it.ans-1);')
    assert 'order.indexOf(it.ans-1)' in s
    # 보기를 섞은 뒤 해설 속 ①~④ 언급도 화면 순서에 맞게 바꾼다 (조사 받침까지)
    s = s.replace('it.shAns=order.indexOf(it.ans-1);', 'it.shAns=order.indexOf(it.ans-1); it.expl=remapExpl(it.expl,order);', 1)
    s = s.replace('function startExam(mode){', REMAP_JS + 'function startExam(mode){', 1)
    assert 'remapExpl(it.expl,order)' in s
    s = s.replace('.loc{color:var(--dim); font-size:11px;}',
                  '.loc{color:var(--dim); font-size:11px;}\n.loc a{color:var(--amber); text-decoration:underline dotted; text-underline-offset:3px;}\n.notice a{color:var(--blue);}')
    # 6) 지식 색인
    kg = kg_raw()
    s = re.sub(r'<script type="application/json" id="kg-raw">.*?</script>',
               lambda m: '<script type="application/json" id="kg-raw">' + json.dumps(kg, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    s = re.sub(r'<script type="application/ld\+json" id="kg-ld">.*?</script>',
               lambda m: '<script type="application/ld+json" id="kg-ld">' + json.dumps(kg_ld(kg), ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    refs = [{'id': f'ch{c}', 'type': 'document', 'title': f'제{c}장 {B.CH[c]["title"]} (강의 교안)',
             'author': [{'family': '안', 'given': '상선'}], 'issued': {'date-parts': [[2026]]}, 'URL': PDF_BASE + B.CH[c]['pdf'],
             'lab': {'verified': {'title': True, 'URL': True}}} for c in CHS]
    s = re.sub(r'<script type="application/json" id="refs-csl">.*?</script>',
               lambda m: '<script type="application/json" id="refs-csl">' + json.dumps(refs, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    meta = {'title': '기말고사 시뮬레이션 — 생성형 AI의 활용전략', 'number': '02', 'series': '생성형 AI의 활용전략 — 시험 시뮬레이션',
            'date': TODAY, 'version': '1.0', 'creator': [{'name': '안상선', 'role': 'author'}],
            'contributor': [{'name': 'AI 보조 제작', 'role': 'assistant'}],
            'about': [n[0] for n in KG_NODES[:5]], 'basedOn': [r['id'] for r in refs], 'educationalLevel': '입문~중급', 'license': '',
            'url': SITE + 'index.html', 'registry': 'KG_00_registry 0.3', 'seeAlso': '../index.html',
            'suggestedCitation': '안상선 (2026). 기말고사 시뮬레이션 — 생성형 AI의 활용전략, v1.0.'}
    s = re.sub(r'<script type="application/json" id="page-meta">.*?</script>',
               lambda m: '<script type="application/json" id="page-meta">' + json.dumps(meta, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    s = s.replace('<script src="kg/kgx.js"></script>', '<script src="../kg/kgx.js"></script>')
    s = s.replace('<meta name="dcterms.isPartOf" content="기말고사 시뮬레이션 — 생성형 AI의 활용전략">',
                  '<meta name="dcterms.isPartOf" content="생성형 AI의 활용전략 — 시험 시뮬레이션">')
    # 7) 핵심 정리 · PDF로 뽑기
    import extras
    s = extras.apply(s)
    # 8) 검사
    for w in ['중간고사 리뷰', '"1":', 'startExam(\'1\')']:
        assert w not in s, w
    bad = [w for w in FORBID if w in re.sub(r'base64,[A-Za-z0-9+/=]+', '', s)]
    assert not bad, bad
    open(os.path.join(FINAL, 'index.html'), 'w', encoding='utf-8').write(s)
    print('final/index.html', len(s) // 1024, 'KB')


# ── 해설집 PDF ──
PDF_CSS = '''
@page{size:A4;margin:16mm 15mm 18mm}
body{font-family:'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#1d2230;font-size:10.5pt;line-height:1.65}
h1{font-size:22pt;margin:0 0 4pt}
.sub{font-size:11.5pt;font-weight:700;margin:0 0 4pt}
.meta{font-size:8.5pt;color:#667;border-bottom:1.5px solid #222;padding-bottom:6pt;margin-bottom:14pt}
h2{font-size:13pt;margin:18pt 0 8pt;padding-bottom:3pt;border-bottom:1px solid #ccd}
.q{break-inside:avoid;margin:0 0 12pt;padding-bottom:9pt;border-bottom:1px dashed #d5d8e0}
.qh{font-weight:800;margin-bottom:2pt}.qh .st{color:#d98a00;font-weight:700;font-size:9pt}
.qt{font-weight:700;margin-bottom:4pt}
.opts{margin:2pt 0 4pt 4pt}.opts div{margin:1pt 0}
.bogibox{display:block;border:1px solid #bbc;border-radius:4px;padding:4pt 8pt;margin:4pt 0;font-weight:400;background:#f6f7fa}
.ans{font-weight:800;margin-top:3pt}.ex{margin-top:2pt}
.loc{display:block;color:#7a5a00;font-size:8.5pt;margin-top:2pt}
.end{text-align:center;color:#667;font-size:9pt;margin-top:20pt}
'''
NUMS = ['①', '②', '③', '④']


def strip_loc(e):
    return re.sub(r"<br><span class='loc'>.*?</span>$", '', e)


def pdf_html(ch):
    b = B.BANK[ch]
    t = B.CH[ch]['title']
    H = [f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>기말고사 대비 — 제{ch}장 {html.escape(t)} 모의 기말고사 해설집</title><style>{PDF_CSS}</style></head><body>',
         '<h1>기말고사 대비</h1>', f'<p class="sub">생성형 AI의 활용전략 — 제{ch}장 {html.escape(t)} · 모의 기말고사 해설집</p>',
         '<p class="meta">객관식 12문항 · OX 5문항 · 단답식 8문항 — 총 25문항 ｜ 해설에는 제' + ch + '장 교안 PDF의 해당 쪽을 표기</p>']

    def st(s):
        return f' <span class="st">{s}</span>' if s else ''
    H.append('<h2>📘 객관식 문제 (12문제)</h2>')
    for i, (s, q, o, a, e, l) in enumerate(b['mc'], 1):
        H.append(f'<div class="q"><div class="qh">문제 {i:02d}{st(s)}</div><div class="qt">{q}</div><div class="opts">'
                 + ''.join(f'<div>{NUMS[k]} {html.escape(x)}</div>' for k, x in enumerate(o))
                 + f'</div><div class="ans">정답: {NUMS[a-1]}</div><div class="ex">해설: {e}</div><span class="loc">📍 {html.escape(loc_text(l))}</span></div>')
    H.append('<h2>⭕ OX 문제 (5문제)</h2>')
    for i, (q, a, e, l) in enumerate(b['ox'], 1):
        H.append(f'<div class="q"><div class="qh">문제 {i:02d}</div><div class="qt">{q}</div><div class="ans">정답: {a}</div>'
                 f'<div class="ex">해설: {e}</div><span class="loc">📍 {html.escape(loc_text(l))}</span></div>')
    H.append('<h2>✏️ 단답식 문제 (8문제)</h2>')
    for i, (s, q, a, e, l) in enumerate(b['short'], 1):
        H.append(f'<div class="q"><div class="qh">문제 {i:02d}{st(s)}</div><div class="qt">{q}</div><div class="ans">정답: {html.escape(a)}</div>'
                 f'<div class="ex">해설: {e}</div><span class="loc">📍 {html.escape(loc_text(l))}</span></div>')
    H.append('<p class="end">— 모의 기말고사 끝 · 시뮬레이션 HTML(50문제)로 실전 점검까지 —</p></body></html>')
    return '\n'.join(H)


def build_pdfs():
    from playwright.sync_api import sync_playwright
    os.makedirs(os.path.join(FINAL, 'pdfs'), exist_ok=True)
    foot = ('<div style="width:100%;font-size:8px;color:#888;padding:0 15mm;display:flex;justify-content:space-between;'
            'font-family:Noto Sans CJK KR,sans-serif"><span>기말고사 대비</span><span class="pageNumber"></span></div>')
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = br.new_page()
        for ch in CHS:
            pg.set_content(pdf_html(ch), wait_until='load')
            out = os.path.join(FINAL, 'pdfs', f'mock-final-ch{ch}.pdf')
            pg.pdf(path=out, format='A4', print_background=True, display_header_footer=True,
                   header_template='<div></div>', footer_template=foot,
                   margin={'top': '16mm', 'bottom': '18mm', 'left': '15mm', 'right': '15mm'})
            print(out, os.path.getsize(out) // 1024, 'KB')
        # 페이지의 'PDF로 뽑기'와 똑같은 출력으로 전체판 3종을 미리 만든다
        pg = br.new_page()
        pg.goto('file://' + os.path.join(FINAL, 'index.html'))
        pg.wait_for_timeout(300)
        for kind, name in [('full', 'final-quiz-all'), ('sheet', 'final-worksheet-all'), ('summary', 'final-summary')]:
            pg.evaluate(f'buildPrint("{kind}","all")')
            pg.emulate_media(media='print')
            out = os.path.join(FINAL, 'pdfs', name + '.pdf')
            pg.pdf(path=out, format='A4', print_background=True, display_header_footer=True,
                   header_template='<div></div>', footer_template=foot,
                   margin={'top': '16mm', 'bottom': '18mm', 'left': '15mm', 'right': '15mm'})
            pg.evaluate('endPrint()')
            print(out, os.path.getsize(out) // 1024, 'KB')
        br.close()


if __name__ == '__main__':
    build_page()
    if '--pdf' in sys.argv:
        build_pdfs()
