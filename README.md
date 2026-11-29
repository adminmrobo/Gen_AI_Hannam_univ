**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 🎮 생성형 AI의 활용전략 — 중간고사 시뮬레이션

「생성형 AI의 활용전략」 중간고사 범위(제1·2·4장)를 픽셀아트 게임으로 복습하는
**50문제 모의고사 시뮬레이션**입니다. 브라우저에서 바로 실행됩니다.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (배포 후 위 링크를 실제 주소로 바꿔 주세요)

![타이틀 화면](screenshot.png)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 특징

- **4가지 모드** — 전체 50문제(챕터 비율 배합: 객관식 24 · 단답식 16 · OX 10) + 챕터별 25문제 × 3
- **문항 유형** — 객관식 · OX · 단답식(예시 정답 확인 후 자가 채점)
- ⏱ **타이머** — 객관식 30초 · OX 20초 · 단답식 45초, 마지막 5초 틱음, 초과 시 자동 오답 처리 (토글로 OFF 가능)
- 🔊 **칩튠 효과음** — 정답·오답·3연속 스트릭·타임업·결과 멜로디 (Web Audio API 합성, 외부 음원 파일 없음)
- 😍 **점수별 캐릭터 표정 6단계** — 90↑ 환희 / 80↑ 득의양양 / 70↑ 결의 / 60↑ 경악 / 40↑ 졸림 / 그 밑에 오열
- 매 실행마다 **새 랜덤 구성 + 선택지 셔플**, 문항마다 **해설 + 리뷰 PDF 위치 표기**
- 결과 화면에 **챕터별 정답률 막대 + 틀린 문항 리뷰 모드**, 키보드 조작 지원(1~4, O/X, Enter)

## 🗂 저장소 구성

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages 배포 방법

### 방법 A — 웹에서 클릭만으로 (추천)

1. GitHub 로그인 → 우측 상단 **+** → **New repository**
2. 저장소명 입력(예: `midterm-sim`) → **Public** 선택 → **Create repository**
3. 저장소 화면의 **"uploading an existing file"** 링크 클릭
4. 이 폴더의 `index.html`, `README.md`, `.nojekyll`, `pdfs/`(폴째로), `screenshot.png`를 **모두 드래그** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 방법 B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 모의고사 PDF (문제 → 정답 → 해설 + 리뷰 PDF 위치 표기)

| 챕터 | 문항 구성 | 파일 |
|---|---|---|
| 제1장 생성형 AI의 개념 및 작동원리 | 객관식 12 · OX 5 · 단답식 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 제2장 프롬프트 엔지니어링의 이해와 개념 | 객관식 12 · OX 5 · 단답식 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 제4장 대학생을 위한 프롬프트 활용 | 객관식 12 · OX 5 · 단답식 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 기술 노트

- 순수 HTML/CSS/JS **단일 파일** — 빌드·설치 없이 정적 호스팅 어디서든 동작
- 픽셀 폰트: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / 캐릭터·배경 이미지: base64 내장
- 효과음: Web Audio API 오실레이터 합성 — 저작권 걱정 없는 자체 생성음
- 문제 출처: 강의 「중간고사 리뷰」 요약 PDF(1·2·4장) 기반 자체 제작 문항

---

<a id="en"></a>

# 🎮 Strategies for Using Generative AI — Midterm Simulation

A pixel-art game for reviewing the midterm scope (Chapters 1, 2, and 4) of "Strategies for Using Generative AI"
It is a **50-question mock exam simulation**. It runs directly in the browser.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (After deployment, replace the link above with the actual address.)

![Title screen](screenshot.png)

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. The chosen language is remembered in the browser.
- Auto switch: when first visiting the Korean page, if the browser language is a supported one, it switches to that language edition. If you enter through a translated address, it opens as is.
- Append `?lang=en` style to the address to open directly in that language.
- Language edition files are of the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View directly |
|---|---|---|
| 한국어 | `index.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Features

- **4 modes** — Full 50 questions (chapter-ratio mix: 24 multiple choice · 16 short answer · 10 true/false) + 25 questions × 3 per chapter
- **Question types** — Multiple choice · True/False · Short answer (self-grade against the sample answer)
- ⏱ **Timer** — Multiple choice 30s · True/False 20s · Short answer 45s, tick sound in the last 5 seconds, auto-marked wrong on timeout (can be turned off)
- 🔊 **Chiptune sound effects** — Melodies for correct, wrong, 3-in-a-row streak, time up, and results (synthesized with the Web Audio API, no external audio files)
- 😍 **Character expressions by score, 6 tiers** — 90+ ecstatic / 80+ smug / 70+ determined / 60+ shocked / 40+ sleepy / below that, in tears
- Every run gets a **new random set and shuffled choices**, with an **explanation and review PDF location** for each question
- Results screen shows **per-chapter accuracy bars and a wrong-answer review mode**, with keyboard controls (1–4, O/X, Enter)

## 🗂 Repository structure

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 How to deploy on GitHub Pages

### Method A — Click-only on the web (recommended)

1. Log in to GitHub → top right **+** → **New repository**
2. Enter a repository name (e.g. `midterm-sim`) → select **Public** → **Create repository**
3. Click the **"uploading an existing file"** link on the repository page
4. **Drag all of** `index.html`, `README.md`, `.nojekyll`, `pdfs/` (whole folder), and `screenshot.png` from this folder → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### Method B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 Mock exam PDF (questions → answers → explanations + review PDF locations)

| Chapter | Question mix | Files |
|---|---|---|
| Chapter 1: Concepts and Operating Principles of Generative AI | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chapter 2: Understanding and Concepts of Prompt Engineering | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chapter 4: Prompt Use for University Students | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Technical notes

- A **single file** of plain HTML/CSS/JS — no build or install, runs on any static host
- Pixel font: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / Character and background images: embedded as base64
- Sound effects: Web Audio API oscillator synthesis — self-generated sounds with no copyright concerns
- Question source: Original questions based on the summary PDF of the lecture "Midterm Review" (Chapters 1, 2, and 4)

---

<a id="zh"></a>

# 🎮 生成式 AI 的应用策略——期中模拟

用像素风游戏复习《生成式 AI 的应用策略》期中范围（第 1、2、4 章）的
**50 题模拟考**，可直接在浏览器中运行。

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> （部署后请将上方链接替换为实际地址）

![标题画面](screenshot.png)

## 语言

本系列可以阅读韩语原版以及 6 种外语版本。

- 选择方法：可在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持语言，将自动切换到该语言版本。若通过译文版地址进入，则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特色

- **4种模式** — 全部50题（按章节比例组合：选择题24 · 简答题16 · 判断题10）+ 每章25题 × 3
- **题型** — 选择题 · 判断题 · 简答题（查看示例答案后自行评分）
- ⏱ **计时器** — 选择题30秒 · 判断题20秒 · 简答题45秒，最后5秒滴答提示，超时自动判为错误（可用开关关闭）
- 🔊 **8位风格音效** — 正确·错误·3连击·时间到·结果旋律（Web Audio API合成，无外部音频文件）
- 😍 **按分数切换的角色表情6阶段** — 90↑ 欢呼 / 80↑ 得意 / 70↑ 坚定 / 60↑ 惊愕 / 40↑ 困倦 / 以下 哭泣
- 每次运行都会**重新随机组卷并打乱选项**，每题附**解析 + 复习PDF位置标注**
- 结果页面提供**各章正确率柱状图 + 错题复习模式**，支持键盘操作（1~4、O/X、Enter）

## 🗂 仓库结构

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages 部署方法

### 方法A — 网页点击即可完成（推荐）

1. 登录 GitHub → 右上角 **+** → **New repository**
2. 输入仓库名（例如 `midterm-sim`）→ 选择 **Public** → **Create repository**
3. 点击仓库页面中的 **"uploading an existing file"** 链接
4. 将本文件夹中的 `index.html`、`README.md`、`.nojekyll`、整个 `pdfs/` 文件夹、`screenshot.png` **全部拖入** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 方法B — git 命令行

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 模拟试卷PDF（题目 → 答案 → 解析 + 复习PDF位置标注）

| 章节 | 题目构成 | 文件 |
|---|---|---|
| 第 1 章 生成式 AI 的概念与运作原理 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第 2 章 提示工程的理解与概念 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第 4 章 面向大学生的提示应用 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技术说明

- 纯 HTML/CSS/JS **单文件** — 无需构建或安装，可在任何静态托管环境中运行
- 像素字体：[Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN） / 角色·背景图片：内嵌 base64
- 音效：Web Audio API 振荡器合成 — 原创生成音，无版权顾虑
- 题目来源：基于课程「期中复习」摘要PDF（第1·2·4章）自制题目

---

<a id="ja"></a>

# 🎮 生成AIの活用戦略 — 中間試験シミュレーション

「生成AIの活用戦略」の中間試験範囲（第1・2・4章）をドット絵のゲームで復習する
**50問の模試シミュレーション**です。ブラウザですぐに実行できます。

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> （デプロイ後、上のリンクを実際のアドレスに置き換えてください）

![タイトル画面](screenshot.png)

## 言語

このシリーズは、韓国語の原本と6つの外国語版で見ることができます。

- 選び方: 画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版に移動します。翻訳版のアドレスから入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐに開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特徴

- **4つのモード** — 全体50問（章ごとの配分：択一式24・記述式16・○×10）＋ 章ごと25問 × 3
- **問題形式** — 択一式・○×・記述式（模範解答を確認して自己採点）
- ⏱ **タイマー** — 択一式30秒・○×20秒・記述式45秒、残り5秒でティック音、時間切れは自動で不正解（トグルでOFF可能）
- 🔊 **チップチューン効果音** — 正解・不正解・3連続ストリーク・タイムアップ・結果のメロディ（Web Audio API合成、外部音源ファイルなし）
- 😍 **スコア別キャラクター表情6段階** — 90↑ 歓喜 / 80↑ 得意げ / 70↑ 決意 / 60↑ 驚愕 / 40↑ 眠気 / それ未満は号泣
- 実行のたびに**新しいランダム構成＋選択肢シャッフル**、問題ごとに**解説＋レビューPDFの位置表示**
- 結果画面に**章別正答率バー＋不正解問題のレビューモード**、キーボード操作対応（1〜4、O/X、Enter）

## 🗂 リポジトリ構成

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pagesへのデプロイ方法

### 方法A — Webでクリックだけ（おすすめ）

1. GitHubにログイン → 右上の **+** → **New repository**
2. リポジトリ名を入力（例: `midterm-sim`）→ **Public** を選択 → **Create repository**
3. リポジトリ画面の **"uploading an existing file"** リンクをクリック
4. このフォルダの `index.html`、`README.md`、`.nojekyll`、`pdfs/`（フォルダごと）、`screenshot.png` を**すべてドラッグ** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 方法B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 模擬試験PDF（問題 → 正解 → 解説＋レビューPDFの位置表示）

| 章 | 問題構成 | ファイル |
|---|---|---|
| 第1章 生成AIの概念と作動原理 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第2章 プロンプトエンジニアリングの理解と概念 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第4章 大学生のためのプロンプト活用 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技術ノート

- 純粋なHTML/CSS/JSの**単一ファイル** — ビルドやインストール不要、どの静的ホスティングでも動作
- ピクセルフォント: [Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN）／キャラクター・背景画像: base64埋め込み
- 効果音: Web Audio APIのオシレーター合成 — 著作権の心配がない自作音
- 問題の出典: 講義「中間試験レビュー」の要約PDF（1・2・4章）に基づく自作問題

---

<a id="uz"></a>

# 🎮 Generativ AI dan foydalanish strategiyasi — oraliq imtihon simulyatsiyasi

«Generativ AI dan foydalanish strategiyasi» oraliq imtihon materiali (1, 2 va 4-boblar) ni piksel-art oʻyin shaklida takrorlash
**50 savollik sinov simulyatsiyasi**. Brauzerda bevosita ishlaydi.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (Joylashtirgandan keyin yuqoridagi havolani haqiqiy manzil bilan almashtiring)

![Sarlavha ekrani](screenshot.png)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrilishi mumkin.

- Tanlash usuli: sahifa yuqorisidagi 🌐 til tanlash ro'yxati yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys tilidagi sahifaga birinchi kirganingizda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tildagi variantga o'tadi. Tarjima manzili orqali kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shilsa, o'sha tilda to'g'ridan-to'g'ri ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Xususiyatlar

- **4 xil rejim** — jami 50 ta savol (bob nisbati bo'yicha aralash: test 24 · qisqa javob 16 · to'g'ri/noto'g'ri 10) + har bob bo'yicha 25 ta savol × 3
- **Savol turlari** — test · to'g'ri/noto'g'ri · qisqa javob (namunaviy javobni ko'rib, o'zingiz baholaysiz)
- ⏱ **Taymer** — test 30 soniya · to'g'ri/noto'g'ri 20 soniya · qisqa javob 45 soniya; oxirgi 5 soniyada tik ovozi, vaqt tugasa avtomatik noto'g'ri deb hisoblanadi (almashtirgich bilan o'chirish mumkin)
- 🔊 **Chiptyun effektlari** — to'g'ri/noto'g'ri javob, 3 ketma-ket to'g'ri, vaqt tugashi va natija kuylari (Web Audio API bilan sintez, tashqi audio fayl yo'q)
- 😍 **Ballga qarab qahramon ifodasi, 6 bosqich** — 90+ quvonch / 80+ g'alaba / 70+ qat'iyat / 60+ hayrat / 40+ uyquchanlik / undan past: yig'lash
- Har bir ishga tushirishda **yangi tasodifiy tuzilma + variantlar aralashtiriladi**, har bir savolda **izoh + sharh PDF joylashuvi** ko'rsatiladi
- Natija ekranida **bob bo'yicha to'g'ri javoblar foizi grafigi + noto'g'ri savollarni qayta ko'rish rejimi**, klaviatura bilan boshqarish (1~4, O/X, Enter)

## 🗂 Omborning tuzilishi

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages'ga joylash usuli

### A usul — faqat veb orqali, bosish bilan (tavsiya etiladi)

1. GitHub'ga kiring → o'ng yuqori burchakdagi **+** → **New repository**
2. Ombor nomini kiriting (masalan: `midterm-sim`) → **Public** ni tanlang → **Create repository**
3. Ombor sahifasida **"uploading an existing file"** havolasini bosing
4. Bu papkadagi `index.html`, `README.md`, `.nojekyll`, `pdfs/` (butunlay), `screenshot.png` fayllarini **hammasini sudrab olib keling** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### B usul — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 Sinov PDF (savol → javob → izoh + sharh PDF joylashuvi)

| Bob | Savollar tarkibi | Fayllar |
|---|---|---|
| 1-bob. Generativ AI tushunchasi va ishlash prinsipi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 2-bob. Prompt muhandisligini tushunish va tushunchasi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 4-bob. Talabalar uchun prompt'dan foydalanish | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Texnik eslatmalar

- Sof HTML/CSS/JS **bitta fayl** — qurish yoki o'rnatish talab qilinmaydi, statik hosting'ning istalgan joyida ishlaydi
- Piksel shrift: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / qahramon va fon rasmlari: base64 ichiga joylangan
- Ovozli effektlar: Web Audio API oscillator sintezi — mualliflik huquqi muammosiz, o'zimiz yaratgan ovozlar
- Savollar manbasi: dars «O'rta muddatli nazorat sharhi» xulosa PDF (1, 2, 4-boblar) asosida o'zimiz tuzilgan savollar

---

<a id="ru"></a>

# 🎮 Стратегия использования генеративного ИИ — симуляция промежуточного экзамена

Пиксельная игра для повторения главы 1–2 и 4 «Стратегии использования генеративного ИИ».
**Симуляция пробного экзамена на 50 вопросов**. Запускается прямо в браузере.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (После публикации замените ссылку выше на реальный адрес.)

![Титульный экран](screenshot.png)

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоперевод: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы уже открыли переводную версию по ссылке, она открывается без изменений.
- Добавьте в конец адреса `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Особенности

- **4 режима** — полный тест из 50 вопросов (смешанный по главам: 24 с выбором · 16 короткого ответа · 10 верно/неверно) + по 25 вопросов на каждую главу × 3
- **Типы вопросов** — с выбором · верно/неверно · короткий ответ (сверка с примерным ответом, самопроверка)
- ⏱ **Таймер** — выбор 30 с · верно/неверно 20 с · короткий ответ 45 с, тиканье за последние 5 с, автоматический неверный ответ по истечении времени (можно выключить переключателем)
- 🔊 **Чиптюн-звуки** — мелодии для верного и неверного ответа, серии из 3 верных, окончания времени и результата (синтез Web Audio API, без внешних аудиофайлов)
- 😍 **6 выражений персонажа по баллам** — 90+ восторг / 80+ торжество / 70+ решимость / 60+ изумление / 40+ сонливость / ниже — слёзы
- При каждом запуске **новый случайный состав и перемешанные варианты**, у каждого вопроса **пояснение + указание места в PDF с обзором**
- На экране результатов **полоса правильных ответов по главам и режим повтора неверных вопросов**, поддержка клавиатуры (1–4, O/X, Enter)

## 🗂 Состав репозитория

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Как развернуть на GitHub Pages

### Способ A — полностью в браузере, кликами (рекомендуется)

1. Войдите в GitHub → в правом верхнем углу нажмите **+** → **New repository**
2. Введите имя репозитория (например, `midterm-sim`) → выберите **Public** → **Create repository**
3. На странице репозитория нажмите ссылку **"uploading an existing file"**
4. **Перетащите все** из этой папки: `index.html`, `README.md`, `.nojekyll`, папку `pdfs/` (целиком) и `screenshot.png` → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### Способ B — через git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 PDF пробного экзамена (вопросы → ответы → пояснения + указание места в PDF с обзором)

| Глава | Состав вопросов | Файлы |
|---|---|---|
| Глава 1. Понятие и принципы работы генеративного ИИ | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Глава 2. Понимание и концепции промпт-инжиниринга | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Глава 4. Использование промптов для студентов | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Технические заметки

- **Один файл** на чистом HTML/CSS/JS — без сборки и установки, работает на любом статическом хостинге
- Пиксельный шрифт: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / изображения персонажей и фон: встроены в base64
- Звуки: синтез осцилляторами Web Audio API — собственные звуки без проблем с авторскими правами
- Источник вопросов: собственные вопросы на основе сводного PDF лекции «Обзор к промежуточному экзамену» (главы 1, 2, 4)

---

<a id="vi"></a>

# 🎮 Chiến lược ứng dụng AI tạo sinh — Mô phỏng ôn thi giữa kỳ

Trò chơi pixel art ôn tập phạm vi thi giữa kỳ của giáo trình 「Chiến lược ứng dụng AI tạo sinh」 (chương 1, 2, 4).
**Mô phỏng đề thi thử 50 câu**. Chạy trực tiếp trên trình duyệt.

> ▶ **Chơi ngay**: `https://<사용자명>.github.io/<저장소명>/`
> (Sau khi triển khai, hãy thay đường dẫn trên bằng địa chỉ thực tế.)

![Màn hình tiêu đề](screenshot.png)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở trực tiếp bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Đặc điểm

- **4 chế độ** — Toàn bộ 50 câu (phối tỉ lệ theo chương: trắc nghiệm 24 · điền đáp án ngắn 16 · Đúng/Sai 10) + 25 câu theo từng chương × 3
- **Loại câu hỏi** — Trắc nghiệm · Đúng/Sai · Điền đáp án ngắn (tự chấm sau khi xem đáp án mẫu)
- ⏱ **Bộ hẹn giờ** — Trắc nghiệm 30 giây · Đúng/Sai 20 giây · Điền đáp án ngắn 45 giây, tiếng tích 5 giây cuối, quá giờ tự động tính là sai (có thể tắt bằng công tắc)
- 🔊 **Hiệu ứng âm chiptune** — Giai điệu đúng · sai · chuỗi 3 câu liên tiếp · hết giờ · kết quả (tổng hợp bằng Web Audio API, không có tệp nhạc bên ngoài)
- 😍 **Biểu cảm nhân vật theo điểm, 6 cấp** — 90↑ Vui sướng / 80↑ Đắc ý / 70↑ Quyết tâm / 60↑ Kinh ngạc / 40↑ Buồn ngủ / Dưới đó là Khóc nức nở
- Mỗi lần chạy **bộ câu hỏi ngẫu nhiên mới + xáo trộn lựa chọn**, mỗi câu có **giải thích + chỉ dẫn vị trí trong PDF ôn tập**
- Màn hình kết quả có **biểu đồ cột tỉ lệ đúng theo chương + chế độ xem lại các câu sai**, hỗ trợ thao tác bàn phím (1~4, O/X, Enter)

