# 🎮 생성형 AI의 활용전략 — 기말고사 시뮬레이션

「생성형 AI의 활용전략」 기말고사 범위(제5·6·7장)를 픽셀아트 게임으로 복습하는 **50문제 모의고사 시뮬레이션**입니다. 중간고사 시뮬레이션과 같은 방식으로 움직입니다.

> ▶ **바로 플레이**: https://adminmrobo.github.io/Gen_AI_Hannam_univ/final/
> ◀ 중간고사 시뮬레이션: https://adminmrobo.github.io/Gen_AI_Hannam_univ/

## 시험 범위

| 장 | 제목 | 주요 내용 | 교안 PDF |
|---|---|---|---|
| 제5장 | 프롬프트 엔지니어링 활용 — 창업 업종분석 (카페 · 패션몰) | 5단계 흐름 · 패션 퍼널과 민감도 · 카페 7단계 · RTP-ASK-FC · 문제 분해 7단계 · 브랜딩 자산 | [ch05_lecture.pdf](https://adminmrobo.github.io/generative-ai-prompt-strategy/docs/pdf/ch05_lecture.pdf) |
| 제6장 | 프롬프트 엔지니어링 활용 — 창업 프로세스 실습 | R·T·P·A·S·K·F·C 8뼈대 · SMART · 가격 자기일관성 · 샘플링 투표 · 선택추론 · REACT · RAG · 생각트리 · 브랜드 8단계 | [ch06_lecture.pdf](https://adminmrobo.github.io/generative-ai-prompt-strategy/docs/pdf/ch06_lecture.pdf) |
| 제7장 | 캐릭터 디자인을 위한 프롬프트 | 6요소 · 도구별 역할 · 멀티모달 · 시점과 앵글 · 감정 강도 · R-T-S-C · Stickman · JSON 사양서 · 샷 타입 · 3점 조명 | [ch07_lecture.pdf](https://adminmrobo.github.io/generative-ai-prompt-strategy/docs/pdf/ch07_lecture.pdf) |

## 구성

- **4가지 모드**: 전체 50문제(객관식 24 · 단답식 16 · OX 10, 장 비율대로 매번 새로 뽑음) + 장별 25문제 × 3
- **문항 은행**: 장마다 객관식 12 · OX 5 · 단답식 8 = 75문항. 난이도 표시 ⭐(중) · ⭐⭐(어려움)
- **해설과 교안 쪽 표시**: 문항마다 해설 끝에 「제N장 교안」 p.쪽 · 절·그림 번호가 붙고, 누르면 교안 PDF의 그 쪽이 바로 열립니다.
- 타이머(객관식 30초 · OX 20초 · 단답식 45초), 칩튠 효과음, 점수별 연구원 표정 6단계, 장별 정답률 막대, 틀린 문항 다시 보기는 중간고사와 같습니다.

## 해설집 PDF

| 파일 | 내용 |
|---|---|
| [pdfs/mock-final-ch5.pdf](pdfs/mock-final-ch5.pdf) | 제5장 모의 기말고사 해설집 (25문항) |
| [pdfs/mock-final-ch6.pdf](pdfs/mock-final-ch6.pdf) | 제6장 모의 기말고사 해설집 (25문항) |
| [pdfs/mock-final-ch7.pdf](pdfs/mock-final-ch7.pdf) | 제7장 모의 기말고사 해설집 (25문항) |

## 폴더 구성

```
final/
├── index.html          ← 시뮬레이션 본체 (단일 파일 — 그림·효과음 내장, 지식 색인은 ../kg/kgx.js)
├── pdfs/               ← 장별 해설집 PDF 3종
└── tools/
    ├── bank.py         ← 문제 은행 (문제 · 보기 · 정답 · 해설 · 교안 쪽)
    ├── build_final.py  ← 중간고사 엔진을 가져와 기말고사 페이지와 해설집 PDF를 만듦
    └── hero.jpg        ← 표지 그림 (900×600 픽셀아트)
```

## 다시 만들기

문제를 고칠 때는 `tools/bank.py`만 고친 뒤 아래를 실행합니다.

```bash
cd final/tools
python3 build_final.py         # index.html
python3 build_final.py --pdf   # index.html + 해설집 PDF 3종 (Playwright · Chrome 필요)
```

빌더는 장마다 문항 수(12 · 5 · 8)와 정답 번호(1~4)를 검사하고, 금지어가 있으면 멈춥니다.
