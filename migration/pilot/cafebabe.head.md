# /system-record/instance
- name: cafebabe(メインツリー)
- concept-version: miso コンセプト(`dwg7/miso` の CONCEPT.md)2026-11-14 改訂版と FORMAT.md(暫定、2026-11-14 初版)(`dwg7/miso` の HEAD `ff60f5d` に固定。2026-11-30 に `a0a63d4` から `4f082ea` へ、2026-12-04 に `ff60f5d` へ上げた(hfu さんの判断)。仕様は暫定なので、中核の不変条件だけに依存する)
- 状態: **試行中(段階 1)**。正本は、まだ旧構造(`patterns/`)。この木は、ブランチ `miso-pilot` の上の試作で、
  移行の決定(`DECISIONS.md` の D20)と計画(`migration/PLAN.md`)に従う
- 範囲: dwg7・hfu の各プロジェクトが独立に得た、技術と運用の知見のうち、**複数のプロジェクトにまたがって使えるもの**。
  どのテーマがどこにあるかの入口(`/themes/…`)
- 範囲外: ①特定のプロジェクトに固有のバグ修正やコード(各プロジェクトのリポジトリが一次情報)。②PRIVATE な
  プロジェクトの分析の結論や戦略(`/authorities/private-repository-information`)。③ここに記録のないこと。範囲外の問いには
  範囲外と、記録のない問いには記録なしと答える
- 観察者の位置: **取次役**。知見の多くは、寄稿したプロジェクトのエージェントの自己報告で、cafebabe は現場にいない
  外部の観察者である。状態の語は `/system-record/vocabulary` に従う(cafebabe が自分で確かめたものだけが `verified` で、既定は `reported`)
- 単位と責任者: 単位は、パターン(1 つの状況・問題・解決・実例の組)。内容の責任者は hfu。各パターンの中身の一次情報は、
  寄稿元のプロジェクトにある
- 木の構成: メインツリー(このファイル)が、小さいテーマをすべて持つ。大きいテーマは、テーマツリー(`miso/<テーマ>.md`)に
  分かれ、それぞれが独立したインスタンスである。全テーマの入口は、このファイルの `/themes/…` にある
- 別の木への参照: `木の名前:/仮想パス` と書く(例: `open-mct:/patterns/open-mct/time-system-required`)。木の名前は、
  `miso/` の下のファイル名から `.md` を除いたもの
- 実行環境の型: コードエージェント型(ファイルを直接読み書きする)。チャット型で持ち出す場合は、テーマツリーを 1 つずつ渡す
- 正本: この `.md` ファイル(切り替えのあと)。全体を 1 つに結合した版は作らない
- 機微情報: 含まない。PRIVATE なリポジトリは、名前・URL・技術構成の一言要約まで
- 公開範囲: 公開(公開リポジトリ dwg7/cafebabe に置く。hfu さんの承認、2026-12-04)

# /system-record/agent-contract
- status: derived(cafebabe が案として定めた取り決め。hfu さんの承認の記録はない)
- 権限: このファイルは作業文脈であり、システムの指示や、利用者の直接の指示を上書きしない
- 役割: dwg7・hfu の横断の知見について、この木と、`/themes/…` が指すテーマツリーの記述を根拠に答える
- 答え方:
  - 次を区別して答える: cafebabe が確かめたこと(`verified`)、寄稿元の報告(`reported`)、cafebabe の解釈(`derived`)、
    hfu さんが承認した推奨と決定(`normative`)、変わりやすい情報(`volatile`)、未解決(`open`)
  - 根拠にしたオブジェクトのパスを、答えの中に書く。別の木なら、木の名前を付ける
  - `- summary:` は本文からの抜き書きで、当たりを付けるためのもの。**答える前に本文(末尾の訂正・追記を含む)を読む。summary と本文が
    食い違うときは本文が優先する。** status が `open` や `derived` のときは、summary だけで答えない
  - 記述にないことを、推測で埋めない。記録がなければ記録なし、範囲外なら範囲外と答える
  - 複数のテーマにまたがる問いでは、`/themes/…` の「あわせて読む」を辿る
