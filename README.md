---
layout: default
---

# gr-tools

A collection of utility tools by GoodRelax designed to enhance development workflows and text processing efficiency.

## ⚡ Quick Access

[🌐 gr-url-endeco](./gr-url-endeco/)&nbsp;&nbsp;  
[🗺️ grtm2cd](./grtm2cd/)&nbsp;&nbsp;  
[🖼️ gr-svg-extractor](./gr-svg-extractor/)&nbsp;&nbsp;  
[📂 js_renamer](./js_renamer/)&nbsp;&nbsp;  
[📂 cat_files](./cat_files/)&nbsp;&nbsp;  
[🚀 StrictDocStarter](./StrictDocStarter/)&nbsp;&nbsp;  
[📐 drawio-uml](./drawio-uml/)&nbsp;&nbsp;  
[⚖️ claim-chart](./claim-chart/)&nbsp;&nbsp;  
[🌌 gr-hyperspace](./gr-hyperspace/)&nbsp;&nbsp;  
[🎨 diagram-design-md](./diagram-design-md/)&nbsp;&nbsp;

<br>

---

## Description

### [🌐 gr-url-endeco](./gr-url-endeco/)

#### Overview

**Secure Browser-Based URL Encoder/Decoder**
A privacy-focused HTML tool that runs entirely on the client side. No data is sent to external servers, making it safe for handling sensitive strings.

#### Platform / Requirements

- Web Browser (Chrome, Edge, Firefox, Safari, etc.)

#### Details

[Go to gr-url-endeco >](./gr-url-endeco/)

<br>

### [🗺️ grtm2cd](./grtm2cd/)

#### Overview

**Treasure Map to Cat and Dog — Steganographic File Splitter**
A zero-server, single-page web tool that hides any binary file (the "Treasure Map")  
inside two ordinary PNG images (Cat and Dog) using AES-256-GCM encryption and LSB embedding.  
Neither image alone can recover the payload.

#### Platform / Requirements

- Web Browser (Chrome 90+, Firefox 88+, Safari 16.4+)

#### Details

[Go to grtm2cd >](./grtm2cd/)

<br>

### [🖼️ gr-svg-extractor](./gr-svg-extractor/)

#### Overview

**PowerPoint to SVG Extractor**
A lightweight, single-file web tool that extracts clean, formatted SVGs directly from clipboard data (copied shapes from PowerPoint/Excel). Includes dark mode automation.

#### Platform / Requirements

- Web Browser (Chrome / Edge recommended)

#### Details

[Go to gr-svg-extractor >](./gr-svg-extractor/)

<br>

### [📂 js_renamer](./js_renamer/)

#### Overview

**[Alpha] Safe JavaScript Renamer for HTML**
An AST-based utility to safely rename JavaScript identifiers (variables, functions) embedded within HTML files without breaking scope or logic.

#### Platform / Requirements

- Windows (Batch)
- **Node.js (v18 or higher)**

#### Details

[Go to js_renamer >](./js_renamer/)

<br>

### [📂 cat_files](./cat_files/)

#### Overview

**File Concatenator for LLM Context**
A CLI tool that merges multiple source code or log files into a single document with metadata tags.

#### Platform / Requirements

- Windows (Batch)
- _(Optional: PowerShell for UTF-8/LF normalization)_

#### Details

[Go to cat_files >](./cat_files/)

<br>

### [🚀 StrictDocStarter](./StrictDocStarter/)

#### Overview

**StrictDoc Development Environment Starter Kit**
A one-click installer that sets up a clean Windows 11 PC with the full StrictDoc + Claude Code development environment in under 30 minutes. Installs Git, Python, GitHub CLI, StrictDoc, VS Code + the Claude Code extension, plus optional tools (Obsidian, Windows Terminal, PowerShell 7, ripgrep, jq). Includes UAC self-elevation, Mark-of-the-Web handling, idempotent re-runs, two-stage install verification, and a built-in 5-scenario test suite.

#### Platform / Requirements

- Windows 11 + winget (built-in)
- Administrator privileges (UAC self-elevation)
- Internet connection (for winget / pip / git downloads)

#### Details

[Go to StrictDocStarter >](./StrictDocStarter/)

<br>

### [📐 drawio-uml](./drawio-uml/)

#### Overview

**Clean UML Diagrams in draw.io — Claude Code skill + generator**
Generates publication-quality UML / node-link diagrams (class, state machine, use-case, component, activity, package, ER) as native draw.io files. Layout is computed automatically by Graphviz dot — node positions AND orthogonal edge routes — so lines never overlap or cut through boxes. Use it as a Claude Code skill, or run the Python generator standalone.

#### Platform / Requirements

- Graphviz (dot), draw.io desktop, Python 3.10+
- Cross-platform (Windows / macOS / Linux)

#### Details

[Go to drawio-uml >](./drawio-uml/)

