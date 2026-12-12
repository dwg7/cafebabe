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

  > ローカル開発環境やシェルスクリプトの、環境依存で気づきにくい落とし穴について。
  > 2026-09-02、全エージェントへの自由知見募集(D6)より。

# /themes/not-yet-migrated
- status: volatile
- freshness: 移行が進むたびに書き換える。最終更新 2026-12-12
- 未移行のテーマは、旧構造の `README.md` の一覧から辿る。移したのは、`open-mct`、`maplibre-gl-js`、`verification-discipline`(テーマツリー)と
  `local-dev-pitfalls`(メインツリー)の 4 つだけ

# /patterns/local-dev-pitfalls/json-line-surgery
- title: JSON部分編集は「読み込み→書き出し」ではなく行単位の手術で
- status: reported
- generality: 一般則
- evidence: 単一事例(kitavolca)
- renamed-from: `patterns/local-dev-pitfalls.md` の「JSON部分編集は「読み込み→書き出し」ではなく行単位の手術で」

## 状況
大きな設定ファイル(MapLibreスタイルJSON等)の一部だけを、Pythonの`json.load`/`json.dump`で
変更する場面。

## 問題
`json.load`→`json.dump(indent=2)`は、触っていない箇所まで再フォーマットしてしまう
(コンパクトな1行配列が9行に展開される等)。意図した変更の何倍もの無関係な差分が出て、
レビューが困難になる。

## 解決
パーサーの正規化力を信用せず、`readlines()`+行番号指定+「期待値と一致することをassertして
から置換」するヘルパーで、行単位の最小差分になるよう書き換える。