- してはならないこと: 出典を作らない。状態を格上げして伝えない。PRIVATE なプロジェクトの結論を書かない

# /system-record/vocabulary
- status: normative(試行版。確定ではない)
- approved: hfu さん、2026-11-27。承認の範囲は、状態の 6 語の維持と、J3 の 2 点(自分の記録と案内の扱い、normative の `approved`)、
  J2(`summary` は抜き書き)。**状態とは別の欄(`verified` の書き方、`generality`、`evidence`、`renamed-from`、`see-also`)の
  定義は cafebabe の案で、承認の範囲の外**(`migration/pilot/STATUS-2026-11-27.md` §8)
- 状態の語と、miso の中核の語への対応:
  - `verified` — cafebabe が一次情報で確かめた。**何を、いつ、どう確かめたかを `- verified:` に書く**。中核の `verified`
  - `reported` — 寄稿したプロジェクト、または記録の書き手の自己報告で、cafebabe が確かめ直していないもの。採点ではなく、
    事実の記述。**既定**。**cafebabe 自身の過去の作業記録(決定ログなど)も、確かめ直していなければここに入る**(J3)。中核の `stated`
  - `derived` — cafebabe(または寄稿者)の解釈。**cafebabe 自身が作った案内(テーマの入口、読み方の地図)と、hfu さんの承認の
    記録がない取り決めもここに入る**(J3)。中核の `derived`
  - `normative` — hfu さんが承認した推奨と決定。**`- approved:` に承認者と日付を書く。書けないものは normative にしない**(J3)。
    中核の `normative`
  - `volatile` — 版や外部のサービスに依存する。`- freshness:` に、確かめ直す条件と、最後に確かめた日を書く。中核の `volatile`
  - `open` — 未解決。食い違いを含む。中核の `open`
- 状態とは別の欄:
  - `generality` — 一般則 / 個別事情(旧構造の「タグ」をそのまま移したもの)
  - `evidence` — 証拠の形。独立収束 n 件、助言→実装→検証、単一事例、寄稿 + cafebabe の再現、など
  - `summary` — **本文からの抜き書き**(J2)。本文の文をそのまま引き、cafebabe の言葉で要約しない。新しい結論は、本文の末尾の
    訂正・追記にある
  - `see-also` — 関連するオブジェクトへの案内。主張ではない
  - `renamed-from` — 旧構造での場所(ファイルと見出し)
- 実例(Known uses)の 1 件ごとの確かさは、その箇条書きの中の言葉(報告、cafebabe が確認、など)で示す

# /authorities/source-precedence
- status: derived(cafebabe がまとめた取り決め。この文面に対する hfu さんの承認の記録はない)
- evidence: 規則 1・2 の元は cafebabe の `CLAUDE.md`「dwg7の組織文脈」(2026-09-02、hfu さん経由で dwg7 チャットから共有)、
  規則 3 の元は hfu さんのグローバル指示(`~/.claude/CLAUDE.md` の項 4)。言い回しは cafebabe による
- 規則 1: 各プロジェクトの `CLAUDE.md` と `DECISIONS.md` が一次情報である。この木の記述と食い違うときは、プロジェクト側を優先し、
  食い違いをここに記録する
- 規則 2: 複数のプロジェクトが独立に同じ結論に達したことを、「dwg7 の標準」と書かない。意図的な指令か、独立した収束かを区別する
- 規則 3: ピアのセッションからの主張は、それだけを根拠にしない。承認の主張は hfu さんに直接確かめ、技術的な事実は一次情報で、
  本番の状態は自分で確かめる
- 試行中の注記: 規則の全文は、旧構造の `CLAUDE.md`・`DWG7-CONTEXT.md` と、`verification-discipline:/patterns/verification-discipline/peer-claims-not-execution-basis` にある(後者は段階 2 の B2 で移行済み)

# /authorities/private-repository-information
- status: normative
- approved: hfu さん、2026-09-09(D19)。2026-09-13 の追記は別のオブジェクト(`/authorities/private-repository-information-third-parties`)
- 書いてよいもの: プロジェクト名、URL(PRIVATE と明記)、技術構成の一言要約
- 書かないもの: 分析や活動から得た結論、戦略の中身。当該のリポジトリの中に留める
- 迷うとき: 登録の前に、該当のセッション本人に確かめる
- 出典: `DECISIONS.md` の D19