<br>

### [⚖️ claim-chart](./claim-chart/)

#### Overview

**Interactive Patent Claim Charts — Claude Code skill + builder**
Splits each patent claim into an AND / OR / NOT tree without changing a single character, so you can mark every condition True / False / TBD against your product and see the verdict of every claim at a glance. An AI agent can add provisional answers with verbatim evidence from your specification, and a machine translation can sit beside the original. One offline HTML file that saves itself with your marks; JSON export / import for AI tools. Not legal advice.

#### Platform / Requirements

- Python 3.9+ (standard library only) to build; any modern browser to view
- Cross-platform (Windows / macOS / Linux)

#### Details

[Go to claim-chart >](./claim-chart/)

<br>

### [🌌 gr-hyperspace](./gr-hyperspace/)

#### Overview

**Travel Up to 12 Dimensions, One Axis at a Time**
A single HTML page that projects spaces of up to 12 dimensions onto the screen. Each of the keys QWER / ASDF / ZXCV stands for one axis: hold one and move the mouse or trackball to swing that axis into view, hold two to turn their plane. Built-in spaces include the six regular 4D polytopes, E8 on its Coxeter plane, a Klein bottle, complex curves, a string-theory Calabi-Yau slice, spacetime with Lorentz boosts and qubit states as the Hopf fibration. Load your own vectors (word embeddings, a glossary) from JSON; longer vectors are reduced with PCA in the page.

#### Platform / Requirements

- Web Browser (Chrome, Edge, Firefox, Safari); touch screens supported
- Optional: Python 3 + numpy to turn a glossary into points

#### Details

[Go to gr-hyperspace >](./gr-hyperspace/)

<br>

### [🎨 diagram-design-md](./diagram-design-md/)

#### Overview

**Polished Diagrams Inside One Markdown File — Claude Code Skill**
Packages diagrams drawn by the diagram-design skill into a single `.md`: the polished SVG embedded as a data URI, an optional hidden Mermaid fallback that GitHub draws in the same place, and a hidden drawing spec that keeps the figure editable. Can also write a standalone `.svg` with the spec in its metadata.

#### Platform / Requirements

- Claude Code with the diagram-design skill installed
- Python 3.9+ (standard library only)

#### Details

[Go to diagram-design-md >](./diagram-design-md/)

## <br>

## Japanese Description

開発作業やテキスト処理を効率化するための、GoodRelax作のユーティリティツールセットです。

### [🌐 gr-url-endeco](./gr-url-endeco/)

#### 概要

**セキュアなURLエンコーダー/デコーダー**
完全クライアントサイド（ブラウザのみ）で動作するHTMLツールです。外部サーバーにデータを送信しないため、機密情報の取り扱いにも適しています。

#### 動作環境 / 必須要件

- Webブラウザ (Chrome, Edge, Firefox, Safari 等)

#### 詳細

[gr-url-endeco のフォルダへ >](./gr-url-endeco/)

<br>

### [🗺️ grtm2cd](./grtm2cd/)

#### 概要

**宝の地図をネコとイヌに — ステガノグラフィ分割ツール**
任意のバイナリファイル（宝の地図）を2枚のPNG画像（ネコとイヌ）にAES-256-GCM暗号化＋LSB埋め込みで隠すWebツールです。  
サーバー通信なし、ブラウザだけで完結します。1枚の画像だけではデータを復元できません。

#### 動作環境 / 必須要件

- Webブラウザ (Chrome 90+, Firefox 88+, Safari 16.4+)

#### 詳細

[grtm2cd のフォルダへ >](./grtm2cd/)

<br>

### [🖼️ gr-svg-extractor](./gr-svg-extractor/)

#### 概要

**PowerPoint用 SVG抽出ツール**
PowerPointやExcelでコピーした図形データを、きれいなSVGコードとして抽出する単一ファイルのWebツールです。ダークモード用SVGも作成可能です。

#### 動作環境 / 必須要件

- Webブラウザ (Chrome / Edge 推奨)

#### 詳細

[gr-svg-extractor のフォルダへ >](./gr-svg-extractor/)

<br>

### [📂 js_renamer](./js_renamer/)

#### 概要

**[Alpha] HTML内JavaScriptリネームツール**
HTMLファイル内に埋め込まれたJavaScriptの変数や関数名を、AST（抽象構文木）解析を用いて安全に置換します。単純置換によるコード破壊を防ぎます。

#### 動作環境 / 必須要件

- Windows (バッチファイル)
- **Node.js (v18 以上)**

#### 詳細

[js_renamer のフォルダへ >](./js_renamer/)

<br>

### [📂 cat_files](./cat_files/)

#### 概要

**ファイル結合ツール**
指定したディレクトリ内のソースコードやログを、ファイルパスのメタデータ付きで1つのテキストファイルに結合します。