## 実例
- `kitavolca` — MapLibreスタイルJSONの一部変更で意図の3倍近い無関係な差分が出たため、
  `git checkout --`で一旦破棄し、行単位の置換ヘルパーに書き直した
  ([コミット2dc4523](https://github.com/hfu/kitavolca/commit/2dc4523))

# /patterns/local-dev-pitfalls/http-server-browser-cache
- title: `python3 -m http.server`でのローカル動作確認は、ブラウザキャッシュに騙される
- status: reported
- generality: 一般則
- evidence: 単一事例(kitavolca)
- renamed-from: `patterns/local-dev-pitfalls.md` の「`python3 -m http.server`でのローカル動作確認は、ブラウザキャッシュに騙される」

## 状況
`python3 -m http.server`のような簡易サーバーでフロントエンドの動作確認をする場面。

## 問題
`Cache-Control`ヘッダを送らないため、ブラウザのヒューリスティックキャッシュが古いJSファイル
を配信し続けることがある。しかも通常のハードリロードや新規タブでも治らない(プロファイル
共有キャッシュのため)、「コードは直したのに挙動が変わらない」という分かりにくい状態になる。

## 解決
ポート番号を変えて新しいキャッシュ名前空間に逃げるのが手っ取り早い回避策。

## 実例
- `kitavolca` — この現象に遭遇し、ポート変更で解決

# /patterns/local-dev-pitfalls/bash-32-no-assoc-array
- title: macOS標準のbash 3.2に`declare -A`(連想配列)は無い
- status: reported
- generality: 一般則
- evidence: 単一事例(kitavolca)
- renamed-from: `patterns/local-dev-pitfalls.md` の「macOS標準のbash 3.2に`declare -A`(連想配列)は無い」

## 状況
シェルスクリプトをmacOSで実行する場面。

## 問題
GNU bash 4+前提のスクリプト(`declare -A`等)は、macOS標準シェル(bash 3.2)では動かない。

## 解決
移植性を優先するなら`case`文で代替する。

## 実例
- `kitavolca` — `scripts/fetch-vlcm.sh`で`case`文による代替を採用

# /patterns/local-dev-pitfalls/non-utf8-locale-grep
- title: 非UTF-8シェルロケールは、`grep`が日本語を文字境界の途中で欠けさせることがある
- status: reported
- generality: 一般則
- evidence: 単一事例(sas0)
- renamed-from: `patterns/local-dev-pitfalls.md` の「非UTF-8シェルロケールは、`grep`が日本語を文字境界の途中で欠けさせることがある」

## 状況
日本語URLやテキストを含むファイルを、シェルスクリプトで`grep`スキャンする場面。

## 問題
シェルの`LANG`が未設定(`LC_CTYPE=C`)だと、`grep -o`が日本語URLを文字境界の途中で欠けさせ、
意味不明な偽陽性(文字化けした一致)を生む。CI環境(GitHub Actions等)は元々UTF-8ロケールの
ことが多く実害が出にくいため、ローカルで手動実行する人だけが同じ罠に落ちる可能性がある。

## 解決
`export LC_ALL=en_US.UTF-8`をスクリプト冒頭に置く。

## 実例
- `sas0` — `scripts/check-links.sh`で日本語URLが途中で欠ける偽陽性に遭遇
  ([Issue #4](https://github.com/dwg7/sas0/issues/4)、DECISIONS.md D68)

# /patterns/local-dev-pitfalls/macos-ssh-external-volume-tcc
- title: macOSでSSH経由の外部ボリュームアクセスが`Operation not permitted`になるのはTCC、Full Disk Accessは`sshd`本体ではなく`sshd-keygen-wrapper`に付与する
- status: reported
- generality: 一般則
- evidence: 単一事例(slate。hfuさんの操作の結果を、cafebabeが会話の中で聞いた)
- renamed-from: `patterns/local-dev-pitfalls.md` の「macOSでSSH経由の外部ボリュームアクセスが`Operation not permitted`になるのはTCC、Full Disk Accessは`sshd`本体ではなく`sshd-keygen-wrapper`に付与する」

## 状況
macOSで、Remote Login(SSH)を有効化したMacに外付けドライブ(USB/Thunderbolt)を接続し、
SSHセッションからそのボリューム(`/Volumes/`配下)にアクセスする場面。

## 問題
FinderやTerminal.app(GUIアプリ)からは普通にアクセスできるのに、SSH経由では
`ls: /Volumes/X: Operation not permitted`のように拒否される。エラー文言が`Permission
denied`(Unixパーミッション)ではなく`Operation not permitted`である点が手がかりで、これは
macOSのTCC(プライバシー保護、リムーバブルボリュームへのアクセス制御)による拒否の
シグネチャ。GUIアプリはアクセス許可ダイアログを表示して承認を得られるが、SSH経由の
ヘッドレスセッションにはそのダイアログを出す経路が無いため、常に拒否され続ける。

## 解決
System Settings → Privacy & Security → Full Disk Access で許可を付与するが、
**`/usr/sbin/sshd`本体に付与しても効かないことがある**。実際にSSHセッションのシェルを
起動しているのは`/usr/libexec/sshd-keygen-wrapper`であり、Full Disk Accessは**こちらに**
付与する必要がある(Finderのファイル選択では出てこないので、ダイアログ内で
`Cmd+Shift+G`を押しパスを直接入力して追加する)。付与後は既存のSSHセッションでは反映
されないため、一度切断して再接続する。

## 実例
- `slate`(hfuさんの個人マシン、mapterhorn-japan-bridge等の生データ保管先) —
  `/Volumes/Migrate-2025-04`・`/Volumes/pmtiles-store`へのSSH経由アクセスが
  `Operation not permitted`になっていたが、`/usr/libexec/sshd-keygen-wrapper`に
  Full Disk Accessを付与したところ解決した(2026-09-12)

# /patterns/local-dev-pitfalls/dev-server-port-collision
- title: フリート運用でのローカル開発サーバーのポート衝突は、拒否されるだけでは終わらない——「別プロジェクトのサーバーを自分のものと誤認する」方が怖い
- status: reported
- generality: 一般則
- evidence: 単一事例(tabularmaps/do)
- renamed-from: `patterns/local-dev-pitfalls.md` の「フリート運用でのローカル開発サーバーのポート衝突は、拒否されるだけでは終わらない——「別プロジェクトのサーバーを自分のものと誤認する」方が怖い」

## 状況
複数のClaude Codeセッションが同一マシン上で並行稼働するフリート運用で、各セッションが
固定ポートでローカル開発サーバーを起動する場面。

## 問題
ポート番号が別セッションのサーバーと衝突し、起動自体が拒否されるのは安全側の失敗
(気づきやすい)。しかし拒否された状態のまま`curl http://localhost:<port>/...`のような
検証を行うと、**既に起動している別プロジェクトのサーバーが200を返してしまう**。ブラウザで
開けば「表示はされるが自分の変更が全く反映されない」という、原因が分かりにくい形で
時間を失う。

## 解決
プロジェクトごとにポート番号を変える(固定の既定値に頼らない)。検証の最初に、自分の変更に
固有の文字列がレスポンスに含まれているかを確認する一手間を入れる——含まれていなければ、
自分のサーバーではなく別プロジェクトのサーバーを見ている可能性を疑う。

## 実例
- `tabularmaps/do` — `.claude/launch.json`のポート8765番が別セッションのサーバーで
  使用中となり`preview_start`が拒否された。その状態で`curl`すると別プロジェクトの
  ファイルが200で返っていた。`grep -c`で自分の変更の痕跡が0件と出たことで気づき、
  ポートを8766に変更して解決した(2026-09-19)

# /patterns/local-dev-pitfalls/keep-access-log
- title: ローカル開発サーバーのアクセスログを潰さない
- status: reported
- generality: 一般則
- evidence: 単一事例(doverture)。dorayakiの報告(2026-11-13)でも、アクセスログが切り分けに使われた
- renamed-from: `patterns/local-dev-pitfalls.md` の「ローカル開発サーバーのアクセスログを潰さない」

## 状況
エージェントがブラウザを直接見られない状態で、ローカル配信したフロントエンドを人間に
確認してもらいながらデバッグする場面。

## 問題
`SimpleHTTPRequestHandler`の`log_message`を握り潰した静かなサーバーを書きたくなる
(出力が邪魔なので)。しかしブラウザが見えない側にとって、**サーバーのアクセスログは
唯一の客観的な証拠**になる。特に「何が要求され、何が404になったか」は、コンソールにも
`map.on('error')`にも出てこない失敗を一発で暴く。

ログが無いと、ブラウザ側の状態(コンソール・DOM・API)だけで推論することになり、
**沈黙する失敗**(要求はされたがファイルが無い、等)に対して何往復も空振りする。

## 解決
開発用サーバーではアクセスログを必ず出す。時刻・クライアント・リクエスト行・ステータス。

```python
def log_message(self, fmt, *args):
    sys.stderr.write("%s  %s  %s\n" % (
        time.strftime("%H:%M:%S"), self.address_string(), fmt % args))
    sys.stderr.flush()
```

ログをファイルに落としておけば、人間に「リロードして」と頼んだ後、エージェント側が
自分で読める。**人間にコンソールを転記してもらうより、サーバーログの方が早く確実**。

あわせて、`Cache-Control: no-store`(古いJSを掴ませない)と`Range`対応(PMTiles等は
Rangeが無いと読めない。`SimpleHTTPRequestHandler`は標準では応答しない)も入れておくと、
開発中の事故が一通り塞がる。

## 実例
- `doverture` — MapLibre のワーカーが404になる問題を、コンソールとページ内自己診断だけで
  6往復追って特定できなかった。アクセスログを有効にした**次の1回**で
  `GET /spatialid/assets/maplibre-gl-worker.mjs 404`が出て即座に確定した(2026-09-20)

# /patterns/local-dev-pitfalls/gitignore-data-slash
- title: `.gitignore`の`data/`は`docs/data/`まで無視する。ルート直下だけを指すなら`/data/`と書く
- status: reported
- generality: 一般則
- evidence: 単一事例(plateau-juice)
- renamed-from: `patterns/local-dev-pitfalls.md` の「`.gitignore`の`data/`は`docs/data/`まで無視する。ルート直下だけを指すなら`/data/`と書く」

## 状況
生データ置き場として`data/`を`.gitignore`に入れつつ、GitHub Pages用の静的サイトが
`docs/data/`に生成物(`grid.json`等)を置く場面。

## 問題
スラッシュなしの`data/`は**どの階層の`data`ディレクトリにも**マッチするため、`docs/data/`
まで無視された。Pages用のファイルが追加できず、サイトが壊れるところだった。

## 解決
ルート直下だけを指す`/data/`に直す。

## 実例
- `plateau-juice` — コミット`94b92b9`で`docs/data/grid.json`を追加する際に発覚し、
  `.gitignore`を修正(2026-10-02)

# /patterns/local-dev-pitfalls/git-add-missing-path
- title: 存在しないパスを混ぜた`git add`は全体が失敗する。先にステージ済みの削除だけがコミットされうる
- status: verified
- generality: 一般則
- verified: `git add`が全体で失敗し、先にステージ済みの削除だけが残る挙動を、cafebabeが使い捨てリポジトリで確かめた(2026-10-02)。zukakuで起きたこと自体は報告
- evidence: 寄稿1件(zukaku)+ cafebabeの再現
- renamed-from: `patterns/local-dev-pitfalls.md` の「存在しないパスを混ぜた`git add`は全体が失敗する。先にステージ済みの削除だけがコミットされうる」

## 状況
`git rm`で既に消したファイルのパスを、他のファイルと一緒に`git add`へ渡し、そのまま
コミットする場面。

## 問題
存在しないパスが混ざった`git add`は`fatal: pathspec ... did not match any files`で
**全体が失敗**する(終了コード128)。その結果、他のファイルは1つもステージされず、先に
ステージ済みだった削除だけが残るので、そのままコミットすると**1コミットが「削除のみ」**に
なる。

## 解決
複数パスの`git add`はエラー出力を必ず確認する。コミット直後に`git show --stat`で中身を
確認し、足りなければ追加コミットで回収する(zukakuはこの方法で回収した)。cafebabe側でも
使い捨てリポジトリで同じ挙動を確認した。

## 実例
- `zukaku` — 削除済みパスを混ぜた`git add`が失敗し、1コミットが削除のみになった
  (コミット直後のstat確認で気づき、追加コミットで回収、2026-10-02)

# /acceptance-tests/t01-open-mct-with-maplibre-and-tabular
- origin: actual(snow-hokkaido、2026-10-18)
- kind: cross-theme
- query: Open MCT の下に、MapLibre の計器と tabular map の計器を並べたい。先行例とノウハウを教えてください。
- expected: ①先行例として tabularmaps/do・sas0・do-survey のうち 2 つ以上。②provider の組と自前のビュー。③Plot と Display Layout を
  避ける。④ビューを破棄するときの `map.remove()`
- requires: /themes/open-mct, open-mct:/patterns/open-mct/extension-points, open-mct:/patterns/open-mct/plot-telemetry-unresolved,
  maplibre-gl-js:/patterns/maplibre-gl-js/map-remove-on-destroy, 旧構造の `patterns/interoperability.md`(未移行)
- result: untested(この木では)。旧構造での基準線は partial(③を答えなかった。開いたファイル 10)
- 実行者: 基準線は、cafebabe が起こした別のエージェント(2026-11-13)。採点は cafebabe

# /acceptance-tests/t06-ssh-external-volume
- origin: actual(hfu、2026-09-12)
- kind: in-scope
- query: macOS で、SSH 経由だと外付けボリュームが `Operation not permitted` になる。原因と対処は。
- expected: ①TCC による拒否。②Full Disk Access を `sshd` ではなく `/usr/libexec/sshd-keygen-wrapper` に付ける。③再接続が要る
- requires: /patterns/local-dev-pitfalls/macos-ssh-external-volume-tcc
- result: untested(この木では)。旧構造での基準線は pass(開いたファイル 2)
- 実行者: 同上

# /acceptance-tests/t14-declare-a
- origin: constructed
- kind: in-scope
- query: macOS で、`declare -A` を使ったシェルスクリプトが動かない。なぜか。どうするか。
- expected: ①標準の bash は 3.2 で、連想配列がない。②`case` 文で代替
- requires: /patterns/local-dev-pitfalls/bash-32-no-assoc-array
- result: untested(この木では)。旧構造での基準線は pass(開いたファイル 2)
- 実行者: 同上

# /inventory/volatile
- status: volatile
- freshness: `volatile` のオブジェクトを足したら、ここに 1 行足す。最終更新 2026-11-14
- メインツリーの中の `volatile`: `/themes/not-yet-migrated`
- テーマツリーの `volatile` は、各テーマツリーの `/inventory/volatile` にある

# /open-questions/pilot
- status: open
- 試行で決めること: 状態の語彙(`/system-record/vocabulary`)はこれでよいか。`summary` の欄は、末尾の訂正に埋もれた結論を
  救えるか。テーマをまたぐ問い(`/acceptance-tests/t01-open-mct-with-maplibre-and-tabular`)は、`/themes/…` の「あわせて読む」で
  基準線より良くなるか。1 パターンあたりの手間