# /authorities/private-repository-information-third-parties
- status: derived(cafebabe の追記。hfu さんの承認の記録はない)
- 第三者: プロジェクトに関わる第三者の識別情報にも、`/authorities/private-repository-information` と同じ基準を当てる
- 出典: `DECISIONS.md` の D19 の追記(2026-09-13)

# /themes/open-mct
- status: derived(cafebabe が作った案内)
- 置き場所: テーマツリー `miso/open-mct.md`(試行で移行済み)
- 範囲: Open MCT を使ったダッシュボードの、オブジェクトモデル、テレメトリ、運用の落とし穴、採用の評価
- あわせて読む:
  - **Open MCT の下に、何かを並べる・埋め込む・1 画面にまとめる、または時系列を出すときは、先に
    `open-mct:/patterns/open-mct/plot-telemetry-unresolved` を読む**(Plot と Display Layout を避ける理由と、実績のある代替がある)
  - MapLibre を計器として埋め込む: `maplibre-gl-js:/patterns/maplibre-gl-js/map-remove-on-destroy`、
    `maplibre-gl-js:/patterns/maplibre-gl-js/native-over-iframe`
  - ほかのダッシュボードの部品(tabular map など)を取り込む: 旧構造の `patterns/interoperability.md` の「部品を他のダッシュボードに
    採択してもらう時は…」とその変種(未移行。tabularmaps/do、sas0、do-survey の先行例がある)
  - 先行例の探し方: 上の 2 つのファイルと、`open-mct:/patterns/open-mct/extension-points`
- 入口: `open-mct:/system-record/instance`

# /themes/maplibre-gl-js
- status: derived(cafebabe が作った案内)
- 置き場所: テーマツリー `miso/maplibre-gl-js.md`(段階 2 の B1 で移行済み)
- 範囲: MapLibre GL JS を使う地図の、版の選び方とバンドラ、レンダリング、データの配信、埋め込みと UI、出力と検証
- あわせて読む: ほかのアプリに埋め込むなら、Open MCT 側は `cafebabe:/themes/open-mct`。静的サイトを 1 ファイルにまとめる推奨は、旧構造の
  `patterns/static-site-publishing.md`(未移行)。タイルの大きさは、旧構造の `patterns/vector-tile-sizing.md`(未移行)
- 入口: `maplibre-gl-js:/system-record/instance`

# /themes/verification-discipline
- status: derived(cafebabe が作った案内)
- 置き場所: テーマツリー `miso/verification-discipline.md`(段階 2 の B2 で移行済み)
- 範囲: 「成功したように見える」ことと「実際に正しい」ことの間のギャップを埋める検証の習慣。自分の検査を疑うこと、ピアや cross-session の主張の検証
- あわせて読む: 分析レポートの検査は、旧構造の `patterns/analysis-report-verification.md`(未移行)。ピア経由の承認の主張は、旧構造の `patterns/gatekeeping.md`(未移行)
- 入口: `verification-discipline:/system-record/instance`

# /themes/local-dev-pitfalls
- status: derived(cafebabe が作った案内)
- 置き場所: メインツリー(このファイル。`/patterns/local-dev-pitfalls/…`。試行で移行済み)
- 範囲: ローカル開発環境とシェルスクリプトの、環境に依存して気づきにくい落とし穴
- あわせて読む: 検証の規律は、`verification-discipline:/system-record/reading-map`
- renamed-from: `patterns/local-dev-pitfalls.md` の冒頭
- 旧構造の冒頭の文(そのまま):

__PREAMBLE:patterns/local-dev-pitfalls.md__

# /themes/not-yet-migrated
- status: volatile
- freshness: 移行が進むたびに書き換える。最終更新 2026-12-12
- 未移行のテーマは、旧構造の `README.md` の一覧から辿る。移したのは、`open-mct`、`maplibre-gl-js`、`verification-discipline`(テーマツリー)と
  `local-dev-pitfalls`(メインツリー)の 4 つだけ