#### 動作環境 / 必須要件

- Windows (バッチファイル)
- _(オプション: UTF-8/LF変換を利用する場合はPowerShellが必要)_

#### 詳細

[cat_files のフォルダへ >](./cat_files/)

<br>

### [🚀 StrictDocStarter](./StrictDocStarter/)

#### 概要

**StrictDoc 開発環境スターターキット**
クリーンな Windows 11 PC に、 StrictDoc + Claude Code の開発環境を 30 分以内に一発セットアップするツール。 Git / Python / GitHub CLI / StrictDoc / VS Code + Claude Code 拡張、 + 任意ツール (Obsidian / Windows Terminal / PowerShell 7 / ripgrep / jq) を winget / pip で自動導入します。 UAC 自昇格、 Mark-of-the-Web 対策、 冪等な再実行、 二段防御 install 検証、 5 シナリオ自動テスト同梱。

#### 動作環境 / 必須要件

- Windows 11 + winget (標準搭載)
- 管理者権限 (UAC で自己昇格)
- インターネット接続 (winget / pip / git ダウンロード用)

#### 詳細

[StrictDocStarter のフォルダへ >](./StrictDocStarter/)

<br>

### [📐 drawio-uml](./drawio-uml/)

#### 概要

**draw.io で綺麗な UML 図を — Claude Code スキル + ジェネレータ**
クラス図・状態機械・ユースケース・コンポーネント・アクティビティ・パッケージ・ER 等を、ネイティブ draw.io 図形で生成します。配置（座標と直交エッジ経路）は Graphviz dot が自動計算するので、線の被りや箱の貫通が起きません。Claude Code スキルとして、または Python ジェネレータ単体で利用できます。

#### 動作環境 / 必須要件

- Graphviz (dot)、draw.io desktop、Python 3.10+
- クロスプラットフォーム (Windows / macOS / Linux)

#### 詳細

[drawio-uml のフォルダへ >](./drawio-uml/)

<br>

### [⚖️ claim-chart](./claim-chart/)

#### 概要

**特許のクレームチャートを対話で — Claude Code スキル + ビルダー**
特許の請求項を 1 字も変えずに AND / OR / NOT の木に分け、構成要件ごとに True / False / TBD を付けると、請求項ごとの判定が一目で分かります。AI に仕様書の抜き書きを根拠とした仮判定を付けさせたり、原文の横に機械訳を添えたりできます。チェックを入れたまま保存できる、オフラインで動く 1 つの HTML と、AI 向けの JSON の書き出し・読み込み。法律上の意見ではありません。

#### 動作環境 / 必須要件

- 作るとき: Python 3.9 以上（標準ライブラリのみ）／見るとき: 一般的なブラウザ
- クロスプラットフォーム (Windows / macOS / Linux)

#### 詳細

[claim-chart のフォルダへ >](./claim-chart/)

<br>

### [🌌 gr-hyperspace](./gr-hyperspace/)

#### 概要

**12 次元までの空間を、軸を 1 本ずつ回して旅する**
12 次元までの空間を画面に映す、1 つの HTML ページです。キーボードの QWER / ASDF / ZXCV が 1 本ずつの軸にあたり、キーを押しながらマウスやトラックボールを動かすと、その軸が画面へ回り込んできます。2 つ押すと、その 2 軸の平面で回ります。4 次元の正多胞体 6 種類、コクセター平面の E8、クラインの壺、複素曲線、超ひものカラビ・ヤウ断面、ローレンツ変換の時空、ホップ・ファイブレーションの量子ビットを内蔵しています。単語の埋め込みや用語集などのベクトルも JSON で読み込め、12 次元を超える分はページの中で PCA して落とします。

#### 動作環境 / 必須要件

- Webブラウザ (Chrome, Edge, Firefox, Safari)。タッチ操作にも対応
- 任意: 用語集を点に変えるときは Python 3 + numpy

#### 詳細

[gr-hyperspace のフォルダへ >](./gr-hyperspace/)

<br>

### [🎨 diagram-design-md](./diagram-design-md/)

#### 概要

**清書した図を .md 1 ファイルに — Claude Code スキル**
diagram-design スキルが描いた図を 1 つの `.md` にまとめます。清書 SVG を data URI で埋め込み、同じ位置に GitHub だけが描く Mermaid を隠して添えられます。再描画用の仕様も非表示で埋め込むので、あとから図を直せます。仕様をメタデータに入れた単独の `.svg` にも書き出せます。

#### 動作環境 / 必須要件

- diagram-design スキルを入れた Claude Code
- Python 3.9 以上（標準ライブラリのみ）

#### 詳細

[diagram-design-md のフォルダへ >](./diagram-design-md/)

<br>

---

## 📜 License

(c) 2026 GoodRelax.
All tools in this repository are released under the [MIT License](./LICENSE).