## 🗂 Cấu trúc kho lưu trữ

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Cách triển khai trên GitHub Pages

### Cách A — Chỉ nhấp chuột trên web (khuyến nghị)

1. Đăng nhập GitHub → nhấn **+** ở góc trên bên phải → **New repository**
2. Nhập tên kho (ví dụ: `midterm-sim`) → chọn **Public** → **Create repository**
3. Nhấn vào liên kết **"uploading an existing file"** trên trang kho
4. **Kéo thả tất cả** `index.html`, `README.md`, `.nojekyll`, thư mục `pdfs/` (cả thư mục), `screenshot.png` trong thư mục này → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. Sau 1~2 phút, khi `https://<사용자명>.github.io/<저장소명>/` mở được là hoàn tất 🎉

### Cách B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 Nếu đặt tên repository là `<사용자명>.github.io`, trang sẽ chạy ngay ở thư mục gốc (`/`) của địa chỉ.

## 📄 PDF đề thi thử (câu hỏi → đáp án → giải thích + chỉ dẫn vị trí trong PDF ôn tập)

| Chương | Cấu trúc câu hỏi | Tệp |
|---|---|---|
| Chương 1. Khái niệm và nguyên lý hoạt động của AI tạo sinh | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chương 2. Hiểu biết và khái niệm về kỹ thuật prompt | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chương 4. Ứng dụng prompt dành cho sinh viên đại học | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Ghi chú kỹ thuật

- **Một tệp duy nhất** viết bằng HTML/CSS/JS thuần — không cần build hay cài đặt, chạy trên mọi dịch vụ lưu trữ tĩnh
- Phông chữ pixel: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / Ảnh nhân vật·nền: nhúng base64
- Âm thanh: tổng hợp dao động bằng Web Audio API — âm thanh tự tạo, không lo bản quyền
- Nguồn câu hỏi: câu hỏi tự soạn dựa trên PDF tóm tắt bài giảng 「Ôn tập giữa kỳ」 (Chương 1·2·4)

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 🎮 Strategies for Using Generative AI — Midterm Simulation

A pixel-art game for reviewing the midterm scope (Chapters 1, 2, and 4) of "Strategies for Using Generative AI"
It is a **50-question mock exam simulation**. It runs directly in the browser.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (After deployment, replace the link above with the actual address.)

![Title screen](screenshot.png)

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. The chosen language is remembered in the browser.
- Auto switch: when first visiting the Korean page, if the browser language is a supported one, it switches to that language edition. If you enter through a translated address, it opens as is.
- Append `?lang=en` style to the address to open directly in that language.
- Language edition files are of the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View directly |
|---|---|---|
| 한국어 | `index.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Features

- **4 modes** — Full 50 questions (chapter-ratio mix: 24 multiple choice · 16 short answer · 10 true/false) + 25 questions × 3 per chapter
- **Question types** — Multiple choice · True/False · Short answer (self-grade against the sample answer)
- ⏱ **Timer** — Multiple choice 30s · True/False 20s · Short answer 45s, tick sound in the last 5 seconds, auto-marked wrong on timeout (can be turned off)
- 🔊 **Chiptune sound effects** — Melodies for correct, wrong, 3-in-a-row streak, time up, and results (synthesized with the Web Audio API, no external audio files)
- 😍 **Character expressions by score, 6 tiers** — 90+ ecstatic / 80+ smug / 70+ determined / 60+ shocked / 40+ sleepy / below that, in tears
- Every run gets a **new random set and shuffled choices**, with an **explanation and review PDF location** for each question
- Results screen shows **per-chapter accuracy bars and a wrong-answer review mode**, with keyboard controls (1–4, O/X, Enter)

## 🗂 Repository structure

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 How to deploy on GitHub Pages

### Method A — Click-only on the web (recommended)

1. Log in to GitHub → top right **+** → **New repository**
2. Enter a repository name (e.g. `midterm-sim`) → select **Public** → **Create repository**
3. Click the **"uploading an existing file"** link on the repository page
4. **Drag all of** `index.html`, `README.md`, `.nojekyll`, `pdfs/` (whole folder), and `screenshot.png` from this folder → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### Method B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 Mock exam PDF (questions → answers → explanations + review PDF locations)

| Chapter | Question mix | Files |
|---|---|---|
| Chapter 1: Concepts and Operating Principles of Generative AI | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chapter 2: Understanding and Concepts of Prompt Engineering | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chapter 4: Prompt Use for University Students | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Technical notes

- A **single file** of plain HTML/CSS/JS — no build or install, runs on any static host
- Pixel font: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / Character and background images: embedded as base64
- Sound effects: Web Audio API oscillator synthesis — self-generated sounds with no copyright concerns
- Question source: Original questions based on the summary PDF of the lecture "Midterm Review" (Chapters 1, 2, and 4)

---

<a id="en"></a>

# 🎮 Strategies for Using Generative AI — Midterm Simulation

A pixel-art game for reviewing the midterm scope (Chapters 1, 2, and 4) of "Strategies for Using Generative AI"
It is a **50-question mock exam simulation**. It runs directly in the browser.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (After deployment, replace the link above with the actual address.)

![Title screen](screenshot.png)

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. The chosen language is remembered in the browser.
- Auto switch: when first visiting the Korean page, if the browser language is a supported one, it switches to that language edition. If you enter through a translated address, it opens as is.
- Append `?lang=en` style to the address to open directly in that language.
- Language edition files are of the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View directly |
|---|---|---|
| 한국어 | `index.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Features

- **4 modes** — Full 50 questions (chapter-ratio mix: 24 multiple choice · 16 short answer · 10 true/false) + 25 questions × 3 per chapter
- **Question types** — Multiple choice · True/False · Short answer (self-grade against the sample answer)
- ⏱ **Timer** — Multiple choice 30s · True/False 20s · Short answer 45s, tick sound in the last 5 seconds, auto-marked wrong on timeout (can be turned off)
- 🔊 **Chiptune sound effects** — Melodies for correct, wrong, 3-in-a-row streak, time up, and results (synthesized with the Web Audio API, no external audio files)
- 😍 **Character expressions by score, 6 tiers** — 90+ ecstatic / 80+ smug / 70+ determined / 60+ shocked / 40+ sleepy / below that, in tears
- Every run gets a **new random set and shuffled choices**, with an **explanation and review PDF location** for each question
- Results screen shows **per-chapter accuracy bars and a wrong-answer review mode**, with keyboard controls (1–4, O/X, Enter)

## 🗂 Repository structure

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 How to deploy on GitHub Pages

### Method A — Click-only on the web (recommended)

1. Log in to GitHub → top right **+** → **New repository**
2. Enter a repository name (e.g. `midterm-sim`) → select **Public** → **Create repository**
3. Click the **"uploading an existing file"** link on the repository page
4. **Drag all of** `index.html`, `README.md`, `.nojekyll`, `pdfs/` (whole folder), and `screenshot.png` from this folder → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### Method B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 Mock exam PDF (questions → answers → explanations + review PDF locations)

| Chapter | Question mix | Files |
|---|---|---|
| Chapter 1: Concepts and Operating Principles of Generative AI | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chapter 2: Understanding and Concepts of Prompt Engineering | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chapter 4: Prompt Use for University Students | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Technical notes

- A **single file** of plain HTML/CSS/JS — no build or install, runs on any static host
- Pixel font: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / Character and background images: embedded as base64
- Sound effects: Web Audio API oscillator synthesis — self-generated sounds with no copyright concerns
- Question source: Original questions based on the summary PDF of the lecture "Midterm Review" (Chapters 1, 2, and 4)

---

<a id="zh"></a>

# 🎮 生成式 AI 的应用策略——期中模拟

用像素风游戏复习《生成式 AI 的应用策略》期中范围（第 1、2、4 章）的
**50 题模拟考**，可直接在浏览器中运行。

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> （部署后请将上方链接替换为实际地址）

![标题画面](screenshot.png)

## 语言

本系列可以阅读韩语原版以及 6 种外语版本。

- 选择方法：可在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持语言，将自动切换到该语言版本。若通过译文版地址进入，则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特色

- **4种模式** — 全部50题（按章节比例组合：选择题24 · 简答题16 · 判断题10）+ 每章25题 × 3
- **题型** — 选择题 · 判断题 · 简答题（查看示例答案后自行评分）
- ⏱ **计时器** — 选择题30秒 · 判断题20秒 · 简答题45秒，最后5秒滴答提示，超时自动判为错误（可用开关关闭）
- 🔊 **8位风格音效** — 正确·错误·3连击·时间到·结果旋律（Web Audio API合成，无外部音频文件）
- 😍 **按分数切换的角色表情6阶段** — 90↑ 欢呼 / 80↑ 得意 / 70↑ 坚定 / 60↑ 惊愕 / 40↑ 困倦 / 以下 哭泣
- 每次运行都会**重新随机组卷并打乱选项**，每题附**解析 + 复习PDF位置标注**
- 结果页面提供**各章正确率柱状图 + 错题复习模式**，支持键盘操作（1~4、O/X、Enter）

## 🗂 仓库结构

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages 部署方法

### 方法A — 网页点击即可完成（推荐）

1. 登录 GitHub → 右上角 **+** → **New repository**
2. 输入仓库名（例如 `midterm-sim`）→ 选择 **Public** → **Create repository**
3. 点击仓库页面中的 **"uploading an existing file"** 链接
4. 将本文件夹中的 `index.html`、`README.md`、`.nojekyll`、整个 `pdfs/` 文件夹、`screenshot.png` **全部拖入** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 方法B — git 命令行

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 模拟试卷PDF（题目 → 答案 → 解析 + 复习PDF位置标注）

| 章节 | 题目构成 | 文件 |
|---|---|---|
| 第 1 章 生成式 AI 的概念与运作原理 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第 2 章 提示工程的理解与概念 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第 4 章 面向大学生的提示应用 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技术说明

- 纯 HTML/CSS/JS **单文件** — 无需构建或安装，可在任何静态托管环境中运行
- 像素字体：[Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN） / 角色·背景图片：内嵌 base64
- 音效：Web Audio API 振荡器合成 — 原创生成音，无版权顾虑
- 题目来源：基于课程「期中复习」摘要PDF（第1·2·4章）自制题目

---

<a id="ja"></a>

# 🎮 生成AIの活用戦略 — 中間試験シミュレーション

「生成AIの活用戦略」の中間試験範囲（第1・2・4章）をドット絵のゲームで復習する
**50問の模試シミュレーション**です。ブラウザですぐに実行できます。

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> （デプロイ後、上のリンクを実際のアドレスに置き換えてください）

![タイトル画面](screenshot.png)

## 言語

このシリーズは、韓国語の原本と6つの外国語版で見ることができます。

- 選び方: 画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版に移動します。翻訳版のアドレスから入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐに開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特徴

- **4つのモード** — 全体50問（章ごとの配分：択一式24・記述式16・○×10）＋ 章ごと25問 × 3
- **問題形式** — 択一式・○×・記述式（模範解答を確認して自己採点）
- ⏱ **タイマー** — 択一式30秒・○×20秒・記述式45秒、残り5秒でティック音、時間切れは自動で不正解（トグルでOFF可能）
- 🔊 **チップチューン効果音** — 正解・不正解・3連続ストリーク・タイムアップ・結果のメロディ（Web Audio API合成、外部音源ファイルなし）
- 😍 **スコア別キャラクター表情6段階** — 90↑ 歓喜 / 80↑ 得意げ / 70↑ 決意 / 60↑ 驚愕 / 40↑ 眠気 / それ未満は号泣
- 実行のたびに**新しいランダム構成＋選択肢シャッフル**、問題ごとに**解説＋レビューPDFの位置表示**
- 結果画面に**章別正答率バー＋不正解問題のレビューモード**、キーボード操作対応（1〜4、O/X、Enter）

## 🗂 リポジトリ構成

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pagesへのデプロイ方法

### 方法A — Webでクリックだけ（おすすめ）

1. GitHubにログイン → 右上の **+** → **New repository**
2. リポジトリ名を入力（例: `midterm-sim`）→ **Public** を選択 → **Create repository**
3. リポジトリ画面の **"uploading an existing file"** リンクをクリック
4. このフォルダの `index.html`、`README.md`、`.nojekyll`、`pdfs/`（フォルダごと）、`screenshot.png` を**すべてドラッグ** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 方法B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 模擬試験PDF（問題 → 正解 → 解説＋レビューPDFの位置表示）

| 章 | 問題構成 | ファイル |
|---|---|---|
| 第1章 生成AIの概念と作動原理 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第2章 プロンプトエンジニアリングの理解と概念 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第4章 大学生のためのプロンプト活用 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技術ノート

- 純粋なHTML/CSS/JSの**単一ファイル** — ビルドやインストール不要、どの静的ホスティングでも動作
- ピクセルフォント: [Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN）／キャラクター・背景画像: base64埋め込み
- 効果音: Web Audio APIのオシレーター合成 — 著作権の心配がない自作音
- 問題の出典: 講義「中間試験レビュー」の要約PDF（1・2・4章）に基づく自作問題

---

<a id="uz"></a>

# 🎮 Generativ AI dan foydalanish strategiyasi — oraliq imtihon simulyatsiyasi

«Generativ AI dan foydalanish strategiyasi» oraliq imtihon materiali (1, 2 va 4-boblar) ni piksel-art oʻyin shaklida takrorlash
**50 savollik sinov simulyatsiyasi**. Brauzerda bevosita ishlaydi.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (Joylashtirgandan keyin yuqoridagi havolani haqiqiy manzil bilan almashtiring)

![Sarlavha ekrani](screenshot.png)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrilishi mumkin.

- Tanlash usuli: sahifa yuqorisidagi 🌐 til tanlash ro'yxati yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys tilidagi sahifaga birinchi kirganingizda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tildagi variantga o'tadi. Tarjima manzili orqali kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shilsa, o'sha tilda to'g'ridan-to'g'ri ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Xususiyatlar

- **4 xil rejim** — jami 50 ta savol (bob nisbati bo'yicha aralash: test 24 · qisqa javob 16 · to'g'ri/noto'g'ri 10) + har bob bo'yicha 25 ta savol × 3
- **Savol turlari** — test · to'g'ri/noto'g'ri · qisqa javob (namunaviy javobni ko'rib, o'zingiz baholaysiz)
- ⏱ **Taymer** — test 30 soniya · to'g'ri/noto'g'ri 20 soniya · qisqa javob 45 soniya; oxirgi 5 soniyada tik ovozi, vaqt tugasa avtomatik noto'g'ri deb hisoblanadi (almashtirgich bilan o'chirish mumkin)
- 🔊 **Chiptyun effektlari** — to'g'ri/noto'g'ri javob, 3 ketma-ket to'g'ri, vaqt tugashi va natija kuylari (Web Audio API bilan sintez, tashqi audio fayl yo'q)
- 😍 **Ballga qarab qahramon ifodasi, 6 bosqich** — 90+ quvonch / 80+ g'alaba / 70+ qat'iyat / 60+ hayrat / 40+ uyquchanlik / undan past: yig'lash
- Har bir ishga tushirishda **yangi tasodifiy tuzilma + variantlar aralashtiriladi**, har bir savolda **izoh + sharh PDF joylashuvi** ko'rsatiladi
- Natija ekranida **bob bo'yicha to'g'ri javoblar foizi grafigi + noto'g'ri savollarni qayta ko'rish rejimi**, klaviatura bilan boshqarish (1~4, O/X, Enter)

## 🗂 Omborning tuzilishi

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages'ga joylash usuli

### A usul — faqat veb orqali, bosish bilan (tavsiya etiladi)

1. GitHub'ga kiring → o'ng yuqori burchakdagi **+** → **New repository**
2. Ombor nomini kiriting (masalan: `midterm-sim`) → **Public** ni tanlang → **Create repository**
3. Ombor sahifasida **"uploading an existing file"** havolasini bosing
4. Bu papkadagi `index.html`, `README.md`, `.nojekyll`, `pdfs/` (butunlay), `screenshot.png` fayllarini **hammasini sudrab olib keling** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### B usul — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 Sinov PDF (savol → javob → izoh + sharh PDF joylashuvi)

| Bob | Savollar tarkibi | Fayllar |
|---|---|---|
| 1-bob. Generativ AI tushunchasi va ishlash prinsipi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 2-bob. Prompt muhandisligini tushunish va tushunchasi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 4-bob. Talabalar uchun prompt'dan foydalanish | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Texnik eslatmalar

- Sof HTML/CSS/JS **bitta fayl** — qurish yoki o'rnatish talab qilinmaydi, statik hosting'ning istalgan joyida ishlaydi
- Piksel shrift: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / qahramon va fon rasmlari: base64 ichiga joylangan
- Ovozli effektlar: Web Audio API oscillator sintezi — mualliflik huquqi muammosiz, o'zimiz yaratgan ovozlar
- Savollar manbasi: dars «O'rta muddatli nazorat sharhi» xulosa PDF (1, 2, 4-boblar) asosida o'zimiz tuzilgan savollar

---

<a id="ru"></a>

# 🎮 Стратегия использования генеративного ИИ — симуляция промежуточного экзамена

Пиксельная игра для повторения главы 1–2 и 4 «Стратегии использования генеративного ИИ».
**Симуляция пробного экзамена на 50 вопросов**. Запускается прямо в браузере.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (После публикации замените ссылку выше на реальный адрес.)

![Титульный экран](screenshot.png)

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоперевод: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы уже открыли переводную версию по ссылке, она открывается без изменений.
- Добавьте в конец адреса `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Особенности

- **4 режима** — полный тест из 50 вопросов (смешанный по главам: 24 с выбором · 16 короткого ответа · 10 верно/неверно) + по 25 вопросов на каждую главу × 3
- **Типы вопросов** — с выбором · верно/неверно · короткий ответ (сверка с примерным ответом, самопроверка)
- ⏱ **Таймер** — выбор 30 с · верно/неверно 20 с · короткий ответ 45 с, тиканье за последние 5 с, автоматический неверный ответ по истечении времени (можно выключить переключателем)
- 🔊 **Чиптюн-звуки** — мелодии для верного и неверного ответа, серии из 3 верных, окончания времени и результата (синтез Web Audio API, без внешних аудиофайлов)
- 😍 **6 выражений персонажа по баллам** — 90+ восторг / 80+ торжество / 70+ решимость / 60+ изумление / 40+ сонливость / ниже — слёзы
- При каждом запуске **новый случайный состав и перемешанные варианты**, у каждого вопроса **пояснение + указание места в PDF с обзором**
- На экране результатов **полоса правильных ответов по главам и режим повтора неверных вопросов**, поддержка клавиатуры (1–4, O/X, Enter)

## 🗂 Состав репозитория

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Как развернуть на GitHub Pages

### Способ A — полностью в браузере, кликами (рекомендуется)

1. Войдите в GitHub → в правом верхнем углу нажмите **+** → **New repository**
2. Введите имя репозитория (например, `midterm-sim`) → выберите **Public** → **Create repository**
3. На странице репозитория нажмите ссылку **"uploading an existing file"**
4. **Перетащите все** из этой папки: `index.html`, `README.md`, `.nojekyll`, папку `pdfs/` (целиком) и `screenshot.png` → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### Способ B — через git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 PDF пробного экзамена (вопросы → ответы → пояснения + указание места в PDF с обзором)

| Глава | Состав вопросов | Файлы |
|---|---|---|
| Глава 1. Понятие и принципы работы генеративного ИИ | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Глава 2. Понимание и концепции промпт-инжиниринга | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Глава 4. Использование промптов для студентов | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Технические заметки

- **Один файл** на чистом HTML/CSS/JS — без сборки и установки, работает на любом статическом хостинге
- Пиксельный шрифт: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / изображения персонажей и фон: встроены в base64
- Звуки: синтез осцилляторами Web Audio API — собственные звуки без проблем с авторскими правами
- Источник вопросов: собственные вопросы на основе сводного PDF лекции «Обзор к промежуточному экзамену» (главы 1, 2, 4)

---

<a id="vi"></a>

# 🎮 Chiến lược ứng dụng AI tạo sinh — Mô phỏng ôn thi giữa kỳ

Trò chơi pixel art ôn tập phạm vi thi giữa kỳ của giáo trình 「Chiến lược ứng dụng AI tạo sinh」 (chương 1, 2, 4).
**Mô phỏng đề thi thử 50 câu**. Chạy trực tiếp trên trình duyệt.

> ▶ **Chơi ngay**: `https://<사용자명>.github.io/<저장소명>/`
> (Sau khi triển khai, hãy thay đường dẫn trên bằng địa chỉ thực tế.)

![Màn hình tiêu đề](screenshot.png)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở trực tiếp bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Đặc điểm

- **4 chế độ** — Toàn bộ 50 câu (phối tỉ lệ theo chương: trắc nghiệm 24 · điền đáp án ngắn 16 · Đúng/Sai 10) + 25 câu theo từng chương × 3
- **Loại câu hỏi** — Trắc nghiệm · Đúng/Sai · Điền đáp án ngắn (tự chấm sau khi xem đáp án mẫu)
- ⏱ **Bộ hẹn giờ** — Trắc nghiệm 30 giây · Đúng/Sai 20 giây · Điền đáp án ngắn 45 giây, tiếng tích 5 giây cuối, quá giờ tự động tính là sai (có thể tắt bằng công tắc)
- 🔊 **Hiệu ứng âm chiptune** — Giai điệu đúng · sai · chuỗi 3 câu liên tiếp · hết giờ · kết quả (tổng hợp bằng Web Audio API, không có tệp nhạc bên ngoài)
- 😍 **Biểu cảm nhân vật theo điểm, 6 cấp** — 90↑ Vui sướng / 80↑ Đắc ý / 70↑ Quyết tâm / 60↑ Kinh ngạc / 40↑ Buồn ngủ / Dưới đó là Khóc nức nở
- Mỗi lần chạy **bộ câu hỏi ngẫu nhiên mới + xáo trộn lựa chọn**, mỗi câu có **giải thích + chỉ dẫn vị trí trong PDF ôn tập**
- Màn hình kết quả có **biểu đồ cột tỉ lệ đúng theo chương + chế độ xem lại các câu sai**, hỗ trợ thao tác bàn phím (1~4, O/X, Enter)

## 🗂 Cấu trúc kho lưu trữ

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Cách triển khai trên GitHub Pages

### Cách A — Chỉ nhấp chuột trên web (khuyến nghị)

1. Đăng nhập GitHub → nhấn **+** ở góc trên bên phải → **New repository**
2. Nhập tên kho (ví dụ: `midterm-sim`) → chọn **Public** → **Create repository**
3. Nhấn vào liên kết **"uploading an existing file"** trên trang kho
4. **Kéo thả tất cả** `index.html`, `README.md`, `.nojekyll`, thư mục `pdfs/` (cả thư mục), `screenshot.png` trong thư mục này → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. Sau 1~2 phút, khi `https://<사용자명>.github.io/<저장소명>/` mở được là hoàn tất 🎉

### Cách B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 Nếu đặt tên repository là `<사용자명>.github.io`, trang sẽ chạy ngay ở thư mục gốc (`/`) của địa chỉ.

## 📄 PDF đề thi thử (câu hỏi → đáp án → giải thích + chỉ dẫn vị trí trong PDF ôn tập)

| Chương | Cấu trúc câu hỏi | Tệp |
|---|---|---|
| Chương 1. Khái niệm và nguyên lý hoạt động của AI tạo sinh | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chương 2. Hiểu biết và khái niệm về kỹ thuật prompt | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chương 4. Ứng dụng prompt dành cho sinh viên đại học | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Ghi chú kỹ thuật

- **Một tệp duy nhất** viết bằng HTML/CSS/JS thuần — không cần build hay cài đặt, chạy trên mọi dịch vụ lưu trữ tĩnh
- Phông chữ pixel: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / Ảnh nhân vật·nền: nhúng base64
- Âm thanh: tổng hợp dao động bằng Web Audio API — âm thanh tự tạo, không lo bản quyền
- Nguồn câu hỏi: câu hỏi tự soạn dựa trên PDF tóm tắt bài giảng 「Ôn tập giữa kỳ」 (Chương 1·2·4)

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 🎮 生成式 AI 的应用策略——期中模拟

用像素风游戏复习《生成式 AI 的应用策略》期中范围（第 1、2、4 章）的
**50 题模拟考**，可直接在浏览器中运行。

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> （部署后请将上方链接替换为实际地址）

![标题画面](screenshot.png)

## 语言

本系列可以阅读韩语原版以及 6 种外语版本。

- 选择方法：可在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持语言，将自动切换到该语言版本。若通过译文版地址进入，则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特色

- **4种模式** — 全部50题（按章节比例组合：选择题24 · 简答题16 · 判断题10）+ 每章25题 × 3
- **题型** — 选择题 · 判断题 · 简答题（查看示例答案后自行评分）
- ⏱ **计时器** — 选择题30秒 · 判断题20秒 · 简答题45秒，最后5秒滴答提示，超时自动判为错误（可用开关关闭）
- 🔊 **8位风格音效** — 正确·错误·3连击·时间到·结果旋律（Web Audio API合成，无外部音频文件）
- 😍 **按分数切换的角色表情6阶段** — 90↑ 欢呼 / 80↑ 得意 / 70↑ 坚定 / 60↑ 惊愕 / 40↑ 困倦 / 以下 哭泣
- 每次运行都会**重新随机组卷并打乱选项**，每题附**解析 + 复习PDF位置标注**
- 结果页面提供**各章正确率柱状图 + 错题复习模式**，支持键盘操作（1~4、O/X、Enter）

## 🗂 仓库结构

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages 部署方法

### 方法A — 网页点击即可完成（推荐）

1. 登录 GitHub → 右上角 **+** → **New repository**
2. 输入仓库名（例如 `midterm-sim`）→ 选择 **Public** → **Create repository**
3. 点击仓库页面中的 **"uploading an existing file"** 链接
4. 将本文件夹中的 `index.html`、`README.md`、`.nojekyll`、整个 `pdfs/` 文件夹、`screenshot.png` **全部拖入** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 方法B — git 命令行

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 模拟试卷PDF（题目 → 答案 → 解析 + 复习PDF位置标注）

| 章节 | 题目构成 | 文件 |
|---|---|---|
| 第 1 章 生成式 AI 的概念与运作原理 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第 2 章 提示工程的理解与概念 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第 4 章 面向大学生的提示应用 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技术说明

- 纯 HTML/CSS/JS **单文件** — 无需构建或安装，可在任何静态托管环境中运行
- 像素字体：[Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN） / 角色·背景图片：内嵌 base64
- 音效：Web Audio API 振荡器合成 — 原创生成音，无版权顾虑
- 题目来源：基于课程「期中复习」摘要PDF（第1·2·4章）自制题目

---

<a id="en"></a>

# 🎮 Strategies for Using Generative AI — Midterm Simulation

A pixel-art game for reviewing the midterm scope (Chapters 1, 2, and 4) of "Strategies for Using Generative AI"
It is a **50-question mock exam simulation**. It runs directly in the browser.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (After deployment, replace the link above with the actual address.)

![Title screen](screenshot.png)

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. The chosen language is remembered in the browser.
- Auto switch: when first visiting the Korean page, if the browser language is a supported one, it switches to that language edition. If you enter through a translated address, it opens as is.
- Append `?lang=en` style to the address to open directly in that language.
- Language edition files are of the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View directly |
|---|---|---|
| 한국어 | `index.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Features

- **4 modes** — Full 50 questions (chapter-ratio mix: 24 multiple choice · 16 short answer · 10 true/false) + 25 questions × 3 per chapter
- **Question types** — Multiple choice · True/False · Short answer (self-grade against the sample answer)
- ⏱ **Timer** — Multiple choice 30s · True/False 20s · Short answer 45s, tick sound in the last 5 seconds, auto-marked wrong on timeout (can be turned off)
- 🔊 **Chiptune sound effects** — Melodies for correct, wrong, 3-in-a-row streak, time up, and results (synthesized with the Web Audio API, no external audio files)
- 😍 **Character expressions by score, 6 tiers** — 90+ ecstatic / 80+ smug / 70+ determined / 60+ shocked / 40+ sleepy / below that, in tears
- Every run gets a **new random set and shuffled choices**, with an **explanation and review PDF location** for each question
- Results screen shows **per-chapter accuracy bars and a wrong-answer review mode**, with keyboard controls (1–4, O/X, Enter)

## 🗂 Repository structure

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 How to deploy on GitHub Pages

### Method A — Click-only on the web (recommended)

1. Log in to GitHub → top right **+** → **New repository**
2. Enter a repository name (e.g. `midterm-sim`) → select **Public** → **Create repository**
3. Click the **"uploading an existing file"** link on the repository page
4. **Drag all of** `index.html`, `README.md`, `.nojekyll`, `pdfs/` (whole folder), and `screenshot.png` from this folder → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### Method B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 Mock exam PDF (questions → answers → explanations + review PDF locations)

| Chapter | Question mix | Files |
|---|---|---|
| Chapter 1: Concepts and Operating Principles of Generative AI | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chapter 2: Understanding and Concepts of Prompt Engineering | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chapter 4: Prompt Use for University Students | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Technical notes

- A **single file** of plain HTML/CSS/JS — no build or install, runs on any static host
- Pixel font: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / Character and background images: embedded as base64
- Sound effects: Web Audio API oscillator synthesis — self-generated sounds with no copyright concerns
- Question source: Original questions based on the summary PDF of the lecture "Midterm Review" (Chapters 1, 2, and 4)

---

<a id="zh"></a>

# 🎮 生成式 AI 的应用策略——期中模拟

用像素风游戏复习《生成式 AI 的应用策略》期中范围（第 1、2、4 章）的
**50 题模拟考**，可直接在浏览器中运行。

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> （部署后请将上方链接替换为实际地址）

![标题画面](screenshot.png)

## 语言

本系列可以阅读韩语原版以及 6 种外语版本。

- 选择方法：可在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持语言，将自动切换到该语言版本。若通过译文版地址进入，则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特色

- **4种模式** — 全部50题（按章节比例组合：选择题24 · 简答题16 · 判断题10）+ 每章25题 × 3
- **题型** — 选择题 · 判断题 · 简答题（查看示例答案后自行评分）
- ⏱ **计时器** — 选择题30秒 · 判断题20秒 · 简答题45秒，最后5秒滴答提示，超时自动判为错误（可用开关关闭）
- 🔊 **8位风格音效** — 正确·错误·3连击·时间到·结果旋律（Web Audio API合成，无外部音频文件）
- 😍 **按分数切换的角色表情6阶段** — 90↑ 欢呼 / 80↑ 得意 / 70↑ 坚定 / 60↑ 惊愕 / 40↑ 困倦 / 以下 哭泣
- 每次运行都会**重新随机组卷并打乱选项**，每题附**解析 + 复习PDF位置标注**
- 结果页面提供**各章正确率柱状图 + 错题复习模式**，支持键盘操作（1~4、O/X、Enter）

## 🗂 仓库结构

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages 部署方法

### 方法A — 网页点击即可完成（推荐）

1. 登录 GitHub → 右上角 **+** → **New repository**
2. 输入仓库名（例如 `midterm-sim`）→ 选择 **Public** → **Create repository**
3. 点击仓库页面中的 **"uploading an existing file"** 链接
4. 将本文件夹中的 `index.html`、`README.md`、`.nojekyll`、整个 `pdfs/` 文件夹、`screenshot.png` **全部拖入** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 方法B — git 命令行

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 模拟试卷PDF（题目 → 答案 → 解析 + 复习PDF位置标注）

| 章节 | 题目构成 | 文件 |
|---|---|---|
| 第 1 章 生成式 AI 的概念与运作原理 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第 2 章 提示工程的理解与概念 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第 4 章 面向大学生的提示应用 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技术说明

- 纯 HTML/CSS/JS **单文件** — 无需构建或安装，可在任何静态托管环境中运行
- 像素字体：[Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN） / 角色·背景图片：内嵌 base64
- 音效：Web Audio API 振荡器合成 — 原创生成音，无版权顾虑
- 题目来源：基于课程「期中复习」摘要PDF（第1·2·4章）自制题目

---

<a id="ja"></a>

# 🎮 生成AIの活用戦略 — 中間試験シミュレーション

「生成AIの活用戦略」の中間試験範囲（第1・2・4章）をドット絵のゲームで復習する
**50問の模試シミュレーション**です。ブラウザですぐに実行できます。

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> （デプロイ後、上のリンクを実際のアドレスに置き換えてください）

![タイトル画面](screenshot.png)

## 言語

このシリーズは、韓国語の原本と6つの外国語版で見ることができます。

- 選び方: 画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版に移動します。翻訳版のアドレスから入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐに開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特徴

- **4つのモード** — 全体50問（章ごとの配分：択一式24・記述式16・○×10）＋ 章ごと25問 × 3
- **問題形式** — 択一式・○×・記述式（模範解答を確認して自己採点）
- ⏱ **タイマー** — 択一式30秒・○×20秒・記述式45秒、残り5秒でティック音、時間切れは自動で不正解（トグルでOFF可能）
- 🔊 **チップチューン効果音** — 正解・不正解・3連続ストリーク・タイムアップ・結果のメロディ（Web Audio API合成、外部音源ファイルなし）
- 😍 **スコア別キャラクター表情6段階** — 90↑ 歓喜 / 80↑ 得意げ / 70↑ 決意 / 60↑ 驚愕 / 40↑ 眠気 / それ未満は号泣
- 実行のたびに**新しいランダム構成＋選択肢シャッフル**、問題ごとに**解説＋レビューPDFの位置表示**
- 結果画面に**章別正答率バー＋不正解問題のレビューモード**、キーボード操作対応（1〜4、O/X、Enter）

## 🗂 リポジトリ構成

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pagesへのデプロイ方法

### 方法A — Webでクリックだけ（おすすめ）

1. GitHubにログイン → 右上の **+** → **New repository**
2. リポジトリ名を入力（例: `midterm-sim`）→ **Public** を選択 → **Create repository**
3. リポジトリ画面の **"uploading an existing file"** リンクをクリック
4. このフォルダの `index.html`、`README.md`、`.nojekyll`、`pdfs/`（フォルダごと）、`screenshot.png` を**すべてドラッグ** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 方法B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 模擬試験PDF（問題 → 正解 → 解説＋レビューPDFの位置表示）

| 章 | 問題構成 | ファイル |
|---|---|---|
| 第1章 生成AIの概念と作動原理 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第2章 プロンプトエンジニアリングの理解と概念 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第4章 大学生のためのプロンプト活用 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技術ノート

- 純粋なHTML/CSS/JSの**単一ファイル** — ビルドやインストール不要、どの静的ホスティングでも動作
- ピクセルフォント: [Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN）／キャラクター・背景画像: base64埋め込み
- 効果音: Web Audio APIのオシレーター合成 — 著作権の心配がない自作音
- 問題の出典: 講義「中間試験レビュー」の要約PDF（1・2・4章）に基づく自作問題

---

<a id="uz"></a>

# 🎮 Generativ AI dan foydalanish strategiyasi — oraliq imtihon simulyatsiyasi

«Generativ AI dan foydalanish strategiyasi» oraliq imtihon materiali (1, 2 va 4-boblar) ni piksel-art oʻyin shaklida takrorlash
**50 savollik sinov simulyatsiyasi**. Brauzerda bevosita ishlaydi.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (Joylashtirgandan keyin yuqoridagi havolani haqiqiy manzil bilan almashtiring)

![Sarlavha ekrani](screenshot.png)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrilishi mumkin.

- Tanlash usuli: sahifa yuqorisidagi 🌐 til tanlash ro'yxati yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys tilidagi sahifaga birinchi kirganingizda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tildagi variantga o'tadi. Tarjima manzili orqali kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shilsa, o'sha tilda to'g'ridan-to'g'ri ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Xususiyatlar

- **4 xil rejim** — jami 50 ta savol (bob nisbati bo'yicha aralash: test 24 · qisqa javob 16 · to'g'ri/noto'g'ri 10) + har bob bo'yicha 25 ta savol × 3
- **Savol turlari** — test · to'g'ri/noto'g'ri · qisqa javob (namunaviy javobni ko'rib, o'zingiz baholaysiz)
- ⏱ **Taymer** — test 30 soniya · to'g'ri/noto'g'ri 20 soniya · qisqa javob 45 soniya; oxirgi 5 soniyada tik ovozi, vaqt tugasa avtomatik noto'g'ri deb hisoblanadi (almashtirgich bilan o'chirish mumkin)
- 🔊 **Chiptyun effektlari** — to'g'ri/noto'g'ri javob, 3 ketma-ket to'g'ri, vaqt tugashi va natija kuylari (Web Audio API bilan sintez, tashqi audio fayl yo'q)
- 😍 **Ballga qarab qahramon ifodasi, 6 bosqich** — 90+ quvonch / 80+ g'alaba / 70+ qat'iyat / 60+ hayrat / 40+ uyquchanlik / undan past: yig'lash
- Har bir ishga tushirishda **yangi tasodifiy tuzilma + variantlar aralashtiriladi**, har bir savolda **izoh + sharh PDF joylashuvi** ko'rsatiladi
- Natija ekranida **bob bo'yicha to'g'ri javoblar foizi grafigi + noto'g'ri savollarni qayta ko'rish rejimi**, klaviatura bilan boshqarish (1~4, O/X, Enter)

## 🗂 Omborning tuzilishi

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages'ga joylash usuli

### A usul — faqat veb orqali, bosish bilan (tavsiya etiladi)

1. GitHub'ga kiring → o'ng yuqori burchakdagi **+** → **New repository**
2. Ombor nomini kiriting (masalan: `midterm-sim`) → **Public** ni tanlang → **Create repository**
3. Ombor sahifasida **"uploading an existing file"** havolasini bosing
4. Bu papkadagi `index.html`, `README.md`, `.nojekyll`, `pdfs/` (butunlay), `screenshot.png` fayllarini **hammasini sudrab olib keling** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### B usul — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 Sinov PDF (savol → javob → izoh + sharh PDF joylashuvi)

| Bob | Savollar tarkibi | Fayllar |
|---|---|---|
| 1-bob. Generativ AI tushunchasi va ishlash prinsipi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 2-bob. Prompt muhandisligini tushunish va tushunchasi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 4-bob. Talabalar uchun prompt'dan foydalanish | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Texnik eslatmalar

- Sof HTML/CSS/JS **bitta fayl** — qurish yoki o'rnatish talab qilinmaydi, statik hosting'ning istalgan joyida ishlaydi
- Piksel shrift: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / qahramon va fon rasmlari: base64 ichiga joylangan
- Ovozli effektlar: Web Audio API oscillator sintezi — mualliflik huquqi muammosiz, o'zimiz yaratgan ovozlar
- Savollar manbasi: dars «O'rta muddatli nazorat sharhi» xulosa PDF (1, 2, 4-boblar) asosida o'zimiz tuzilgan savollar

---

<a id="ru"></a>

# 🎮 Стратегия использования генеративного ИИ — симуляция промежуточного экзамена

Пиксельная игра для повторения главы 1–2 и 4 «Стратегии использования генеративного ИИ».
**Симуляция пробного экзамена на 50 вопросов**. Запускается прямо в браузере.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (После публикации замените ссылку выше на реальный адрес.)

![Титульный экран](screenshot.png)

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоперевод: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы уже открыли переводную версию по ссылке, она открывается без изменений.
- Добавьте в конец адреса `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Особенности

- **4 режима** — полный тест из 50 вопросов (смешанный по главам: 24 с выбором · 16 короткого ответа · 10 верно/неверно) + по 25 вопросов на каждую главу × 3
- **Типы вопросов** — с выбором · верно/неверно · короткий ответ (сверка с примерным ответом, самопроверка)
- ⏱ **Таймер** — выбор 30 с · верно/неверно 20 с · короткий ответ 45 с, тиканье за последние 5 с, автоматический неверный ответ по истечении времени (можно выключить переключателем)
- 🔊 **Чиптюн-звуки** — мелодии для верного и неверного ответа, серии из 3 верных, окончания времени и результата (синтез Web Audio API, без внешних аудиофайлов)
- 😍 **6 выражений персонажа по баллам** — 90+ восторг / 80+ торжество / 70+ решимость / 60+ изумление / 40+ сонливость / ниже — слёзы
- При каждом запуске **новый случайный состав и перемешанные варианты**, у каждого вопроса **пояснение + указание места в PDF с обзором**
- На экране результатов **полоса правильных ответов по главам и режим повтора неверных вопросов**, поддержка клавиатуры (1–4, O/X, Enter)

## 🗂 Состав репозитория

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Как развернуть на GitHub Pages

### Способ A — полностью в браузере, кликами (рекомендуется)

1. Войдите в GitHub → в правом верхнем углу нажмите **+** → **New repository**
2. Введите имя репозитория (например, `midterm-sim`) → выберите **Public** → **Create repository**
3. На странице репозитория нажмите ссылку **"uploading an existing file"**
4. **Перетащите все** из этой папки: `index.html`, `README.md`, `.nojekyll`, папку `pdfs/` (целиком) и `screenshot.png` → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### Способ B — через git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 PDF пробного экзамена (вопросы → ответы → пояснения + указание места в PDF с обзором)

| Глава | Состав вопросов | Файлы |
|---|---|---|
| Глава 1. Понятие и принципы работы генеративного ИИ | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Глава 2. Понимание и концепции промпт-инжиниринга | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Глава 4. Использование промптов для студентов | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Технические заметки

- **Один файл** на чистом HTML/CSS/JS — без сборки и установки, работает на любом статическом хостинге
- Пиксельный шрифт: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / изображения персонажей и фон: встроены в base64
- Звуки: синтез осцилляторами Web Audio API — собственные звуки без проблем с авторскими правами
- Источник вопросов: собственные вопросы на основе сводного PDF лекции «Обзор к промежуточному экзамену» (главы 1, 2, 4)

---

<a id="vi"></a>

# 🎮 Chiến lược ứng dụng AI tạo sinh — Mô phỏng ôn thi giữa kỳ

Trò chơi pixel art ôn tập phạm vi thi giữa kỳ của giáo trình 「Chiến lược ứng dụng AI tạo sinh」 (chương 1, 2, 4).
**Mô phỏng đề thi thử 50 câu**. Chạy trực tiếp trên trình duyệt.

> ▶ **Chơi ngay**: `https://<사용자명>.github.io/<저장소명>/`
> (Sau khi triển khai, hãy thay đường dẫn trên bằng địa chỉ thực tế.)

![Màn hình tiêu đề](screenshot.png)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở trực tiếp bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Đặc điểm

- **4 chế độ** — Toàn bộ 50 câu (phối tỉ lệ theo chương: trắc nghiệm 24 · điền đáp án ngắn 16 · Đúng/Sai 10) + 25 câu theo từng chương × 3
- **Loại câu hỏi** — Trắc nghiệm · Đúng/Sai · Điền đáp án ngắn (tự chấm sau khi xem đáp án mẫu)
- ⏱ **Bộ hẹn giờ** — Trắc nghiệm 30 giây · Đúng/Sai 20 giây · Điền đáp án ngắn 45 giây, tiếng tích 5 giây cuối, quá giờ tự động tính là sai (có thể tắt bằng công tắc)
- 🔊 **Hiệu ứng âm chiptune** — Giai điệu đúng · sai · chuỗi 3 câu liên tiếp · hết giờ · kết quả (tổng hợp bằng Web Audio API, không có tệp nhạc bên ngoài)
- 😍 **Biểu cảm nhân vật theo điểm, 6 cấp** — 90↑ Vui sướng / 80↑ Đắc ý / 70↑ Quyết tâm / 60↑ Kinh ngạc / 40↑ Buồn ngủ / Dưới đó là Khóc nức nở
- Mỗi lần chạy **bộ câu hỏi ngẫu nhiên mới + xáo trộn lựa chọn**, mỗi câu có **giải thích + chỉ dẫn vị trí trong PDF ôn tập**
- Màn hình kết quả có **biểu đồ cột tỉ lệ đúng theo chương + chế độ xem lại các câu sai**, hỗ trợ thao tác bàn phím (1~4, O/X, Enter)

## 🗂 Cấu trúc kho lưu trữ

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Cách triển khai trên GitHub Pages

### Cách A — Chỉ nhấp chuột trên web (khuyến nghị)

1. Đăng nhập GitHub → nhấn **+** ở góc trên bên phải → **New repository**
2. Nhập tên kho (ví dụ: `midterm-sim`) → chọn **Public** → **Create repository**
3. Nhấn vào liên kết **"uploading an existing file"** trên trang kho
4. **Kéo thả tất cả** `index.html`, `README.md`, `.nojekyll`, thư mục `pdfs/` (cả thư mục), `screenshot.png` trong thư mục này → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. Sau 1~2 phút, khi `https://<사용자명>.github.io/<저장소명>/` mở được là hoàn tất 🎉

### Cách B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 Nếu đặt tên repository là `<사용자명>.github.io`, trang sẽ chạy ngay ở thư mục gốc (`/`) của địa chỉ.

## 📄 PDF đề thi thử (câu hỏi → đáp án → giải thích + chỉ dẫn vị trí trong PDF ôn tập)

| Chương | Cấu trúc câu hỏi | Tệp |
|---|---|---|
| Chương 1. Khái niệm và nguyên lý hoạt động của AI tạo sinh | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chương 2. Hiểu biết và khái niệm về kỹ thuật prompt | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chương 4. Ứng dụng prompt dành cho sinh viên đại học | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Ghi chú kỹ thuật

- **Một tệp duy nhất** viết bằng HTML/CSS/JS thuần — không cần build hay cài đặt, chạy trên mọi dịch vụ lưu trữ tĩnh
- Phông chữ pixel: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / Ảnh nhân vật·nền: nhúng base64
- Âm thanh: tổng hợp dao động bằng Web Audio API — âm thanh tự tạo, không lo bản quyền
- Nguồn câu hỏi: câu hỏi tự soạn dựa trên PDF tóm tắt bài giảng 「Ôn tập giữa kỳ」 (Chương 1·2·4)

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 🎮 生成AIの活用戦略 — 中間試験シミュレーション

「生成AIの活用戦略」の中間試験範囲（第1・2・4章）をドット絵のゲームで復習する
**50問の模試シミュレーション**です。ブラウザですぐに実行できます。

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> （デプロイ後、上のリンクを実際のアドレスに置き換えてください）

![タイトル画面](screenshot.png)

## 言語

このシリーズは、韓国語の原本と6つの外国語版で見ることができます。

- 選び方: 画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版に移動します。翻訳版のアドレスから入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐに開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特徴

- **4つのモード** — 全体50問（章ごとの配分：択一式24・記述式16・○×10）＋ 章ごと25問 × 3
- **問題形式** — 択一式・○×・記述式（模範解答を確認して自己採点）
- ⏱ **タイマー** — 択一式30秒・○×20秒・記述式45秒、残り5秒でティック音、時間切れは自動で不正解（トグルでOFF可能）
- 🔊 **チップチューン効果音** — 正解・不正解・3連続ストリーク・タイムアップ・結果のメロディ（Web Audio API合成、外部音源ファイルなし）
- 😍 **スコア別キャラクター表情6段階** — 90↑ 歓喜 / 80↑ 得意げ / 70↑ 決意 / 60↑ 驚愕 / 40↑ 眠気 / それ未満は号泣
- 実行のたびに**新しいランダム構成＋選択肢シャッフル**、問題ごとに**解説＋レビューPDFの位置表示**
- 結果画面に**章別正答率バー＋不正解問題のレビューモード**、キーボード操作対応（1〜4、O/X、Enter）

## 🗂 リポジトリ構成

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pagesへのデプロイ方法

### 方法A — Webでクリックだけ（おすすめ）

1. GitHubにログイン → 右上の **+** → **New repository**
2. リポジトリ名を入力（例: `midterm-sim`）→ **Public** を選択 → **Create repository**
3. リポジトリ画面の **"uploading an existing file"** リンクをクリック
4. このフォルダの `index.html`、`README.md`、`.nojekyll`、`pdfs/`（フォルダごと）、`screenshot.png` を**すべてドラッグ** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 方法B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 模擬試験PDF（問題 → 正解 → 解説＋レビューPDFの位置表示）

| 章 | 問題構成 | ファイル |
|---|---|---|
| 第1章 生成AIの概念と作動原理 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第2章 プロンプトエンジニアリングの理解と概念 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第4章 大学生のためのプロンプト活用 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技術ノート

- 純粋なHTML/CSS/JSの**単一ファイル** — ビルドやインストール不要、どの静的ホスティングでも動作
- ピクセルフォント: [Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN）／キャラクター・背景画像: base64埋め込み
- 効果音: Web Audio APIのオシレーター合成 — 著作権の心配がない自作音
- 問題の出典: 講義「中間試験レビュー」の要約PDF（1・2・4章）に基づく自作問題

---

<a id="en"></a>

# 🎮 Strategies for Using Generative AI — Midterm Simulation

A pixel-art game for reviewing the midterm scope (Chapters 1, 2, and 4) of "Strategies for Using Generative AI"
It is a **50-question mock exam simulation**. It runs directly in the browser.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (After deployment, replace the link above with the actual address.)

![Title screen](screenshot.png)

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. The chosen language is remembered in the browser.
- Auto switch: when first visiting the Korean page, if the browser language is a supported one, it switches to that language edition. If you enter through a translated address, it opens as is.
- Append `?lang=en` style to the address to open directly in that language.
- Language edition files are of the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View directly |
|---|---|---|
| 한국어 | `index.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Features

- **4 modes** — Full 50 questions (chapter-ratio mix: 24 multiple choice · 16 short answer · 10 true/false) + 25 questions × 3 per chapter
- **Question types** — Multiple choice · True/False · Short answer (self-grade against the sample answer)
- ⏱ **Timer** — Multiple choice 30s · True/False 20s · Short answer 45s, tick sound in the last 5 seconds, auto-marked wrong on timeout (can be turned off)
- 🔊 **Chiptune sound effects** — Melodies for correct, wrong, 3-in-a-row streak, time up, and results (synthesized with the Web Audio API, no external audio files)
- 😍 **Character expressions by score, 6 tiers** — 90+ ecstatic / 80+ smug / 70+ determined / 60+ shocked / 40+ sleepy / below that, in tears
- Every run gets a **new random set and shuffled choices**, with an **explanation and review PDF location** for each question
- Results screen shows **per-chapter accuracy bars and a wrong-answer review mode**, with keyboard controls (1–4, O/X, Enter)

## 🗂 Repository structure

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 How to deploy on GitHub Pages

### Method A — Click-only on the web (recommended)

1. Log in to GitHub → top right **+** → **New repository**
2. Enter a repository name (e.g. `midterm-sim`) → select **Public** → **Create repository**
3. Click the **"uploading an existing file"** link on the repository page
4. **Drag all of** `index.html`, `README.md`, `.nojekyll`, `pdfs/` (whole folder), and `screenshot.png` from this folder → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### Method B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 Mock exam PDF (questions → answers → explanations + review PDF locations)

| Chapter | Question mix | Files |
|---|---|---|
| Chapter 1: Concepts and Operating Principles of Generative AI | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chapter 2: Understanding and Concepts of Prompt Engineering | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chapter 4: Prompt Use for University Students | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Technical notes

- A **single file** of plain HTML/CSS/JS — no build or install, runs on any static host
- Pixel font: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / Character and background images: embedded as base64
- Sound effects: Web Audio API oscillator synthesis — self-generated sounds with no copyright concerns
- Question source: Original questions based on the summary PDF of the lecture "Midterm Review" (Chapters 1, 2, and 4)

---

<a id="zh"></a>

# 🎮 生成式 AI 的应用策略——期中模拟

用像素风游戏复习《生成式 AI 的应用策略》期中范围（第 1、2、4 章）的
**50 题模拟考**，可直接在浏览器中运行。

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> （部署后请将上方链接替换为实际地址）

![标题画面](screenshot.png)

## 语言

本系列可以阅读韩语原版以及 6 种外语版本。

- 选择方法：可在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持语言，将自动切换到该语言版本。若通过译文版地址进入，则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特色

- **4种模式** — 全部50题（按章节比例组合：选择题24 · 简答题16 · 判断题10）+ 每章25题 × 3
- **题型** — 选择题 · 判断题 · 简答题（查看示例答案后自行评分）
- ⏱ **计时器** — 选择题30秒 · 判断题20秒 · 简答题45秒，最后5秒滴答提示，超时自动判为错误（可用开关关闭）
- 🔊 **8位风格音效** — 正确·错误·3连击·时间到·结果旋律（Web Audio API合成，无外部音频文件）
- 😍 **按分数切换的角色表情6阶段** — 90↑ 欢呼 / 80↑ 得意 / 70↑ 坚定 / 60↑ 惊愕 / 40↑ 困倦 / 以下 哭泣
- 每次运行都会**重新随机组卷并打乱选项**，每题附**解析 + 复习PDF位置标注**
- 结果页面提供**各章正确率柱状图 + 错题复习模式**，支持键盘操作（1~4、O/X、Enter）

## 🗂 仓库结构

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages 部署方法

### 方法A — 网页点击即可完成（推荐）

1. 登录 GitHub → 右上角 **+** → **New repository**
2. 输入仓库名（例如 `midterm-sim`）→ 选择 **Public** → **Create repository**
3. 点击仓库页面中的 **"uploading an existing file"** 链接
4. 将本文件夹中的 `index.html`、`README.md`、`.nojekyll`、整个 `pdfs/` 文件夹、`screenshot.png` **全部拖入** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 方法B — git 命令行

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 模拟试卷PDF（题目 → 答案 → 解析 + 复习PDF位置标注）

| 章节 | 题目构成 | 文件 |
|---|---|---|
| 第 1 章 生成式 AI 的概念与运作原理 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第 2 章 提示工程的理解与概念 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第 4 章 面向大学生的提示应用 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技术说明

- 纯 HTML/CSS/JS **单文件** — 无需构建或安装，可在任何静态托管环境中运行
- 像素字体：[Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN） / 角色·背景图片：内嵌 base64
- 音效：Web Audio API 振荡器合成 — 原创生成音，无版权顾虑
- 题目来源：基于课程「期中复习」摘要PDF（第1·2·4章）自制题目

---

<a id="ja"></a>

# 🎮 生成AIの活用戦略 — 中間試験シミュレーション

「生成AIの活用戦略」の中間試験範囲（第1・2・4章）をドット絵のゲームで復習する
**50問の模試シミュレーション**です。ブラウザですぐに実行できます。

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> （デプロイ後、上のリンクを実際のアドレスに置き換えてください）

![タイトル画面](screenshot.png)

## 言語

このシリーズは、韓国語の原本と6つの外国語版で見ることができます。

- 選び方: 画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版に移動します。翻訳版のアドレスから入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐに開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特徴

- **4つのモード** — 全体50問（章ごとの配分：択一式24・記述式16・○×10）＋ 章ごと25問 × 3
- **問題形式** — 択一式・○×・記述式（模範解答を確認して自己採点）
- ⏱ **タイマー** — 択一式30秒・○×20秒・記述式45秒、残り5秒でティック音、時間切れは自動で不正解（トグルでOFF可能）
- 🔊 **チップチューン効果音** — 正解・不正解・3連続ストリーク・タイムアップ・結果のメロディ（Web Audio API合成、外部音源ファイルなし）
- 😍 **スコア別キャラクター表情6段階** — 90↑ 歓喜 / 80↑ 得意げ / 70↑ 決意 / 60↑ 驚愕 / 40↑ 眠気 / それ未満は号泣
- 実行のたびに**新しいランダム構成＋選択肢シャッフル**、問題ごとに**解説＋レビューPDFの位置表示**
- 結果画面に**章別正答率バー＋不正解問題のレビューモード**、キーボード操作対応（1〜4、O/X、Enter）

## 🗂 リポジトリ構成

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pagesへのデプロイ方法

### 方法A — Webでクリックだけ（おすすめ）

1. GitHubにログイン → 右上の **+** → **New repository**
2. リポジトリ名を入力（例: `midterm-sim`）→ **Public** を選択 → **Create repository**
3. リポジトリ画面の **"uploading an existing file"** リンクをクリック
4. このフォルダの `index.html`、`README.md`、`.nojekyll`、`pdfs/`（フォルダごと）、`screenshot.png` を**すべてドラッグ** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 方法B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 模擬試験PDF（問題 → 正解 → 解説＋レビューPDFの位置表示）

| 章 | 問題構成 | ファイル |
|---|---|---|
| 第1章 生成AIの概念と作動原理 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第2章 プロンプトエンジニアリングの理解と概念 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第4章 大学生のためのプロンプト活用 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技術ノート

- 純粋なHTML/CSS/JSの**単一ファイル** — ビルドやインストール不要、どの静的ホスティングでも動作
- ピクセルフォント: [Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN）／キャラクター・背景画像: base64埋め込み
- 効果音: Web Audio APIのオシレーター合成 — 著作権の心配がない自作音
- 問題の出典: 講義「中間試験レビュー」の要約PDF（1・2・4章）に基づく自作問題

---

<a id="uz"></a>

# 🎮 Generativ AI dan foydalanish strategiyasi — oraliq imtihon simulyatsiyasi

«Generativ AI dan foydalanish strategiyasi» oraliq imtihon materiali (1, 2 va 4-boblar) ni piksel-art oʻyin shaklida takrorlash
**50 savollik sinov simulyatsiyasi**. Brauzerda bevosita ishlaydi.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (Joylashtirgandan keyin yuqoridagi havolani haqiqiy manzil bilan almashtiring)

![Sarlavha ekrani](screenshot.png)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrilishi mumkin.

- Tanlash usuli: sahifa yuqorisidagi 🌐 til tanlash ro'yxati yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys tilidagi sahifaga birinchi kirganingizda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tildagi variantga o'tadi. Tarjima manzili orqali kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shilsa, o'sha tilda to'g'ridan-to'g'ri ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Xususiyatlar

- **4 xil rejim** — jami 50 ta savol (bob nisbati bo'yicha aralash: test 24 · qisqa javob 16 · to'g'ri/noto'g'ri 10) + har bob bo'yicha 25 ta savol × 3
- **Savol turlari** — test · to'g'ri/noto'g'ri · qisqa javob (namunaviy javobni ko'rib, o'zingiz baholaysiz)
- ⏱ **Taymer** — test 30 soniya · to'g'ri/noto'g'ri 20 soniya · qisqa javob 45 soniya; oxirgi 5 soniyada tik ovozi, vaqt tugasa avtomatik noto'g'ri deb hisoblanadi (almashtirgich bilan o'chirish mumkin)
- 🔊 **Chiptyun effektlari** — to'g'ri/noto'g'ri javob, 3 ketma-ket to'g'ri, vaqt tugashi va natija kuylari (Web Audio API bilan sintez, tashqi audio fayl yo'q)
- 😍 **Ballga qarab qahramon ifodasi, 6 bosqich** — 90+ quvonch / 80+ g'alaba / 70+ qat'iyat / 60+ hayrat / 40+ uyquchanlik / undan past: yig'lash
- Har bir ishga tushirishda **yangi tasodifiy tuzilma + variantlar aralashtiriladi**, har bir savolda **izoh + sharh PDF joylashuvi** ko'rsatiladi
- Natija ekranida **bob bo'yicha to'g'ri javoblar foizi grafigi + noto'g'ri savollarni qayta ko'rish rejimi**, klaviatura bilan boshqarish (1~4, O/X, Enter)

## 🗂 Omborning tuzilishi

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages'ga joylash usuli

### A usul — faqat veb orqali, bosish bilan (tavsiya etiladi)

1. GitHub'ga kiring → o'ng yuqori burchakdagi **+** → **New repository**
2. Ombor nomini kiriting (masalan: `midterm-sim`) → **Public** ni tanlang → **Create repository**
3. Ombor sahifasida **"uploading an existing file"** havolasini bosing
4. Bu papkadagi `index.html`, `README.md`, `.nojekyll`, `pdfs/` (butunlay), `screenshot.png` fayllarini **hammasini sudrab olib keling** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### B usul — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 Sinov PDF (savol → javob → izoh + sharh PDF joylashuvi)

| Bob | Savollar tarkibi | Fayllar |
|---|---|---|
| 1-bob. Generativ AI tushunchasi va ishlash prinsipi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 2-bob. Prompt muhandisligini tushunish va tushunchasi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 4-bob. Talabalar uchun prompt'dan foydalanish | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Texnik eslatmalar

- Sof HTML/CSS/JS **bitta fayl** — qurish yoki o'rnatish talab qilinmaydi, statik hosting'ning istalgan joyida ishlaydi
- Piksel shrift: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / qahramon va fon rasmlari: base64 ichiga joylangan
- Ovozli effektlar: Web Audio API oscillator sintezi — mualliflik huquqi muammosiz, o'zimiz yaratgan ovozlar
- Savollar manbasi: dars «O'rta muddatli nazorat sharhi» xulosa PDF (1, 2, 4-boblar) asosida o'zimiz tuzilgan savollar

---

<a id="ru"></a>

# 🎮 Стратегия использования генеративного ИИ — симуляция промежуточного экзамена

Пиксельная игра для повторения главы 1–2 и 4 «Стратегии использования генеративного ИИ».
**Симуляция пробного экзамена на 50 вопросов**. Запускается прямо в браузере.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (После публикации замените ссылку выше на реальный адрес.)

![Титульный экран](screenshot.png)

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоперевод: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы уже открыли переводную версию по ссылке, она открывается без изменений.
- Добавьте в конец адреса `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Особенности

- **4 режима** — полный тест из 50 вопросов (смешанный по главам: 24 с выбором · 16 короткого ответа · 10 верно/неверно) + по 25 вопросов на каждую главу × 3
- **Типы вопросов** — с выбором · верно/неверно · короткий ответ (сверка с примерным ответом, самопроверка)
- ⏱ **Таймер** — выбор 30 с · верно/неверно 20 с · короткий ответ 45 с, тиканье за последние 5 с, автоматический неверный ответ по истечении времени (можно выключить переключателем)
- 🔊 **Чиптюн-звуки** — мелодии для верного и неверного ответа, серии из 3 верных, окончания времени и результата (синтез Web Audio API, без внешних аудиофайлов)
- 😍 **6 выражений персонажа по баллам** — 90+ восторг / 80+ торжество / 70+ решимость / 60+ изумление / 40+ сонливость / ниже — слёзы
- При каждом запуске **новый случайный состав и перемешанные варианты**, у каждого вопроса **пояснение + указание места в PDF с обзором**
- На экране результатов **полоса правильных ответов по главам и режим повтора неверных вопросов**, поддержка клавиатуры (1–4, O/X, Enter)

## 🗂 Состав репозитория

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Как развернуть на GitHub Pages

### Способ A — полностью в браузере, кликами (рекомендуется)

1. Войдите в GitHub → в правом верхнем углу нажмите **+** → **New repository**
2. Введите имя репозитория (например, `midterm-sim`) → выберите **Public** → **Create repository**
3. На странице репозитория нажмите ссылку **"uploading an existing file"**
4. **Перетащите все** из этой папки: `index.html`, `README.md`, `.nojekyll`, папку `pdfs/` (целиком) и `screenshot.png` → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### Способ B — через git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 PDF пробного экзамена (вопросы → ответы → пояснения + указание места в PDF с обзором)

| Глава | Состав вопросов | Файлы |
|---|---|---|
| Глава 1. Понятие и принципы работы генеративного ИИ | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Глава 2. Понимание и концепции промпт-инжиниринга | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Глава 4. Использование промптов для студентов | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Технические заметки

- **Один файл** на чистом HTML/CSS/JS — без сборки и установки, работает на любом статическом хостинге
- Пиксельный шрифт: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / изображения персонажей и фон: встроены в base64
- Звуки: синтез осцилляторами Web Audio API — собственные звуки без проблем с авторскими правами
- Источник вопросов: собственные вопросы на основе сводного PDF лекции «Обзор к промежуточному экзамену» (главы 1, 2, 4)

---

<a id="vi"></a>

# 🎮 Chiến lược ứng dụng AI tạo sinh — Mô phỏng ôn thi giữa kỳ

Trò chơi pixel art ôn tập phạm vi thi giữa kỳ của giáo trình 「Chiến lược ứng dụng AI tạo sinh」 (chương 1, 2, 4).
**Mô phỏng đề thi thử 50 câu**. Chạy trực tiếp trên trình duyệt.

> ▶ **Chơi ngay**: `https://<사용자명>.github.io/<저장소명>/`
> (Sau khi triển khai, hãy thay đường dẫn trên bằng địa chỉ thực tế.)

![Màn hình tiêu đề](screenshot.png)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở trực tiếp bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Đặc điểm

- **4 chế độ** — Toàn bộ 50 câu (phối tỉ lệ theo chương: trắc nghiệm 24 · điền đáp án ngắn 16 · Đúng/Sai 10) + 25 câu theo từng chương × 3
- **Loại câu hỏi** — Trắc nghiệm · Đúng/Sai · Điền đáp án ngắn (tự chấm sau khi xem đáp án mẫu)
- ⏱ **Bộ hẹn giờ** — Trắc nghiệm 30 giây · Đúng/Sai 20 giây · Điền đáp án ngắn 45 giây, tiếng tích 5 giây cuối, quá giờ tự động tính là sai (có thể tắt bằng công tắc)
- 🔊 **Hiệu ứng âm chiptune** — Giai điệu đúng · sai · chuỗi 3 câu liên tiếp · hết giờ · kết quả (tổng hợp bằng Web Audio API, không có tệp nhạc bên ngoài)
- 😍 **Biểu cảm nhân vật theo điểm, 6 cấp** — 90↑ Vui sướng / 80↑ Đắc ý / 70↑ Quyết tâm / 60↑ Kinh ngạc / 40↑ Buồn ngủ / Dưới đó là Khóc nức nở
- Mỗi lần chạy **bộ câu hỏi ngẫu nhiên mới + xáo trộn lựa chọn**, mỗi câu có **giải thích + chỉ dẫn vị trí trong PDF ôn tập**
- Màn hình kết quả có **biểu đồ cột tỉ lệ đúng theo chương + chế độ xem lại các câu sai**, hỗ trợ thao tác bàn phím (1~4, O/X, Enter)

## 🗂 Cấu trúc kho lưu trữ

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Cách triển khai trên GitHub Pages

### Cách A — Chỉ nhấp chuột trên web (khuyến nghị)

1. Đăng nhập GitHub → nhấn **+** ở góc trên bên phải → **New repository**
2. Nhập tên kho (ví dụ: `midterm-sim`) → chọn **Public** → **Create repository**
3. Nhấn vào liên kết **"uploading an existing file"** trên trang kho
4. **Kéo thả tất cả** `index.html`, `README.md`, `.nojekyll`, thư mục `pdfs/` (cả thư mục), `screenshot.png` trong thư mục này → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. Sau 1~2 phút, khi `https://<사용자명>.github.io/<저장소명>/` mở được là hoàn tất 🎉

### Cách B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 Nếu đặt tên repository là `<사용자명>.github.io`, trang sẽ chạy ngay ở thư mục gốc (`/`) của địa chỉ.

## 📄 PDF đề thi thử (câu hỏi → đáp án → giải thích + chỉ dẫn vị trí trong PDF ôn tập)

| Chương | Cấu trúc câu hỏi | Tệp |
|---|---|---|
| Chương 1. Khái niệm và nguyên lý hoạt động của AI tạo sinh | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chương 2. Hiểu biết và khái niệm về kỹ thuật prompt | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chương 4. Ứng dụng prompt dành cho sinh viên đại học | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Ghi chú kỹ thuật

- **Một tệp duy nhất** viết bằng HTML/CSS/JS thuần — không cần build hay cài đặt, chạy trên mọi dịch vụ lưu trữ tĩnh
- Phông chữ pixel: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / Ảnh nhân vật·nền: nhúng base64
- Âm thanh: tổng hợp dao động bằng Web Audio API — âm thanh tự tạo, không lo bản quyền
- Nguồn câu hỏi: câu hỏi tự soạn dựa trên PDF tóm tắt bài giảng 「Ôn tập giữa kỳ」 (Chương 1·2·4)

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 🎮 Generativ AI dan foydalanish strategiyasi — oraliq imtihon simulyatsiyasi

«Generativ AI dan foydalanish strategiyasi» oraliq imtihon materiali (1, 2 va 4-boblar) ni piksel-art oʻyin shaklida takrorlash
**50 savollik sinov simulyatsiyasi**. Brauzerda bevosita ishlaydi.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (Joylashtirgandan keyin yuqoridagi havolani haqiqiy manzil bilan almashtiring)

![Sarlavha ekrani](screenshot.png)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrilishi mumkin.

- Tanlash usuli: sahifa yuqorisidagi 🌐 til tanlash ro'yxati yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys tilidagi sahifaga birinchi kirganingizda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tildagi variantga o'tadi. Tarjima manzili orqali kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shilsa, o'sha tilda to'g'ridan-to'g'ri ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Xususiyatlar

- **4 xil rejim** — jami 50 ta savol (bob nisbati bo'yicha aralash: test 24 · qisqa javob 16 · to'g'ri/noto'g'ri 10) + har bob bo'yicha 25 ta savol × 3
- **Savol turlari** — test · to'g'ri/noto'g'ri · qisqa javob (namunaviy javobni ko'rib, o'zingiz baholaysiz)
- ⏱ **Taymer** — test 30 soniya · to'g'ri/noto'g'ri 20 soniya · qisqa javob 45 soniya; oxirgi 5 soniyada tik ovozi, vaqt tugasa avtomatik noto'g'ri deb hisoblanadi (almashtirgich bilan o'chirish mumkin)
- 🔊 **Chiptyun effektlari** — to'g'ri/noto'g'ri javob, 3 ketma-ket to'g'ri, vaqt tugashi va natija kuylari (Web Audio API bilan sintez, tashqi audio fayl yo'q)
- 😍 **Ballga qarab qahramon ifodasi, 6 bosqich** — 90+ quvonch / 80+ g'alaba / 70+ qat'iyat / 60+ hayrat / 40+ uyquchanlik / undan past: yig'lash
- Har bir ishga tushirishda **yangi tasodifiy tuzilma + variantlar aralashtiriladi**, har bir savolda **izoh + sharh PDF joylashuvi** ko'rsatiladi
- Natija ekranida **bob bo'yicha to'g'ri javoblar foizi grafigi + noto'g'ri savollarni qayta ko'rish rejimi**, klaviatura bilan boshqarish (1~4, O/X, Enter)

## 🗂 Omborning tuzilishi

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages'ga joylash usuli

### A usul — faqat veb orqali, bosish bilan (tavsiya etiladi)

1. GitHub'ga kiring → o'ng yuqori burchakdagi **+** → **New repository**
2. Ombor nomini kiriting (masalan: `midterm-sim`) → **Public** ni tanlang → **Create repository**
3. Ombor sahifasida **"uploading an existing file"** havolasini bosing
4. Bu papkadagi `index.html`, `README.md`, `.nojekyll`, `pdfs/` (butunlay), `screenshot.png` fayllarini **hammasini sudrab olib keling** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### B usul — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 Sinov PDF (savol → javob → izoh + sharh PDF joylashuvi)

| Bob | Savollar tarkibi | Fayllar |
|---|---|---|
| 1-bob. Generativ AI tushunchasi va ishlash prinsipi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 2-bob. Prompt muhandisligini tushunish va tushunchasi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 4-bob. Talabalar uchun prompt'dan foydalanish | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Texnik eslatmalar

- Sof HTML/CSS/JS **bitta fayl** — qurish yoki o'rnatish talab qilinmaydi, statik hosting'ning istalgan joyida ishlaydi
- Piksel shrift: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / qahramon va fon rasmlari: base64 ichiga joylangan
- Ovozli effektlar: Web Audio API oscillator sintezi — mualliflik huquqi muammosiz, o'zimiz yaratgan ovozlar
- Savollar manbasi: dars «O'rta muddatli nazorat sharhi» xulosa PDF (1, 2, 4-boblar) asosida o'zimiz tuzilgan savollar

---

<a id="en"></a>

# 🎮 Strategies for Using Generative AI — Midterm Simulation

A pixel-art game for reviewing the midterm scope (Chapters 1, 2, and 4) of "Strategies for Using Generative AI"
It is a **50-question mock exam simulation**. It runs directly in the browser.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (After deployment, replace the link above with the actual address.)

![Title screen](screenshot.png)

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. The chosen language is remembered in the browser.
- Auto switch: when first visiting the Korean page, if the browser language is a supported one, it switches to that language edition. If you enter through a translated address, it opens as is.
- Append `?lang=en` style to the address to open directly in that language.
- Language edition files are of the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View directly |
|---|---|---|
| 한국어 | `index.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Features

- **4 modes** — Full 50 questions (chapter-ratio mix: 24 multiple choice · 16 short answer · 10 true/false) + 25 questions × 3 per chapter
- **Question types** — Multiple choice · True/False · Short answer (self-grade against the sample answer)
- ⏱ **Timer** — Multiple choice 30s · True/False 20s · Short answer 45s, tick sound in the last 5 seconds, auto-marked wrong on timeout (can be turned off)
- 🔊 **Chiptune sound effects** — Melodies for correct, wrong, 3-in-a-row streak, time up, and results (synthesized with the Web Audio API, no external audio files)
- 😍 **Character expressions by score, 6 tiers** — 90+ ecstatic / 80+ smug / 70+ determined / 60+ shocked / 40+ sleepy / below that, in tears
- Every run gets a **new random set and shuffled choices**, with an **explanation and review PDF location** for each question
- Results screen shows **per-chapter accuracy bars and a wrong-answer review mode**, with keyboard controls (1–4, O/X, Enter)

## 🗂 Repository structure

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 How to deploy on GitHub Pages

### Method A — Click-only on the web (recommended)

1. Log in to GitHub → top right **+** → **New repository**
2. Enter a repository name (e.g. `midterm-sim`) → select **Public** → **Create repository**
3. Click the **"uploading an existing file"** link on the repository page
4. **Drag all of** `index.html`, `README.md`, `.nojekyll`, `pdfs/` (whole folder), and `screenshot.png` from this folder → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### Method B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 Mock exam PDF (questions → answers → explanations + review PDF locations)

| Chapter | Question mix | Files |
|---|---|---|
| Chapter 1: Concepts and Operating Principles of Generative AI | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chapter 2: Understanding and Concepts of Prompt Engineering | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chapter 4: Prompt Use for University Students | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Technical notes

- A **single file** of plain HTML/CSS/JS — no build or install, runs on any static host
- Pixel font: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / Character and background images: embedded as base64
- Sound effects: Web Audio API oscillator synthesis — self-generated sounds with no copyright concerns
- Question source: Original questions based on the summary PDF of the lecture "Midterm Review" (Chapters 1, 2, and 4)

---

<a id="zh"></a>

# 🎮 生成式 AI 的应用策略——期中模拟

用像素风游戏复习《生成式 AI 的应用策略》期中范围（第 1、2、4 章）的
**50 题模拟考**，可直接在浏览器中运行。

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> （部署后请将上方链接替换为实际地址）

![标题画面](screenshot.png)

## 语言

本系列可以阅读韩语原版以及 6 种外语版本。

- 选择方法：可在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持语言，将自动切换到该语言版本。若通过译文版地址进入，则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特色

- **4种模式** — 全部50题（按章节比例组合：选择题24 · 简答题16 · 判断题10）+ 每章25题 × 3
- **题型** — 选择题 · 判断题 · 简答题（查看示例答案后自行评分）
- ⏱ **计时器** — 选择题30秒 · 判断题20秒 · 简答题45秒，最后5秒滴答提示，超时自动判为错误（可用开关关闭）
- 🔊 **8位风格音效** — 正确·错误·3连击·时间到·结果旋律（Web Audio API合成，无外部音频文件）
- 😍 **按分数切换的角色表情6阶段** — 90↑ 欢呼 / 80↑ 得意 / 70↑ 坚定 / 60↑ 惊愕 / 40↑ 困倦 / 以下 哭泣
- 每次运行都会**重新随机组卷并打乱选项**，每题附**解析 + 复习PDF位置标注**
- 结果页面提供**各章正确率柱状图 + 错题复习模式**，支持键盘操作（1~4、O/X、Enter）

## 🗂 仓库结构

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages 部署方法

### 方法A — 网页点击即可完成（推荐）

1. 登录 GitHub → 右上角 **+** → **New repository**
2. 输入仓库名（例如 `midterm-sim`）→ 选择 **Public** → **Create repository**
3. 点击仓库页面中的 **"uploading an existing file"** 链接
4. 将本文件夹中的 `index.html`、`README.md`、`.nojekyll`、整个 `pdfs/` 文件夹、`screenshot.png` **全部拖入** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 方法B — git 命令行

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 模拟试卷PDF（题目 → 答案 → 解析 + 复习PDF位置标注）

| 章节 | 题目构成 | 文件 |
|---|---|---|
| 第 1 章 生成式 AI 的概念与运作原理 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第 2 章 提示工程的理解与概念 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第 4 章 面向大学生的提示应用 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技术说明

- 纯 HTML/CSS/JS **单文件** — 无需构建或安装，可在任何静态托管环境中运行
- 像素字体：[Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN） / 角色·背景图片：内嵌 base64
- 音效：Web Audio API 振荡器合成 — 原创生成音，无版权顾虑
- 题目来源：基于课程「期中复习」摘要PDF（第1·2·4章）自制题目

---

<a id="ja"></a>

# 🎮 生成AIの活用戦略 — 中間試験シミュレーション

「生成AIの活用戦略」の中間試験範囲（第1・2・4章）をドット絵のゲームで復習する
**50問の模試シミュレーション**です。ブラウザですぐに実行できます。

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> （デプロイ後、上のリンクを実際のアドレスに置き換えてください）

![タイトル画面](screenshot.png)

## 言語

このシリーズは、韓国語の原本と6つの外国語版で見ることができます。

- 選び方: 画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版に移動します。翻訳版のアドレスから入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐに開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特徴

- **4つのモード** — 全体50問（章ごとの配分：択一式24・記述式16・○×10）＋ 章ごと25問 × 3
- **問題形式** — 択一式・○×・記述式（模範解答を確認して自己採点）
- ⏱ **タイマー** — 択一式30秒・○×20秒・記述式45秒、残り5秒でティック音、時間切れは自動で不正解（トグルでOFF可能）
- 🔊 **チップチューン効果音** — 正解・不正解・3連続ストリーク・タイムアップ・結果のメロディ（Web Audio API合成、外部音源ファイルなし）
- 😍 **スコア別キャラクター表情6段階** — 90↑ 歓喜 / 80↑ 得意げ / 70↑ 決意 / 60↑ 驚愕 / 40↑ 眠気 / それ未満は号泣
- 実行のたびに**新しいランダム構成＋選択肢シャッフル**、問題ごとに**解説＋レビューPDFの位置表示**
- 結果画面に**章別正答率バー＋不正解問題のレビューモード**、キーボード操作対応（1〜4、O/X、Enter）

## 🗂 リポジトリ構成

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pagesへのデプロイ方法

### 方法A — Webでクリックだけ（おすすめ）

1. GitHubにログイン → 右上の **+** → **New repository**
2. リポジトリ名を入力（例: `midterm-sim`）→ **Public** を選択 → **Create repository**
3. リポジトリ画面の **"uploading an existing file"** リンクをクリック
4. このフォルダの `index.html`、`README.md`、`.nojekyll`、`pdfs/`（フォルダごと）、`screenshot.png` を**すべてドラッグ** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 方法B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 模擬試験PDF（問題 → 正解 → 解説＋レビューPDFの位置表示）

| 章 | 問題構成 | ファイル |
|---|---|---|
| 第1章 生成AIの概念と作動原理 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第2章 プロンプトエンジニアリングの理解と概念 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第4章 大学生のためのプロンプト活用 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技術ノート

- 純粋なHTML/CSS/JSの**単一ファイル** — ビルドやインストール不要、どの静的ホスティングでも動作
- ピクセルフォント: [Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN）／キャラクター・背景画像: base64埋め込み
- 効果音: Web Audio APIのオシレーター合成 — 著作権の心配がない自作音
- 問題の出典: 講義「中間試験レビュー」の要約PDF（1・2・4章）に基づく自作問題

---

<a id="uz"></a>

# 🎮 Generativ AI dan foydalanish strategiyasi — oraliq imtihon simulyatsiyasi

«Generativ AI dan foydalanish strategiyasi» oraliq imtihon materiali (1, 2 va 4-boblar) ni piksel-art oʻyin shaklida takrorlash
**50 savollik sinov simulyatsiyasi**. Brauzerda bevosita ishlaydi.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (Joylashtirgandan keyin yuqoridagi havolani haqiqiy manzil bilan almashtiring)

![Sarlavha ekrani](screenshot.png)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrilishi mumkin.

- Tanlash usuli: sahifa yuqorisidagi 🌐 til tanlash ro'yxati yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys tilidagi sahifaga birinchi kirganingizda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tildagi variantga o'tadi. Tarjima manzili orqali kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shilsa, o'sha tilda to'g'ridan-to'g'ri ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Xususiyatlar

- **4 xil rejim** — jami 50 ta savol (bob nisbati bo'yicha aralash: test 24 · qisqa javob 16 · to'g'ri/noto'g'ri 10) + har bob bo'yicha 25 ta savol × 3
- **Savol turlari** — test · to'g'ri/noto'g'ri · qisqa javob (namunaviy javobni ko'rib, o'zingiz baholaysiz)
- ⏱ **Taymer** — test 30 soniya · to'g'ri/noto'g'ri 20 soniya · qisqa javob 45 soniya; oxirgi 5 soniyada tik ovozi, vaqt tugasa avtomatik noto'g'ri deb hisoblanadi (almashtirgich bilan o'chirish mumkin)
- 🔊 **Chiptyun effektlari** — to'g'ri/noto'g'ri javob, 3 ketma-ket to'g'ri, vaqt tugashi va natija kuylari (Web Audio API bilan sintez, tashqi audio fayl yo'q)
- 😍 **Ballga qarab qahramon ifodasi, 6 bosqich** — 90+ quvonch / 80+ g'alaba / 70+ qat'iyat / 60+ hayrat / 40+ uyquchanlik / undan past: yig'lash
- Har bir ishga tushirishda **yangi tasodifiy tuzilma + variantlar aralashtiriladi**, har bir savolda **izoh + sharh PDF joylashuvi** ko'rsatiladi
- Natija ekranida **bob bo'yicha to'g'ri javoblar foizi grafigi + noto'g'ri savollarni qayta ko'rish rejimi**, klaviatura bilan boshqarish (1~4, O/X, Enter)

## 🗂 Omborning tuzilishi

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages'ga joylash usuli

### A usul — faqat veb orqali, bosish bilan (tavsiya etiladi)

1. GitHub'ga kiring → o'ng yuqori burchakdagi **+** → **New repository**
2. Ombor nomini kiriting (masalan: `midterm-sim`) → **Public** ni tanlang → **Create repository**
3. Ombor sahifasida **"uploading an existing file"** havolasini bosing
4. Bu papkadagi `index.html`, `README.md`, `.nojekyll`, `pdfs/` (butunlay), `screenshot.png` fayllarini **hammasini sudrab olib keling** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### B usul — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 Sinov PDF (savol → javob → izoh + sharh PDF joylashuvi)

| Bob | Savollar tarkibi | Fayllar |
|---|---|---|
| 1-bob. Generativ AI tushunchasi va ishlash prinsipi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 2-bob. Prompt muhandisligini tushunish va tushunchasi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 4-bob. Talabalar uchun prompt'dan foydalanish | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Texnik eslatmalar

- Sof HTML/CSS/JS **bitta fayl** — qurish yoki o'rnatish talab qilinmaydi, statik hosting'ning istalgan joyida ishlaydi
- Piksel shrift: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / qahramon va fon rasmlari: base64 ichiga joylangan
- Ovozli effektlar: Web Audio API oscillator sintezi — mualliflik huquqi muammosiz, o'zimiz yaratgan ovozlar
- Savollar manbasi: dars «O'rta muddatli nazorat sharhi» xulosa PDF (1, 2, 4-boblar) asosida o'zimiz tuzilgan savollar

---

<a id="ru"></a>

# 🎮 Стратегия использования генеративного ИИ — симуляция промежуточного экзамена

Пиксельная игра для повторения главы 1–2 и 4 «Стратегии использования генеративного ИИ».
**Симуляция пробного экзамена на 50 вопросов**. Запускается прямо в браузере.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (После публикации замените ссылку выше на реальный адрес.)

![Титульный экран](screenshot.png)

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоперевод: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы уже открыли переводную версию по ссылке, она открывается без изменений.
- Добавьте в конец адреса `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Особенности

- **4 режима** — полный тест из 50 вопросов (смешанный по главам: 24 с выбором · 16 короткого ответа · 10 верно/неверно) + по 25 вопросов на каждую главу × 3
- **Типы вопросов** — с выбором · верно/неверно · короткий ответ (сверка с примерным ответом, самопроверка)
- ⏱ **Таймер** — выбор 30 с · верно/неверно 20 с · короткий ответ 45 с, тиканье за последние 5 с, автоматический неверный ответ по истечении времени (можно выключить переключателем)
- 🔊 **Чиптюн-звуки** — мелодии для верного и неверного ответа, серии из 3 верных, окончания времени и результата (синтез Web Audio API, без внешних аудиофайлов)
- 😍 **6 выражений персонажа по баллам** — 90+ восторг / 80+ торжество / 70+ решимость / 60+ изумление / 40+ сонливость / ниже — слёзы
- При каждом запуске **новый случайный состав и перемешанные варианты**, у каждого вопроса **пояснение + указание места в PDF с обзором**
- На экране результатов **полоса правильных ответов по главам и режим повтора неверных вопросов**, поддержка клавиатуры (1–4, O/X, Enter)

## 🗂 Состав репозитория

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Как развернуть на GitHub Pages

### Способ A — полностью в браузере, кликами (рекомендуется)

1. Войдите в GitHub → в правом верхнем углу нажмите **+** → **New repository**
2. Введите имя репозитория (например, `midterm-sim`) → выберите **Public** → **Create repository**
3. На странице репозитория нажмите ссылку **"uploading an existing file"**
4. **Перетащите все** из этой папки: `index.html`, `README.md`, `.nojekyll`, папку `pdfs/` (целиком) и `screenshot.png` → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### Способ B — через git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 PDF пробного экзамена (вопросы → ответы → пояснения + указание места в PDF с обзором)

| Глава | Состав вопросов | Файлы |
|---|---|---|
| Глава 1. Понятие и принципы работы генеративного ИИ | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Глава 2. Понимание и концепции промпт-инжиниринга | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Глава 4. Использование промптов для студентов | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Технические заметки

- **Один файл** на чистом HTML/CSS/JS — без сборки и установки, работает на любом статическом хостинге
- Пиксельный шрифт: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / изображения персонажей и фон: встроены в base64
- Звуки: синтез осцилляторами Web Audio API — собственные звуки без проблем с авторскими правами
- Источник вопросов: собственные вопросы на основе сводного PDF лекции «Обзор к промежуточному экзамену» (главы 1, 2, 4)

---

<a id="vi"></a>

# 🎮 Chiến lược ứng dụng AI tạo sinh — Mô phỏng ôn thi giữa kỳ

Trò chơi pixel art ôn tập phạm vi thi giữa kỳ của giáo trình 「Chiến lược ứng dụng AI tạo sinh」 (chương 1, 2, 4).
**Mô phỏng đề thi thử 50 câu**. Chạy trực tiếp trên trình duyệt.

> ▶ **Chơi ngay**: `https://<사용자명>.github.io/<저장소명>/`
> (Sau khi triển khai, hãy thay đường dẫn trên bằng địa chỉ thực tế.)

![Màn hình tiêu đề](screenshot.png)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở trực tiếp bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Đặc điểm

- **4 chế độ** — Toàn bộ 50 câu (phối tỉ lệ theo chương: trắc nghiệm 24 · điền đáp án ngắn 16 · Đúng/Sai 10) + 25 câu theo từng chương × 3
- **Loại câu hỏi** — Trắc nghiệm · Đúng/Sai · Điền đáp án ngắn (tự chấm sau khi xem đáp án mẫu)
- ⏱ **Bộ hẹn giờ** — Trắc nghiệm 30 giây · Đúng/Sai 20 giây · Điền đáp án ngắn 45 giây, tiếng tích 5 giây cuối, quá giờ tự động tính là sai (có thể tắt bằng công tắc)
- 🔊 **Hiệu ứng âm chiptune** — Giai điệu đúng · sai · chuỗi 3 câu liên tiếp · hết giờ · kết quả (tổng hợp bằng Web Audio API, không có tệp nhạc bên ngoài)
- 😍 **Biểu cảm nhân vật theo điểm, 6 cấp** — 90↑ Vui sướng / 80↑ Đắc ý / 70↑ Quyết tâm / 60↑ Kinh ngạc / 40↑ Buồn ngủ / Dưới đó là Khóc nức nở
- Mỗi lần chạy **bộ câu hỏi ngẫu nhiên mới + xáo trộn lựa chọn**, mỗi câu có **giải thích + chỉ dẫn vị trí trong PDF ôn tập**
- Màn hình kết quả có **biểu đồ cột tỉ lệ đúng theo chương + chế độ xem lại các câu sai**, hỗ trợ thao tác bàn phím (1~4, O/X, Enter)

## 🗂 Cấu trúc kho lưu trữ

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Cách triển khai trên GitHub Pages

### Cách A — Chỉ nhấp chuột trên web (khuyến nghị)

1. Đăng nhập GitHub → nhấn **+** ở góc trên bên phải → **New repository**
2. Nhập tên kho (ví dụ: `midterm-sim`) → chọn **Public** → **Create repository**
3. Nhấn vào liên kết **"uploading an existing file"** trên trang kho
4. **Kéo thả tất cả** `index.html`, `README.md`, `.nojekyll`, thư mục `pdfs/` (cả thư mục), `screenshot.png` trong thư mục này → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. Sau 1~2 phút, khi `https://<사용자명>.github.io/<저장소명>/` mở được là hoàn tất 🎉

### Cách B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 Nếu đặt tên repository là `<사용자명>.github.io`, trang sẽ chạy ngay ở thư mục gốc (`/`) của địa chỉ.

## 📄 PDF đề thi thử (câu hỏi → đáp án → giải thích + chỉ dẫn vị trí trong PDF ôn tập)

| Chương | Cấu trúc câu hỏi | Tệp |
|---|---|---|
| Chương 1. Khái niệm và nguyên lý hoạt động của AI tạo sinh | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chương 2. Hiểu biết và khái niệm về kỹ thuật prompt | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chương 4. Ứng dụng prompt dành cho sinh viên đại học | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Ghi chú kỹ thuật

- **Một tệp duy nhất** viết bằng HTML/CSS/JS thuần — không cần build hay cài đặt, chạy trên mọi dịch vụ lưu trữ tĩnh
- Phông chữ pixel: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / Ảnh nhân vật·nền: nhúng base64
- Âm thanh: tổng hợp dao động bằng Web Audio API — âm thanh tự tạo, không lo bản quyền
- Nguồn câu hỏi: câu hỏi tự soạn dựa trên PDF tóm tắt bài giảng 「Ôn tập giữa kỳ」 (Chương 1·2·4)

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 🎮 Стратегия использования генеративного ИИ — симуляция промежуточного экзамена

Пиксельная игра для повторения главы 1–2 и 4 «Стратегии использования генеративного ИИ».
**Симуляция пробного экзамена на 50 вопросов**. Запускается прямо в браузере.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (После публикации замените ссылку выше на реальный адрес.)

![Титульный экран](screenshot.png)

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоперевод: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы уже открыли переводную версию по ссылке, она открывается без изменений.
- Добавьте в конец адреса `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Особенности

- **4 режима** — полный тест из 50 вопросов (смешанный по главам: 24 с выбором · 16 короткого ответа · 10 верно/неверно) + по 25 вопросов на каждую главу × 3
- **Типы вопросов** — с выбором · верно/неверно · короткий ответ (сверка с примерным ответом, самопроверка)
- ⏱ **Таймер** — выбор 30 с · верно/неверно 20 с · короткий ответ 45 с, тиканье за последние 5 с, автоматический неверный ответ по истечении времени (можно выключить переключателем)
- 🔊 **Чиптюн-звуки** — мелодии для верного и неверного ответа, серии из 3 верных, окончания времени и результата (синтез Web Audio API, без внешних аудиофайлов)
- 😍 **6 выражений персонажа по баллам** — 90+ восторг / 80+ торжество / 70+ решимость / 60+ изумление / 40+ сонливость / ниже — слёзы
- При каждом запуске **новый случайный состав и перемешанные варианты**, у каждого вопроса **пояснение + указание места в PDF с обзором**
- На экране результатов **полоса правильных ответов по главам и режим повтора неверных вопросов**, поддержка клавиатуры (1–4, O/X, Enter)

## 🗂 Состав репозитория

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Как развернуть на GitHub Pages

### Способ A — полностью в браузере, кликами (рекомендуется)

1. Войдите в GitHub → в правом верхнем углу нажмите **+** → **New repository**
2. Введите имя репозитория (например, `midterm-sim`) → выберите **Public** → **Create repository**
3. На странице репозитория нажмите ссылку **"uploading an existing file"**
4. **Перетащите все** из этой папки: `index.html`, `README.md`, `.nojekyll`, папку `pdfs/` (целиком) и `screenshot.png` → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### Способ B — через git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 PDF пробного экзамена (вопросы → ответы → пояснения + указание места в PDF с обзором)

| Глава | Состав вопросов | Файлы |
|---|---|---|
| Глава 1. Понятие и принципы работы генеративного ИИ | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Глава 2. Понимание и концепции промпт-инжиниринга | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Глава 4. Использование промптов для студентов | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Технические заметки

- **Один файл** на чистом HTML/CSS/JS — без сборки и установки, работает на любом статическом хостинге
- Пиксельный шрифт: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / изображения персонажей и фон: встроены в base64
- Звуки: синтез осцилляторами Web Audio API — собственные звуки без проблем с авторскими правами
- Источник вопросов: собственные вопросы на основе сводного PDF лекции «Обзор к промежуточному экзамену» (главы 1, 2, 4)

---

<a id="en"></a>

# 🎮 Strategies for Using Generative AI — Midterm Simulation

A pixel-art game for reviewing the midterm scope (Chapters 1, 2, and 4) of "Strategies for Using Generative AI"
It is a **50-question mock exam simulation**. It runs directly in the browser.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (After deployment, replace the link above with the actual address.)

![Title screen](screenshot.png)

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. The chosen language is remembered in the browser.
- Auto switch: when first visiting the Korean page, if the browser language is a supported one, it switches to that language edition. If you enter through a translated address, it opens as is.
- Append `?lang=en` style to the address to open directly in that language.
- Language edition files are of the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View directly |
|---|---|---|
| 한국어 | `index.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Features

- **4 modes** — Full 50 questions (chapter-ratio mix: 24 multiple choice · 16 short answer · 10 true/false) + 25 questions × 3 per chapter
- **Question types** — Multiple choice · True/False · Short answer (self-grade against the sample answer)
- ⏱ **Timer** — Multiple choice 30s · True/False 20s · Short answer 45s, tick sound in the last 5 seconds, auto-marked wrong on timeout (can be turned off)
- 🔊 **Chiptune sound effects** — Melodies for correct, wrong, 3-in-a-row streak, time up, and results (synthesized with the Web Audio API, no external audio files)
- 😍 **Character expressions by score, 6 tiers** — 90+ ecstatic / 80+ smug / 70+ determined / 60+ shocked / 40+ sleepy / below that, in tears
- Every run gets a **new random set and shuffled choices**, with an **explanation and review PDF location** for each question
- Results screen shows **per-chapter accuracy bars and a wrong-answer review mode**, with keyboard controls (1–4, O/X, Enter)

## 🗂 Repository structure

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 How to deploy on GitHub Pages

### Method A — Click-only on the web (recommended)

1. Log in to GitHub → top right **+** → **New repository**
2. Enter a repository name (e.g. `midterm-sim`) → select **Public** → **Create repository**
3. Click the **"uploading an existing file"** link on the repository page
4. **Drag all of** `index.html`, `README.md`, `.nojekyll`, `pdfs/` (whole folder), and `screenshot.png` from this folder → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### Method B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 Mock exam PDF (questions → answers → explanations + review PDF locations)

| Chapter | Question mix | Files |
|---|---|---|
| Chapter 1: Concepts and Operating Principles of Generative AI | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chapter 2: Understanding and Concepts of Prompt Engineering | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chapter 4: Prompt Use for University Students | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Technical notes

- A **single file** of plain HTML/CSS/JS — no build or install, runs on any static host
- Pixel font: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / Character and background images: embedded as base64
- Sound effects: Web Audio API oscillator synthesis — self-generated sounds with no copyright concerns
- Question source: Original questions based on the summary PDF of the lecture "Midterm Review" (Chapters 1, 2, and 4)

---

<a id="zh"></a>

# 🎮 生成式 AI 的应用策略——期中模拟

用像素风游戏复习《生成式 AI 的应用策略》期中范围（第 1、2、4 章）的
**50 题模拟考**，可直接在浏览器中运行。

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> （部署后请将上方链接替换为实际地址）

![标题画面](screenshot.png)

## 语言

本系列可以阅读韩语原版以及 6 种外语版本。

- 选择方法：可在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持语言，将自动切换到该语言版本。若通过译文版地址进入，则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特色

- **4种模式** — 全部50题（按章节比例组合：选择题24 · 简答题16 · 判断题10）+ 每章25题 × 3
- **题型** — 选择题 · 判断题 · 简答题（查看示例答案后自行评分）
- ⏱ **计时器** — 选择题30秒 · 判断题20秒 · 简答题45秒，最后5秒滴答提示，超时自动判为错误（可用开关关闭）
- 🔊 **8位风格音效** — 正确·错误·3连击·时间到·结果旋律（Web Audio API合成，无外部音频文件）
- 😍 **按分数切换的角色表情6阶段** — 90↑ 欢呼 / 80↑ 得意 / 70↑ 坚定 / 60↑ 惊愕 / 40↑ 困倦 / 以下 哭泣
- 每次运行都会**重新随机组卷并打乱选项**，每题附**解析 + 复习PDF位置标注**
- 结果页面提供**各章正确率柱状图 + 错题复习模式**，支持键盘操作（1~4、O/X、Enter）

## 🗂 仓库结构

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages 部署方法

### 方法A — 网页点击即可完成（推荐）

1. 登录 GitHub → 右上角 **+** → **New repository**
2. 输入仓库名（例如 `midterm-sim`）→ 选择 **Public** → **Create repository**
3. 点击仓库页面中的 **"uploading an existing file"** 链接
4. 将本文件夹中的 `index.html`、`README.md`、`.nojekyll`、整个 `pdfs/` 文件夹、`screenshot.png` **全部拖入** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 方法B — git 命令行

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 模拟试卷PDF（题目 → 答案 → 解析 + 复习PDF位置标注）

| 章节 | 题目构成 | 文件 |
|---|---|---|
| 第 1 章 生成式 AI 的概念与运作原理 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第 2 章 提示工程的理解与概念 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第 4 章 面向大学生的提示应用 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技术说明

- 纯 HTML/CSS/JS **单文件** — 无需构建或安装，可在任何静态托管环境中运行
- 像素字体：[Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN） / 角色·背景图片：内嵌 base64
- 音效：Web Audio API 振荡器合成 — 原创生成音，无版权顾虑
- 题目来源：基于课程「期中复习」摘要PDF（第1·2·4章）自制题目

---

<a id="ja"></a>

# 🎮 生成AIの活用戦略 — 中間試験シミュレーション

「生成AIの活用戦略」の中間試験範囲（第1・2・4章）をドット絵のゲームで復習する
**50問の模試シミュレーション**です。ブラウザですぐに実行できます。

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> （デプロイ後、上のリンクを実際のアドレスに置き換えてください）

![タイトル画面](screenshot.png)

## 言語

このシリーズは、韓国語の原本と6つの外国語版で見ることができます。

- 選び方: 画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版に移動します。翻訳版のアドレスから入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐに開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特徴

- **4つのモード** — 全体50問（章ごとの配分：択一式24・記述式16・○×10）＋ 章ごと25問 × 3
- **問題形式** — 択一式・○×・記述式（模範解答を確認して自己採点）
- ⏱ **タイマー** — 択一式30秒・○×20秒・記述式45秒、残り5秒でティック音、時間切れは自動で不正解（トグルでOFF可能）
- 🔊 **チップチューン効果音** — 正解・不正解・3連続ストリーク・タイムアップ・結果のメロディ（Web Audio API合成、外部音源ファイルなし）
- 😍 **スコア別キャラクター表情6段階** — 90↑ 歓喜 / 80↑ 得意げ / 70↑ 決意 / 60↑ 驚愕 / 40↑ 眠気 / それ未満は号泣
- 実行のたびに**新しいランダム構成＋選択肢シャッフル**、問題ごとに**解説＋レビューPDFの位置表示**
- 結果画面に**章別正答率バー＋不正解問題のレビューモード**、キーボード操作対応（1〜4、O/X、Enter）

## 🗂 リポジトリ構成

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pagesへのデプロイ方法

### 方法A — Webでクリックだけ（おすすめ）

1. GitHubにログイン → 右上の **+** → **New repository**
2. リポジトリ名を入力（例: `midterm-sim`）→ **Public** を選択 → **Create repository**
3. リポジトリ画面の **"uploading an existing file"** リンクをクリック
4. このフォルダの `index.html`、`README.md`、`.nojekyll`、`pdfs/`（フォルダごと）、`screenshot.png` を**すべてドラッグ** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### 方法B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 模擬試験PDF（問題 → 正解 → 解説＋レビューPDFの位置表示）

| 章 | 問題構成 | ファイル |
|---|---|---|
| 第1章 生成AIの概念と作動原理 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第2章 プロンプトエンジニアリングの理解と概念 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第4章 大学生のためのプロンプト活用 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技術ノート

- 純粋なHTML/CSS/JSの**単一ファイル** — ビルドやインストール不要、どの静的ホスティングでも動作
- ピクセルフォント: [Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN）／キャラクター・背景画像: base64埋め込み
- 効果音: Web Audio APIのオシレーター合成 — 著作権の心配がない自作音
- 問題の出典: 講義「中間試験レビュー」の要約PDF（1・2・4章）に基づく自作問題

---

<a id="uz"></a>

# 🎮 Generativ AI dan foydalanish strategiyasi — oraliq imtihon simulyatsiyasi

«Generativ AI dan foydalanish strategiyasi» oraliq imtihon materiali (1, 2 va 4-boblar) ni piksel-art oʻyin shaklida takrorlash
**50 savollik sinov simulyatsiyasi**. Brauzerda bevosita ishlaydi.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (Joylashtirgandan keyin yuqoridagi havolani haqiqiy manzil bilan almashtiring)

![Sarlavha ekrani](screenshot.png)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrilishi mumkin.

- Tanlash usuli: sahifa yuqorisidagi 🌐 til tanlash ro'yxati yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys tilidagi sahifaga birinchi kirganingizda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tildagi variantga o'tadi. Tarjima manzili orqali kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shilsa, o'sha tilda to'g'ridan-to'g'ri ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Xususiyatlar

- **4 xil rejim** — jami 50 ta savol (bob nisbati bo'yicha aralash: test 24 · qisqa javob 16 · to'g'ri/noto'g'ri 10) + har bob bo'yicha 25 ta savol × 3
- **Savol turlari** — test · to'g'ri/noto'g'ri · qisqa javob (namunaviy javobni ko'rib, o'zingiz baholaysiz)
- ⏱ **Taymer** — test 30 soniya · to'g'ri/noto'g'ri 20 soniya · qisqa javob 45 soniya; oxirgi 5 soniyada tik ovozi, vaqt tugasa avtomatik noto'g'ri deb hisoblanadi (almashtirgich bilan o'chirish mumkin)
- 🔊 **Chiptyun effektlari** — to'g'ri/noto'g'ri javob, 3 ketma-ket to'g'ri, vaqt tugashi va natija kuylari (Web Audio API bilan sintez, tashqi audio fayl yo'q)
- 😍 **Ballga qarab qahramon ifodasi, 6 bosqich** — 90+ quvonch / 80+ g'alaba / 70+ qat'iyat / 60+ hayrat / 40+ uyquchanlik / undan past: yig'lash
- Har bir ishga tushirishda **yangi tasodifiy tuzilma + variantlar aralashtiriladi**, har bir savolda **izoh + sharh PDF joylashuvi** ko'rsatiladi
- Natija ekranida **bob bo'yicha to'g'ri javoblar foizi grafigi + noto'g'ri savollarni qayta ko'rish rejimi**, klaviatura bilan boshqarish (1~4, O/X, Enter)

## 🗂 Omborning tuzilishi

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages'ga joylash usuli

### A usul — faqat veb orqali, bosish bilan (tavsiya etiladi)

1. GitHub'ga kiring → o'ng yuqori burchakdagi **+** → **New repository**
2. Ombor nomini kiriting (masalan: `midterm-sim`) → **Public** ni tanlang → **Create repository**
3. Ombor sahifasida **"uploading an existing file"** havolasini bosing
4. Bu papkadagi `index.html`, `README.md`, `.nojekyll`, `pdfs/` (butunlay), `screenshot.png` fayllarini **hammasini sudrab olib keling** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### B usul — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 Sinov PDF (savol → javob → izoh + sharh PDF joylashuvi)

| Bob | Savollar tarkibi | Fayllar |
|---|---|---|
| 1-bob. Generativ AI tushunchasi va ishlash prinsipi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 2-bob. Prompt muhandisligini tushunish va tushunchasi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 4-bob. Talabalar uchun prompt'dan foydalanish | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Texnik eslatmalar

- Sof HTML/CSS/JS **bitta fayl** — qurish yoki o'rnatish talab qilinmaydi, statik hosting'ning istalgan joyida ishlaydi
- Piksel shrift: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / qahramon va fon rasmlari: base64 ichiga joylangan
- Ovozli effektlar: Web Audio API oscillator sintezi — mualliflik huquqi muammosiz, o'zimiz yaratgan ovozlar
- Savollar manbasi: dars «O'rta muddatli nazorat sharhi» xulosa PDF (1, 2, 4-boblar) asosida o'zimiz tuzilgan savollar

---

<a id="ru"></a>

# 🎮 Стратегия использования генеративного ИИ — симуляция промежуточного экзамена

Пиксельная игра для повторения главы 1–2 и 4 «Стратегии использования генеративного ИИ».
**Симуляция пробного экзамена на 50 вопросов**. Запускается прямо в браузере.

> ▶ **바로 플레이**: `https://<사용자명>.github.io/<저장소명>/`
> (После публикации замените ссылку выше на реальный адрес.)

![Титульный экран](screenshot.png)

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоперевод: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы уже открыли переводную версию по ссылке, она открывается без изменений.
- Добавьте в конец адреса `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Особенности

- **4 режима** — полный тест из 50 вопросов (смешанный по главам: 24 с выбором · 16 короткого ответа · 10 верно/неверно) + по 25 вопросов на каждую главу × 3
- **Типы вопросов** — с выбором · верно/неверно · короткий ответ (сверка с примерным ответом, самопроверка)
- ⏱ **Таймер** — выбор 30 с · верно/неверно 20 с · короткий ответ 45 с, тиканье за последние 5 с, автоматический неверный ответ по истечении времени (можно выключить переключателем)
- 🔊 **Чиптюн-звуки** — мелодии для верного и неверного ответа, серии из 3 верных, окончания времени и результата (синтез Web Audio API, без внешних аудиофайлов)
- 😍 **6 выражений персонажа по баллам** — 90+ восторг / 80+ торжество / 70+ решимость / 60+ изумление / 40+ сонливость / ниже — слёзы
- При каждом запуске **новый случайный состав и перемешанные варианты**, у каждого вопроса **пояснение + указание места в PDF с обзором**
- На экране результатов **полоса правильных ответов по главам и режим повтора неверных вопросов**, поддержка клавиатуры (1–4, O/X, Enter)

## 🗂 Состав репозитория

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Как развернуть на GitHub Pages

### Способ A — полностью в браузере, кликами (рекомендуется)

1. Войдите в GitHub → в правом верхнем углу нажмите **+** → **New repository**
2. Введите имя репозитория (например, `midterm-sim`) → выберите **Public** → **Create repository**
3. На странице репозитория нажмите ссылку **"uploading an existing file"**
4. **Перетащите все** из этой папки: `index.html`, `README.md`, `.nojekyll`, папку `pdfs/` (целиком) и `screenshot.png` → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. 1~2분 후 `https://<사용자명>.github.io/<저장소명>/` 이 열리면 완료 🎉

### Способ B — через git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 저장소명을 `<사용자명>.github.io` 로 만들면 주소 루트(`/`)에서 바로 서비스됩니다.

## 📄 PDF пробного экзамена (вопросы → ответы → пояснения + указание места в PDF с обзором)

| Глава | Состав вопросов | Файлы |
|---|---|---|
| Глава 1. Понятие и принципы работы генеративного ИИ | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Глава 2. Понимание и концепции промпт-инжиниринга | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Глава 4. Использование промптов для студентов | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Технические заметки

- **Один файл** на чистом HTML/CSS/JS — без сборки и установки, работает на любом статическом хостинге
- Пиксельный шрифт: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / изображения персонажей и фон: встроены в base64
- Звуки: синтез осцилляторами Web Audio API — собственные звуки без проблем с авторскими правами
- Источник вопросов: собственные вопросы на основе сводного PDF лекции «Обзор к промежуточному экзамену» (главы 1, 2, 4)

---

<a id="vi"></a>

# 🎮 Chiến lược ứng dụng AI tạo sinh — Mô phỏng ôn thi giữa kỳ

Trò chơi pixel art ôn tập phạm vi thi giữa kỳ của giáo trình 「Chiến lược ứng dụng AI tạo sinh」 (chương 1, 2, 4).
**Mô phỏng đề thi thử 50 câu**. Chạy trực tiếp trên trình duyệt.

> ▶ **Chơi ngay**: `https://<사용자명>.github.io/<저장소명>/`
> (Sau khi triển khai, hãy thay đường dẫn trên bằng địa chỉ thực tế.)

![Màn hình tiêu đề](screenshot.png)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở trực tiếp bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Đặc điểm

- **4 chế độ** — Toàn bộ 50 câu (phối tỉ lệ theo chương: trắc nghiệm 24 · điền đáp án ngắn 16 · Đúng/Sai 10) + 25 câu theo từng chương × 3
- **Loại câu hỏi** — Trắc nghiệm · Đúng/Sai · Điền đáp án ngắn (tự chấm sau khi xem đáp án mẫu)
- ⏱ **Bộ hẹn giờ** — Trắc nghiệm 30 giây · Đúng/Sai 20 giây · Điền đáp án ngắn 45 giây, tiếng tích 5 giây cuối, quá giờ tự động tính là sai (có thể tắt bằng công tắc)
- 🔊 **Hiệu ứng âm chiptune** — Giai điệu đúng · sai · chuỗi 3 câu liên tiếp · hết giờ · kết quả (tổng hợp bằng Web Audio API, không có tệp nhạc bên ngoài)
- 😍 **Biểu cảm nhân vật theo điểm, 6 cấp** — 90↑ Vui sướng / 80↑ Đắc ý / 70↑ Quyết tâm / 60↑ Kinh ngạc / 40↑ Buồn ngủ / Dưới đó là Khóc nức nở
- Mỗi lần chạy **bộ câu hỏi ngẫu nhiên mới + xáo trộn lựa chọn**, mỗi câu có **giải thích + chỉ dẫn vị trí trong PDF ôn tập**
- Màn hình kết quả có **biểu đồ cột tỉ lệ đúng theo chương + chế độ xem lại các câu sai**, hỗ trợ thao tác bàn phím (1~4, O/X, Enter)

## 🗂 Cấu trúc kho lưu trữ

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Cách triển khai trên GitHub Pages

### Cách A — Chỉ nhấp chuột trên web (khuyến nghị)

1. Đăng nhập GitHub → nhấn **+** ở góc trên bên phải → **New repository**
2. Nhập tên kho (ví dụ: `midterm-sim`) → chọn **Public** → **Create repository**
3. Nhấn vào liên kết **"uploading an existing file"** trên trang kho
4. **Kéo thả tất cả** `index.html`, `README.md`, `.nojekyll`, thư mục `pdfs/` (cả thư mục), `screenshot.png` trong thư mục này → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. Sau 1~2 phút, khi `https://<사용자명>.github.io/<저장소명>/` mở được là hoàn tất 🎉

### Cách B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 Nếu đặt tên repository là `<사용자명>.github.io`, trang sẽ chạy ngay ở thư mục gốc (`/`) của địa chỉ.

## 📄 PDF đề thi thử (câu hỏi → đáp án → giải thích + chỉ dẫn vị trí trong PDF ôn tập)

| Chương | Cấu trúc câu hỏi | Tệp |
|---|---|---|
| Chương 1. Khái niệm và nguyên lý hoạt động của AI tạo sinh | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chương 2. Hiểu biết và khái niệm về kỹ thuật prompt | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chương 4. Ứng dụng prompt dành cho sinh viên đại học | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Ghi chú kỹ thuật

- **Một tệp duy nhất** viết bằng HTML/CSS/JS thuần — không cần build hay cài đặt, chạy trên mọi dịch vụ lưu trữ tĩnh
- Phông chữ pixel: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / Ảnh nhân vật·nền: nhúng base64
- Âm thanh: tổng hợp dao động bằng Web Audio API — âm thanh tự tạo, không lo bản quyền
- Nguồn câu hỏi: câu hỏi tự soạn dựa trên PDF tóm tắt bài giảng 「Ôn tập giữa kỳ」 (Chương 1·2·4)

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 🎮 Chiến lược ứng dụng AI tạo sinh — Mô phỏng ôn thi giữa kỳ

Trò chơi pixel art ôn tập phạm vi thi giữa kỳ của giáo trình 「Chiến lược ứng dụng AI tạo sinh」 (chương 1, 2, 4).
**Mô phỏng đề thi thử 50 câu**. Chạy trực tiếp trên trình duyệt.

> ▶ **Chơi ngay**: `https://<사용자명>.github.io/<저장소명>/`
> (Sau khi triển khai, hãy thay đường dẫn trên bằng địa chỉ thực tế.)

![Màn hình tiêu đề](screenshot.png)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở trực tiếp bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Đặc điểm

- **4 chế độ** — Toàn bộ 50 câu (phối tỉ lệ theo chương: trắc nghiệm 24 · điền đáp án ngắn 16 · Đúng/Sai 10) + 25 câu theo từng chương × 3
- **Loại câu hỏi** — Trắc nghiệm · Đúng/Sai · Điền đáp án ngắn (tự chấm sau khi xem đáp án mẫu)
- ⏱ **Bộ hẹn giờ** — Trắc nghiệm 30 giây · Đúng/Sai 20 giây · Điền đáp án ngắn 45 giây, tiếng tích 5 giây cuối, quá giờ tự động tính là sai (có thể tắt bằng công tắc)
- 🔊 **Hiệu ứng âm chiptune** — Giai điệu đúng · sai · chuỗi 3 câu liên tiếp · hết giờ · kết quả (tổng hợp bằng Web Audio API, không có tệp nhạc bên ngoài)
- 😍 **Biểu cảm nhân vật theo điểm, 6 cấp** — 90↑ Vui sướng / 80↑ Đắc ý / 70↑ Quyết tâm / 60↑ Kinh ngạc / 40↑ Buồn ngủ / Dưới đó là Khóc nức nở
- Mỗi lần chạy **bộ câu hỏi ngẫu nhiên mới + xáo trộn lựa chọn**, mỗi câu có **giải thích + chỉ dẫn vị trí trong PDF ôn tập**
- Màn hình kết quả có **biểu đồ cột tỉ lệ đúng theo chương + chế độ xem lại các câu sai**, hỗ trợ thao tác bàn phím (1~4, O/X, Enter)

## 🗂 Cấu trúc kho lưu trữ

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Cách triển khai trên GitHub Pages

### Cách A — Chỉ nhấp chuột trên web (khuyến nghị)

1. Đăng nhập GitHub → nhấn **+** ở góc trên bên phải → **New repository**
2. Nhập tên kho (ví dụ: `midterm-sim`) → chọn **Public** → **Create repository**
3. Nhấn vào liên kết **"uploading an existing file"** trên trang kho
4. **Kéo thả tất cả** `index.html`, `README.md`, `.nojekyll`, thư mục `pdfs/` (cả thư mục), `screenshot.png` trong thư mục này → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. Sau 1~2 phút, khi `https://<사용자명>.github.io/<저장소명>/` mở được là hoàn tất 🎉

### Cách B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 Nếu đặt tên repository là `<사용자명>.github.io`, trang sẽ chạy ngay ở thư mục gốc (`/`) của địa chỉ.

## 📄 PDF đề thi thử (câu hỏi → đáp án → giải thích + chỉ dẫn vị trí trong PDF ôn tập)

| Chương | Cấu trúc câu hỏi | Tệp |
|---|---|---|
| Chương 1. Khái niệm và nguyên lý hoạt động của AI tạo sinh | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chương 2. Hiểu biết và khái niệm về kỹ thuật prompt | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chương 4. Ứng dụng prompt dành cho sinh viên đại học | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Ghi chú kỹ thuật

- **Một tệp duy nhất** viết bằng HTML/CSS/JS thuần — không cần build hay cài đặt, chạy trên mọi dịch vụ lưu trữ tĩnh
- Phông chữ pixel: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / Ảnh nhân vật·nền: nhúng base64
- Âm thanh: tổng hợp dao động bằng Web Audio API — âm thanh tự tạo, không lo bản quyền
- Nguồn câu hỏi: câu hỏi tự soạn dựa trên PDF tóm tắt bài giảng 「Ôn tập giữa kỳ」 (Chương 1·2·4)

---

<a id="en"></a>

# 🎮 Strategies for Using Generative AI — Midterm Simulation

A pixel-art game for reviewing the midterm scope (Chapters 1, 2, and 4) of "Strategies for Using Generative AI"
It is a **50-question mock exam simulation**. It runs directly in the browser.

> ▶ **Chơi ngay**: `https://<사용자명>.github.io/<저장소명>/`
> (After deployment, replace the link above with the actual address.)

![Title screen](screenshot.png)

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. The chosen language is remembered in the browser.
- Auto switch: when first visiting the Korean page, if the browser language is a supported one, it switches to that language edition. If you enter through a translated address, it opens as is.
- Append `?lang=en` style to the address to open directly in that language.
- Language edition files are of the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View directly |
|---|---|---|
| 한국어 | `index.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View directly](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open now](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Features

- **4 modes** — Full 50 questions (chapter-ratio mix: 24 multiple choice · 16 short answer · 10 true/false) + 25 questions × 3 per chapter
- **Question types** — Multiple choice · True/False · Short answer (self-grade against the sample answer)
- ⏱ **Timer** — Multiple choice 30s · True/False 20s · Short answer 45s, tick sound in the last 5 seconds, auto-marked wrong on timeout (can be turned off)
- 🔊 **Chiptune sound effects** — Melodies for correct, wrong, 3-in-a-row streak, time up, and results (synthesized with the Web Audio API, no external audio files)
- 😍 **Character expressions by score, 6 tiers** — 90+ ecstatic / 80+ smug / 70+ determined / 60+ shocked / 40+ sleepy / below that, in tears
- Every run gets a **new random set and shuffled choices**, with an **explanation and review PDF location** for each question
- Results screen shows **per-chapter accuracy bars and a wrong-answer review mode**, with keyboard controls (1–4, O/X, Enter)

## 🗂 Repository structure

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 How to deploy on GitHub Pages

### Method A — Click-only on the web (recommended)

1. Log in to GitHub → top right **+** → **New repository**
2. Enter a repository name (e.g. `midterm-sim`) → select **Public** → **Create repository**
3. Click the **"uploading an existing file"** link on the repository page
4. **Drag all of** `index.html`, `README.md`, `.nojekyll`, `pdfs/` (whole folder), and `screenshot.png` from this folder → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. Sau 1~2 phút, khi `https://<사용자명>.github.io/<저장소명>/` mở được là hoàn tất 🎉

### Method B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 Nếu đặt tên repository là `<사용자명>.github.io`, trang sẽ chạy ngay ở thư mục gốc (`/`) của địa chỉ.

## 📄 Mock exam PDF (questions → answers → explanations + review PDF locations)

| Chapter | Question mix | Files |
|---|---|---|
| Chapter 1: Concepts and Operating Principles of Generative AI | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chapter 2: Understanding and Concepts of Prompt Engineering | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chapter 4: Prompt Use for University Students | Multiple choice 12 · True/False 5 · Short answer 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Technical notes

- A **single file** of plain HTML/CSS/JS — no build or install, runs on any static host
- Pixel font: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / Character and background images: embedded as base64
- Sound effects: Web Audio API oscillator synthesis — self-generated sounds with no copyright concerns
- Question source: Original questions based on the summary PDF of the lecture "Midterm Review" (Chapters 1, 2, and 4)

---

<a id="zh"></a>

# 🎮 生成式 AI 的应用策略——期中模拟

用像素风游戏复习《生成式 AI 的应用策略》期中范围（第 1、2、4 章）的
**50 题模拟考**，可直接在浏览器中运行。

> ▶ **Chơi ngay**: `https://<사용자명>.github.io/<저장소명>/`
> （部署后请将上方链接替换为实际地址）

![标题画面](screenshot.png)

## 语言

本系列可以阅读韩语原版以及 6 种外语版本。

- 选择方法：可在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持语言，将自动切换到该语言版本。若通过译文版地址进入，则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特色

- **4种模式** — 全部50题（按章节比例组合：选择题24 · 简答题16 · 判断题10）+ 每章25题 × 3
- **题型** — 选择题 · 判断题 · 简答题（查看示例答案后自行评分）
- ⏱ **计时器** — 选择题30秒 · 判断题20秒 · 简答题45秒，最后5秒滴答提示，超时自动判为错误（可用开关关闭）
- 🔊 **8位风格音效** — 正确·错误·3连击·时间到·结果旋律（Web Audio API合成，无外部音频文件）
- 😍 **按分数切换的角色表情6阶段** — 90↑ 欢呼 / 80↑ 得意 / 70↑ 坚定 / 60↑ 惊愕 / 40↑ 困倦 / 以下 哭泣
- 每次运行都会**重新随机组卷并打乱选项**，每题附**解析 + 复习PDF位置标注**
- 结果页面提供**各章正确率柱状图 + 错题复习模式**，支持键盘操作（1~4、O/X、Enter）

## 🗂 仓库结构

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages 部署方法

### 方法A — 网页点击即可完成（推荐）

1. 登录 GitHub → 右上角 **+** → **New repository**
2. 输入仓库名（例如 `midterm-sim`）→ 选择 **Public** → **Create repository**
3. 点击仓库页面中的 **"uploading an existing file"** 链接
4. 将本文件夹中的 `index.html`、`README.md`、`.nojekyll`、整个 `pdfs/` 文件夹、`screenshot.png` **全部拖入** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. Sau 1~2 phút, khi `https://<사용자명>.github.io/<저장소명>/` mở được là hoàn tất 🎉

### 方法B — git 命令行

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 Nếu đặt tên repository là `<사용자명>.github.io`, trang sẽ chạy ngay ở thư mục gốc (`/`) của địa chỉ.

## 📄 模拟试卷PDF（题目 → 答案 → 解析 + 复习PDF位置标注）

| 章节 | 题目构成 | 文件 |
|---|---|---|
| 第 1 章 生成式 AI 的概念与运作原理 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第 2 章 提示工程的理解与概念 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第 4 章 面向大学生的提示应用 | 选择题 12 · 判断题 5 · 简答题 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技术说明

- 纯 HTML/CSS/JS **单文件** — 无需构建或安装，可在任何静态托管环境中运行
- 像素字体：[Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN） / 角色·背景图片：内嵌 base64
- 音效：Web Audio API 振荡器合成 — 原创生成音，无版权顾虑
- 题目来源：基于课程「期中复习」摘要PDF（第1·2·4章）自制题目

---

<a id="ja"></a>

# 🎮 生成AIの活用戦略 — 中間試験シミュレーション

「生成AIの活用戦略」の中間試験範囲（第1・2・4章）をドット絵のゲームで復習する
**50問の模試シミュレーション**です。ブラウザですぐに実行できます。

> ▶ **Chơi ngay**: `https://<사용자명>.github.io/<저장소명>/`
> （デプロイ後、上のリンクを実際のアドレスに置き換えてください）

![タイトル画面](screenshot.png)

## 言語

このシリーズは、韓国語の原本と6つの外国語版で見ることができます。

- 選び方: 画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版に移動します。翻訳版のアドレスから入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐに開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ 特徴

- **4つのモード** — 全体50問（章ごとの配分：択一式24・記述式16・○×10）＋ 章ごと25問 × 3
- **問題形式** — 択一式・○×・記述式（模範解答を確認して自己採点）
- ⏱ **タイマー** — 択一式30秒・○×20秒・記述式45秒、残り5秒でティック音、時間切れは自動で不正解（トグルでOFF可能）
- 🔊 **チップチューン効果音** — 正解・不正解・3連続ストリーク・タイムアップ・結果のメロディ（Web Audio API合成、外部音源ファイルなし）
- 😍 **スコア別キャラクター表情6段階** — 90↑ 歓喜 / 80↑ 得意げ / 70↑ 決意 / 60↑ 驚愕 / 40↑ 眠気 / それ未満は号泣
- 実行のたびに**新しいランダム構成＋選択肢シャッフル**、問題ごとに**解説＋レビューPDFの位置表示**
- 結果画面に**章別正答率バー＋不正解問題のレビューモード**、キーボード操作対応（1〜4、O/X、Enter）

## 🗂 リポジトリ構成

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pagesへのデプロイ方法

### 方法A — Webでクリックだけ（おすすめ）

1. GitHubにログイン → 右上の **+** → **New repository**
2. リポジトリ名を入力（例: `midterm-sim`）→ **Public** を選択 → **Create repository**
3. リポジトリ画面の **"uploading an existing file"** リンクをクリック
4. このフォルダの `index.html`、`README.md`、`.nojekyll`、`pdfs/`（フォルダごと）、`screenshot.png` を**すべてドラッグ** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. Sau 1~2 phút, khi `https://<사용자명>.github.io/<저장소명>/` mở được là hoàn tất 🎉

### 方法B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 Nếu đặt tên repository là `<사용자명>.github.io`, trang sẽ chạy ngay ở thư mục gốc (`/`) của địa chỉ.

## 📄 模擬試験PDF（問題 → 正解 → 解説＋レビューPDFの位置表示）

| 章 | 問題構成 | ファイル |
|---|---|---|
| 第1章 生成AIの概念と作動原理 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 第2章 プロンプトエンジニアリングの理解と概念 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 第4章 大学生のためのプロンプト活用 | 択一式12・○×5・記述式8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 技術ノート

- 純粋なHTML/CSS/JSの**単一ファイル** — ビルドやインストール不要、どの静的ホスティングでも動作
- ピクセルフォント: [Galmuri](https://github.com/quiple/galmuri)（jsDelivr CDN）／キャラクター・背景画像: base64埋め込み
- 効果音: Web Audio APIのオシレーター合成 — 著作権の心配がない自作音
- 問題の出典: 講義「中間試験レビュー」の要約PDF（1・2・4章）に基づく自作問題

---

<a id="uz"></a>

# 🎮 Generativ AI dan foydalanish strategiyasi — oraliq imtihon simulyatsiyasi

«Generativ AI dan foydalanish strategiyasi» oraliq imtihon materiali (1, 2 va 4-boblar) ni piksel-art oʻyin shaklida takrorlash
**50 savollik sinov simulyatsiyasi**. Brauzerda bevosita ishlaydi.

> ▶ **Chơi ngay**: `https://<사용자명>.github.io/<저장소명>/`
> (Joylashtirgandan keyin yuqoridagi havolani haqiqiy manzil bilan almashtiring)

![Sarlavha ekrani](screenshot.png)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrilishi mumkin.

- Tanlash usuli: sahifa yuqorisidagi 🌐 til tanlash ro'yxati yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys tilidagi sahifaga birinchi kirganingizda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tildagi variantga o'tadi. Tarjima manzili orqali kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shilsa, o'sha tilda to'g'ridan-to'g'ri ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Darhol ko'rish](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Xususiyatlar

- **4 xil rejim** — jami 50 ta savol (bob nisbati bo'yicha aralash: test 24 · qisqa javob 16 · to'g'ri/noto'g'ri 10) + har bob bo'yicha 25 ta savol × 3
- **Savol turlari** — test · to'g'ri/noto'g'ri · qisqa javob (namunaviy javobni ko'rib, o'zingiz baholaysiz)
- ⏱ **Taymer** — test 30 soniya · to'g'ri/noto'g'ri 20 soniya · qisqa javob 45 soniya; oxirgi 5 soniyada tik ovozi, vaqt tugasa avtomatik noto'g'ri deb hisoblanadi (almashtirgich bilan o'chirish mumkin)
- 🔊 **Chiptyun effektlari** — to'g'ri/noto'g'ri javob, 3 ketma-ket to'g'ri, vaqt tugashi va natija kuylari (Web Audio API bilan sintez, tashqi audio fayl yo'q)
- 😍 **Ballga qarab qahramon ifodasi, 6 bosqich** — 90+ quvonch / 80+ g'alaba / 70+ qat'iyat / 60+ hayrat / 40+ uyquchanlik / undan past: yig'lash
- Har bir ishga tushirishda **yangi tasodifiy tuzilma + variantlar aralashtiriladi**, har bir savolda **izoh + sharh PDF joylashuvi** ko'rsatiladi
- Natija ekranida **bob bo'yicha to'g'ri javoblar foizi grafigi + noto'g'ri savollarni qayta ko'rish rejimi**, klaviatura bilan boshqarish (1~4, O/X, Enter)

## 🗂 Omborning tuzilishi

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 GitHub Pages'ga joylash usuli

### A usul — faqat veb orqali, bosish bilan (tavsiya etiladi)

1. GitHub'ga kiring → o'ng yuqori burchakdagi **+** → **New repository**
2. Ombor nomini kiriting (masalan: `midterm-sim`) → **Public** ni tanlang → **Create repository**
3. Ombor sahifasida **"uploading an existing file"** havolasini bosing
4. Bu papkadagi `index.html`, `README.md`, `.nojekyll`, `pdfs/` (butunlay), `screenshot.png` fayllarini **hammasini sudrab olib keling** → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. Sau 1~2 phút, khi `https://<사용자명>.github.io/<저장소명>/` mở được là hoàn tất 🎉

### B usul — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 Nếu đặt tên repository là `<사용자명>.github.io`, trang sẽ chạy ngay ở thư mục gốc (`/`) của địa chỉ.

## 📄 Sinov PDF (savol → javob → izoh + sharh PDF joylashuvi)

| Bob | Savollar tarkibi | Fayllar |
|---|---|---|
| 1-bob. Generativ AI tushunchasi va ishlash prinsipi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| 2-bob. Prompt muhandisligini tushunish va tushunchasi | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| 4-bob. Talabalar uchun prompt'dan foydalanish | Test 12 · To'g'ri/noto'g'ri 5 · Qisqa javob 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Texnik eslatmalar

- Sof HTML/CSS/JS **bitta fayl** — qurish yoki o'rnatish talab qilinmaydi, statik hosting'ning istalgan joyida ishlaydi
- Piksel shrift: [Galmuri](https://github.com/quiple/galmuri) (jsDelivr CDN) / qahramon va fon rasmlari: base64 ichiga joylangan
- Ovozli effektlar: Web Audio API oscillator sintezi — mualliflik huquqi muammosiz, o'zimiz yaratgan ovozlar
- Savollar manbasi: dars «O'rta muddatli nazorat sharhi» xulosa PDF (1, 2, 4-boblar) asosida o'zimiz tuzilgan savollar

---

<a id="ru"></a>

# 🎮 Стратегия использования генеративного ИИ — симуляция промежуточного экзамена

Пиксельная игра для повторения главы 1–2 и 4 «Стратегии использования генеративного ИИ».
**Симуляция пробного экзамена на 50 вопросов**. Запускается прямо в браузере.

> ▶ **Chơi ngay**: `https://<사용자명>.github.io/<저장소명>/`
> (После публикации замените ссылку выше на реальный адрес.)

![Титульный экран](screenshot.png)

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоперевод: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы уже открыли переводную версию по ссылке, она открывается без изменений.
- Добавьте в конец адреса `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть сразу](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Особенности

- **4 режима** — полный тест из 50 вопросов (смешанный по главам: 24 с выбором · 16 короткого ответа · 10 верно/неверно) + по 25 вопросов на каждую главу × 3
- **Типы вопросов** — с выбором · верно/неверно · короткий ответ (сверка с примерным ответом, самопроверка)
- ⏱ **Таймер** — выбор 30 с · верно/неверно 20 с · короткий ответ 45 с, тиканье за последние 5 с, автоматический неверный ответ по истечении времени (можно выключить переключателем)
- 🔊 **Чиптюн-звуки** — мелодии для верного и неверного ответа, серии из 3 верных, окончания времени и результата (синтез Web Audio API, без внешних аудиофайлов)
- 😍 **6 выражений персонажа по баллам** — 90+ восторг / 80+ торжество / 70+ решимость / 60+ изумление / 40+ сонливость / ниже — слёзы
- При каждом запуске **новый случайный состав и перемешанные варианты**, у каждого вопроса **пояснение + указание места в PDF с обзором**
- На экране результатов **полоса правильных ответов по главам и режим повтора неверных вопросов**, поддержка клавиатуры (1–4, O/X, Enter)

## 🗂 Состав репозитория

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Как развернуть на GitHub Pages

### Способ A — полностью в браузере, кликами (рекомендуется)

1. Войдите в GitHub → в правом верхнем углу нажмите **+** → **New repository**
2. Введите имя репозитория (например, `midterm-sim`) → выберите **Public** → **Create repository**
3. На странице репозитория нажмите ссылку **"uploading an existing file"**
4. **Перетащите все** из этой папки: `index.html`, `README.md`, `.nojekyll`, папку `pdfs/` (целиком) и `screenshot.png` → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. Sau 1~2 phút, khi `https://<사용자명>.github.io/<저장소명>/` mở được là hoàn tất 🎉

### Способ B — через git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 Nếu đặt tên repository là `<사용자명>.github.io`, trang sẽ chạy ngay ở thư mục gốc (`/`) của địa chỉ.

## 📄 PDF пробного экзамена (вопросы → ответы → пояснения + указание места в PDF с обзором)

| Глава | Состав вопросов | Файлы |
|---|---|---|
| Глава 1. Понятие и принципы работы генеративного ИИ | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Глава 2. Понимание и концепции промпт-инжиниринга | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Глава 4. Использование промптов для студентов | С выбором 12 · верно/неверно 5 · короткий ответ 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Технические заметки

- **Один файл** на чистом HTML/CSS/JS — без сборки и установки, работает на любом статическом хостинге
- Пиксельный шрифт: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / изображения персонажей и фон: встроены в base64
- Звуки: синтез осцилляторами Web Audio API — собственные звуки без проблем с авторскими правами
- Источник вопросов: собственные вопросы на основе сводного PDF лекции «Обзор к промежуточному экзамену» (главы 1, 2, 4)

---

<a id="vi"></a>

# 🎮 Chiến lược ứng dụng AI tạo sinh — Mô phỏng ôn thi giữa kỳ

Trò chơi pixel art ôn tập phạm vi thi giữa kỳ của giáo trình 「Chiến lược ứng dụng AI tạo sinh」 (chương 1, 2, 4).
**Mô phỏng đề thi thử 50 câu**. Chạy trực tiếp trên trình duyệt.

> ▶ **Chơi ngay**: `https://<사용자명>.github.io/<저장소명>/`
> (Sau khi triển khai, hãy thay đường dẫn trên bằng địa chỉ thực tế.)

![Màn hình tiêu đề](screenshot.png)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở trực tiếp bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Gen_AI_Hannam_univ/index.vi.html) |
<!-- /i18n:langtable -->

## ✨ Đặc điểm

- **4 chế độ** — Toàn bộ 50 câu (phối tỉ lệ theo chương: trắc nghiệm 24 · điền đáp án ngắn 16 · Đúng/Sai 10) + 25 câu theo từng chương × 3
- **Loại câu hỏi** — Trắc nghiệm · Đúng/Sai · Điền đáp án ngắn (tự chấm sau khi xem đáp án mẫu)
- ⏱ **Bộ hẹn giờ** — Trắc nghiệm 30 giây · Đúng/Sai 20 giây · Điền đáp án ngắn 45 giây, tiếng tích 5 giây cuối, quá giờ tự động tính là sai (có thể tắt bằng công tắc)
- 🔊 **Hiệu ứng âm chiptune** — Giai điệu đúng · sai · chuỗi 3 câu liên tiếp · hết giờ · kết quả (tổng hợp bằng Web Audio API, không có tệp nhạc bên ngoài)
- 😍 **Biểu cảm nhân vật theo điểm, 6 cấp** — 90↑ Vui sướng / 80↑ Đắc ý / 70↑ Quyết tâm / 60↑ Kinh ngạc / 40↑ Buồn ngủ / Dưới đó là Khóc nức nở
- Mỗi lần chạy **bộ câu hỏi ngẫu nhiên mới + xáo trộn lựa chọn**, mỗi câu có **giải thích + chỉ dẫn vị trí trong PDF ôn tập**
- Màn hình kết quả có **biểu đồ cột tỉ lệ đúng theo chương + chế độ xem lại các câu sai**, hỗ trợ thao tác bàn phím (1~4, O/X, Enter)

## 🗂 Cấu trúc kho lưu trữ

```
index.html    ← 시뮬레이션 본체 (단일 파일 — 이미지·음향 전부 내장)
pdfs/         ← 챕터별 모의고사 PDF 3종
.nojekyll     ← GitHub Pages Jekyll 처리 비활성화
screenshot.png / README.md
```

## 🚀 Cách triển khai trên GitHub Pages

### Cách A — Chỉ nhấp chuột trên web (khuyến nghị)

1. Đăng nhập GitHub → nhấn **+** ở góc trên bên phải → **New repository**
2. Nhập tên kho (ví dụ: `midterm-sim`) → chọn **Public** → **Create repository**
3. Nhấn vào liên kết **"uploading an existing file"** trên trang kho
4. **Kéo thả tất cả** `index.html`, `README.md`, `.nojekyll`, thư mục `pdfs/` (cả thư mục), `screenshot.png` trong thư mục này → **Commit changes**
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
6. Sau 1~2 phút, khi `https://<사용자명>.github.io/<저장소명>/` mở được là hoàn tất 🎉

### Cách B — git CLI

```bash
git init
git add .
git commit -m "중간고사 시뮬레이션 v2 (타이머·효과음)"
git branch -M main
git remote add origin https://github.com/<사용자명>/<저장소명>.git
git push -u origin main
# 이후 웹에서 Settings → Pages → main /(root) 선택
```

> 💡 Nếu đặt tên repository là `<사용자명>.github.io`, trang sẽ chạy ngay ở thư mục gốc (`/`) của địa chỉ.

## 📄 PDF đề thi thử (câu hỏi → đáp án → giải thích + chỉ dẫn vị trí trong PDF ôn tập)

| Chương | Cấu trúc câu hỏi | Tệp |
|---|---|---|
| Chương 1. Khái niệm và nguyên lý hoạt động của AI tạo sinh | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch1.pdf](pdfs/mock-exam-ch1.pdf) |
| Chương 2. Hiểu biết và khái niệm về kỹ thuật prompt | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch2.pdf](pdfs/mock-exam-ch2.pdf) |
| Chương 4. Ứng dụng prompt dành cho sinh viên đại học | Trắc nghiệm 12 · Đúng/Sai 5 · Điền đáp án ngắn 8 | [pdfs/mock-exam-ch4.pdf](pdfs/mock-exam-ch4.pdf) |

## 🛠 Ghi chú kỹ thuật

- **Một tệp duy nhất** viết bằng HTML/CSS/JS thuần — không cần build hay cài đặt, chạy trên mọi dịch vụ lưu trữ tĩnh
- Phông chữ pixel: [Galmuri](https://github.com/quiple/galmuri) (CDN jsDelivr) / Ảnh nhân vật·nền: nhúng base64
- Âm thanh: tổng hợp dao động bằng Web Audio API — âm thanh tự tạo, không lo bản quyền
- Nguồn câu hỏi: câu hỏi tự soạn dựa trên PDF tóm tắt bài giảng 「Ôn tập giữa kỳ」 (Chương 1·2·4)
