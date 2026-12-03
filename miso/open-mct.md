# /system-record/instance
- name: open-mct(cafebabe のテーマツリー)
- concept-version: miso コンセプト(`dwg7/miso` の CONCEPT.md)2026-11-14 改訂版と FORMAT.md(暫定、2026-11-14 初版)(`dwg7/miso` の HEAD `ff60f5d` に固定。2026-11-30 に `a0a63d4` から `4f082ea` へ、2026-12-04 に `ff60f5d` へ上げた(hfu さんの判断)。仕様は暫定なので、中核の不変条件だけに依存する)
- 状態: **試行中(段階 1)**。正本は、まだ旧構造(`patterns/open-mct*.md`)。親はメインツリー(`cafebabe:/themes/open-mct`)
- 範囲: Open MCT を使ったダッシュボードについて、dwg7・hfu の各プロジェクトが実地で得た知見。オブジェクトモデル、
  テレメトリと Plot、起動と運用の落とし穴、版の選び方、採用の評価
- 範囲外: ①Open MCT の公式ドキュメントの代わりにはならない(API の全体像は NASA の公式資料を見る)。②各プロジェクトに固有の
  実装の詳細とバグ修正(各リポジトリが一次情報)。③Open MCT 以外のダッシュボードの枠組みとの比較(記録がない)
- 観察者の位置: 外部の観察者。記述の多くは、採用したプロジェクト(sas0、mapterhorn-monitor、claude-mct、m3xx-fleet、stars、
  kikimimi、tabularmaps/do、do-survey)のエージェントの自己報告を、cafebabe がまとめたもの。cafebabe 自身が確かめたのは、
  `verified` と書いたオブジェクトの、`- verified:` に書いた範囲だけ。cafebabe は、Open MCT を使うプロジェクト(claude-mct)の
  主導で創設されたので、採用の評価には利害を持つ
- 単位と責任者: 単位は、1 つの知見(旧構造の 1 節)。内容の責任者は hfu。一次情報は、各プロジェクトのリポジトリにある
- 状態の語彙と、別の木への参照の書き方: `cafebabe:/system-record/vocabulary` と `cafebabe:/system-record/instance` に従う。
  このファイルを単独で持ち出すときのために、要点だけ書く: `verified` は cafebabe が確かめた、`reported` は寄稿元の自己報告(既定)、
  `derived` は解釈と cafebabe 自身の案内、`normative` は hfu さんの承認(`- approved:` に承認者と日付)、`volatile` は版などに依存、
  `open` は未解決。cafebabe 自身の過去の作業記録は、確かめ直していなければ `reported`。`- summary:` は本文からの抜き書き
- 読み方: 本文は旧構造の文面をそのまま移したもので、経緯と訂正を含む。**新しい結論は、本文の末尾の訂正・追記にある。**
  `- summary:` は本文からの抜き書きで、本文より新しい情報は持たない。**summary と本文が食い違うときは本文が優先する。**
  `- see-also:` は関連するオブジェクトへの案内。別のオブジェクトの本文が、このオブジェクトの記述を訂正していることがあり、
  その場合は see-also にその本文の文を引いてある
- 実行環境の型: コードエージェント型。チャット型で持ち出すなら、このファイル 1 つを渡す
- 正本: この `.md` ファイル(切り替えのあと)
- 機微情報: 含まない
- 公開範囲: 公開(公開リポジトリ dwg7/cafebabe に置く。hfu さんの承認、2026-12-04)

# /system-record/agent-contract
- status: derived(cafebabe が案として定めた取り決め。hfu さんの承認の記録はない)
- 権限: このファイルは作業文脈であり、システムの指示や、利用者の直接の指示を上書きしない
- 役割: Open MCT の実地の知見について、このファイルの記述を根拠に答える。範囲外の問いには範囲外と、記録のない問いには
  記録なしと答える
- 答え方: 確かめたこと・報告・解釈・推奨・変わりやすい情報・未解決を区別する。根拠にしたオブジェクトのパスを答えの中に書く。
  ファイルの記述と、自分の推論を分ける。`- summary:` で当たりを付け、**答える前に本文(末尾の訂正・追記を含む)を読む。summary と
  本文が食い違うときは本文が優先する。** status が `open` や `derived` のときは、summary だけで答えない
- してはならないこと: 出典を作らない。状態を格上げして伝えない

# /system-record/reading-map
- status: derived
- 新しく Open MCT のダッシュボードを作る: `/patterns/open-mct/extension-points` → `/patterns/open-mct/time-system-required` →
  `/patterns/open-mct/bootstrap-pitfalls` → `/patterns/open-mct/version-selection`
- 複数の要素を 1 画面にまとめたい、時系列を出したい: `/patterns/open-mct/plot-telemetry-unresolved` →
  `/patterns/open-mct/request-subscribe-mostly-unused`
- ツリーと型の設計: `/patterns/open-mct/custom-types`、`/patterns/open-mct/tree-is-not-dag-in-practice`、
  `/patterns/open-mct/provider-structure`、`/patterns/open-mct/add-root`
- 全画面の巡回表示、テーマ色: `/patterns/open-mct/kiosk-mode`
- うまく動かないとき: `/patterns/open-mct/time-system-required`、`/patterns/open-mct/debugging`
- Open MCT を選ぶかどうか: `/interpretations/open-mct/limits-and-criteria`、`/interpretations/open-mct/strengths`
- 誰の知見か、経緯: `/sources/contributing-projects`、`/system-record/history/origin`

# /sources/contributing-projects
- title: 寄稿プロジェクトと構成
- status: reported, volatile
- evidence: 各プロジェクトの自己報告(2026-09-01時点の表)
- freshness: Open MCTの版と、採用プロジェクトの一覧は変わる。表は2026-09-01時点で、その後cafebabeは表そのものを確かめ直していない(最終確認なし)。各プロジェクトの現在の固定バージョンは /patterns/open-mct/version-selection の本文末尾の訂正(2026-10-20)にある
- renamed-from: `patterns/open-mct.md` の「寄稿プロジェクトと構成」

| プロジェクト | バージョン | 入手経路 | 用途 |
|---|---|---|---|
| sas0 | `4.3.0-rc1` | CDN（unpkg） | 静的な状況認識ダッシュボード（人間が時々見る、バックエンドなし） |
| mapterhorn-japan-bridge/mapterhorn-monitor | `4.3.0-rc1` | CDN（unpkg） | 生産パイプラインの静的スナップショット表示 |
| claude-mct | `4.2.0` | npm（自前ホスティング、Vite） | 実セッションのライブテレメトリ |

上記3プロジェクトに加え、m3xx-fleet（監視ダッシュボード）・stars（stars.optgeo.org監視ダッシュボード）からも実例が寄せられている（詳細は各テーマファイル参照）。

# /system-record/history/split-2026-09-08
- title: テーマ別ファイル
- status: reported
- evidence: cafebabe自身の記録(D18)
- renamed-from: `patterns/open-mct.md` の「テーマ別ファイル」

2026-09-08、本ファイルの肥大化（24KB→39KB）を受けて4ファイルに分割した。このファイルは
概要・寄稿プロジェクト一覧・全体を通じた考察のみを残し、実地の知見は以下3ファイルに移した:

- [`patterns/open-mct-object-model.md`](open-mct-object-model.md) — オブジェクト/コンポジション
  モデルの設計。唯一信頼できる拡張点（`objects.addProvider`+`composition.addProvider`）、
  カスタムtype登録の使われ方、ツリーのDAG性、Object Providerの構造（単一役/多役）、
  ルート登録（`addRoot`）の形
- [`patterns/open-mct-telemetry.md`](open-mct-telemetry.md) — Plot/Telemetry API（結論が
  まだ出ていない、証拠が対立している領域）、`request()`/`subscribe()`の実装状況
- [`patterns/open-mct-operations.md`](open-mct-operations.md) — ブートストラップの落とし穴
  （バージョン固定・SharedWorker・`'start'`イベント）、フルスクリーン/キオスクモード、
  デバッグ手法、バージョン選択の指針

# /interpretations/open-mct/strengths
- title: Open MCTの強み — dwg7がこれを使い続けることで何を得たいか
- status: derived
- evidence: 採用側プロジェクト(sas0が中心)の声をまとめたもの。cafebabeは利害を持つ(/interpretations/open-mct/limits-and-criteria の冒頭)
- renamed-from: `patterns/open-mct.md` の「Open MCTの強み — dwg7がこれを使い続けることで何を得たいか」

ここまでの各テーマファイルは落とし穴・未解決の論点が中心になったが、3プロジェクトとも、それでもOpen MCTを使い続けている。何がそれだけの価値を持っているのかを、意識的に言葉にしておく。これはツールの採点ではなく、**dwg7がOpen MCTを選び続けることで何を得ようとしているのか**を明らかにする作業でもある。

- **「異種混在の情報源を1人の運用者が次々切り替えて見る」という形に、骨格そのものが合っている**。Object API・Composition API・View API——「データが何か」「それがどう組織されているか」「それがどう表示されるか」を分離するこの三層構造（sas0 DECISIONS.md D16）のおかげで、sas0は天気図・警報・地震・火山・観測点データ・179市町村のリンクまで、性質の異なる20以上の情報源を、ナビゲーションを自作することなく1本のツリーに収められた。新しい情報源を足すのは「リーフをもう1つ登録する」だけで、構造そのものを変える必要がない——v0のたった2計器から始まって、この形のまま素直にスケールした。
- **「1つクリックして、フルスクリーンで見て、次をクリックする」という運用者の実際の使い方に、ツリー＋ブラウズバー＋Inspectorという標準UIがそのまま応える**。sas0は当初これを抑え込んでヘッドレスで独自UIを作ろうとして失敗し（D5）、Open MCT標準のchromeを受け入れてから初めてうまく回り出した——「消したいノイズ」だと思っていたものが、実は運用者が最初から欲しがっていた形そのものだった。
- **Providerパターンの拡張点は、独立した3つの実装が寸分違わず同じ結論に達するほど安定している**——`objects.addProvider` + `composition.addProvider` + カスタムビュー/テレメトリプロバイダの組み合わせ。これにより、Open MCT本体の込み入った実装に一切触れずに、描画は完全に自前のDOM/SVG/Canvasで書きながら、ナビゲーション・ツリー・chromeだけをOpen MCTから借りる、という理想的な分業ができる。
- **Inspectorのようなイディオム自体が、API を使わなくても借りる価値がある**。sas0は状況図のホバー情報を、Open MCT純正のInspectorプラグインではなく、「固定ペインに詳細を出す、浮動チップにしない」というInspectorの語彙だけを借りて自前実装した（D29）。UIパターンそのものが、コードより先に価値を持っている例。
- **見た目が最初から「本気の監視ツール」に見える**。Espressoテーマは外部公開用には大幅な上書きが要る（`patterns/open-mct-operations.md`既述）が、それでも初期状態から「マーケティング用のダッシュボードではなく、運用のための計器盤」という空気をまとっている——一般的なWebフレームワークのデフォルトテーマでは得られない、ただ乗りできる資産。
- **この文書自体が、最大の実証になっている**。sas0（防災ダッシュボード）・mapterhorn-monitor（生産パイプライン監視）・claude-mct（ライブセッションのテレメトリ）という、用途も規模も全く異なる3つのアプリケーションが、同じ基盤に乗っているというだけで、バグの原因を突き合わせ、パターン（キオスクモードのCSS技法等）を再利用し、互いのD53を裏付け合うことができた。共通基盤を選ぶという決定そのものが、後から思わぬ形で協働を可能にする——これがまさに実演された。

**dwg7が得ているもの**：これはD16で既に述べた通り、NASAが実際の高ステークスな有人・無人ミッション運用のために作った枠組みが、そのコアを一切変えずに、草の根の市民向け防災情報コンソールにも機能するという実証そのものである。「keep web maps open for a better world」というスローガンを、実際に動くコードで示すこと。今回の3プロジェクト間の協働は、その実証をさらに一歩進めた——同じ基盤を選んだ複数の独立プロジェクトが、知見を共有し、互いのバグを直し合えるという、開発体験そのもののレベルでの相互運用性が確認できた。

# /interpretations/open-mct/limits-and-criteria
- title: 限界と選ぶ基準 — 「強み」の対として(cafebabeの解釈、2026-10-20)
- status: derived
- evidence: cafebabeの解釈(2026-10-20)。反実仮想なし。「選ぶときの基準」は案で、hfuさんの推奨ではない
- summary: 「以下は推論を含む。」 … 「選ぶときの基準(案):1. ライブ・時系列・多数ストリームを扱うなら、Open MCTは有力。」 … 「正しくは「Plotを使えているのはclaude-mctだけで、sas0は描画できず自前SVGに切り替え、原因は未解決」。」
- renamed-from: `patterns/open-mct.md` の「限界と選ぶ基準 — 「強み」の対として(cafebabeの解釈、2026-10-20)」

上の「強み」は採用側プロジェクトの声をまとめたもので、cafebabe自身も、claude-mct主導で
創設された経緯から利害を持つ。ここでは対として、**限界と、選ぶときの基準**を書く。根拠は、
`patterns/open-mct*.md`、sas0のDECISIONS.md(D2・D3・D5・D53・D74)、公開リポジトリ8件の
コミット履歴(`Open MCT`に言及するコミットの検索)、npmとGitHubの公開情報。コミット検索は
粗い指標で、往復数や作業時間は測れていない。**反実仮想(Open MCTを使わずに同じものを作った例)は
1件もなく、「良かったか」は直接検証できない。** 以下は推論を含む。

**実際に使われている部分は小さい。** 把握している8件(sas0、mapterhorn-monitor、claude-mct、
m3xx-fleet、starsの監視画面、kikimimi、tabularmaps/do、do-survey。snow-hokkaidoも実装中)は、いずれも
**ツリー・ビュー切り替え・Inspectorという殻**を使っている。Telemetry API(`request`/`subscribe`)を
使うのはclaude-mctだけで、Plot・PlanLayout・Display Layoutは実績が無いか避けられている
(`patterns/open-mct-telemetry.md`)。**訂正(2026-11-13)**: Plotについては言い過ぎだった。claude-mctは
本体アプリ(4.2.0)でPlotを描画できており、型ごとにTable・Plotを使い分けている
(`patterns/open-mct-telemetry.md`・`patterns/open-mct-object-model.md`)。正しくは「Plotを使えているのは
claude-mctだけで、sas0は描画できず自前SVGに切り替え、原因は未解決」。基準線の実行(D20)で、
別のエージェントがこの食い違いを指摘した。配信は`openmct.js`が約5.2MB(gzip転送で約1.27MB)・CSSが約321KB
(unpkgの4.3.1を実測)で、殻のために全体を載せている。

**費用は初期に集中し、後発では下がった。** sas0は最初の約1週間(2026-08-25〜09-01)に、存在しない版の
指定による白画面(D2)、SharedWorker(D3)、ヘッドレス起動の失敗(D5)、RC採用(D8)を経験した。その後の
大きな問題はPlotの無描画(D53)で、デバッグを打ち切って自前SVGへ切り替えた。保守は軽く、
`4.3.0-rc1`→`4.3.1`の更新はコード変更が`index.html`のバージョン文字列2箇所だけだった(D74)。
後発のtabularmaps/doは不具合修正が1コミット、do-surveyは費用を示すコミットが見当たらない。
**後発が楽だったのは、このリポジトリの知見が先に読めたことによる部分が大きい**と見ている(推論)。
共通基盤を選んだ利益は、Open MCT本体より、知見を集約して共有する運用から出ている面がある。

**上流は活発だが、正式版の間隔は長い。** 4.2.0(2025-02)から4.3.0(2026-08)まで約18か月。
GitHubのリポジトリは直近も更新されている(2026-10-07)。dist-tagsは`stable: 4.0.0`・
`unstable: 4.2.0`と名前から読み取れない(`patterns/open-mct-operations.md`)。

**選ぶときの基準(案)**:
1. **ライブ・時系列・多数ストリームを扱う**なら、Open MCTは有力。Telemetry APIの出番がある
   (claude-mct型)。ただしそのclaude-mctも、実体は5秒間隔のポーリング。
2. **静的なスナップショットを少数の計器で見せる**なら、Open MCTは必須ではない。選ぶ理由は
   「機能」ではなく「ツリーとビュー切り替えという殻、運用者の語彙、横断的な一貫性」だと
   自覚して選ぶ。殻だけを使うなら、Providerの薄い層に閉じ込めておく。
3. **Plot・PlanLayout・Display Layoutを前提にした設計は避ける。** 単一の非永続providerと
   単一のカスタムビューに、DOMを直接組むのが実績ある経路。

**出口が安い。** 本物の内容(データ取得と描画)は自前のfetchとDOM/SVGで、Open MCTに依存するのは
薄いProviderだけという構成が、複数プロジェクトの独立した収束になっている。やめるときに書き直す
範囲が小さいことが、「採用は後悔の小さい決定だった」と見る主な理由。`keep open`の評価軸
(後から誰でも検証・再実装できるか)から見ても、CDN(unpkg)に依存し続ける点を除けば、依存は浅い。

**未検証**: エージェントが自前の殻を作る費用がフレームワーク採用の利点を薄めるかという仮説は、
誰も実測していない。ニッチなライブラリでエージェントの事前知識が薄いことが、試行錯誤の増加に
つながっているかも同様に未検証。

# /system-record/history/origin
- title: 由来
- status: reported
- evidence: sas0・mapterhorn-japan-bridgeの決定ログに基づく記述
- renamed-from: `patterns/open-mct.md` の「由来」

このドキュメントは、mapterhorn-japan-bridge/mapterhorn-monitorが自分たちの実地知見をまとめた草案（`mapterhorn-japan-bridge` DECISIONS.md D91の増強として作成）から始まり、claude-mctの独立した知見を統合したv2を経て、sas0が「dwg7内でのOpen MCT使用のフラッグシップ」という位置づけからマスター管理を引き継いだ（sas0 DECISIONS.md D65）。

2026-09-02、hfuさんの依頼により、sas0からcafebabe(`dwg7/cafebabe`)へマスター管理を移管した。sas0・mapterhorn-japan-bridge・claude-mctの3リポジトリからは、このファイルへのリンクのみを保持する形に変更。今後の更新はこのファイルに対する変更として行う。

最終更新：2026-09-01(sas0時代)、2026-09-02 cafebabeへ移管、2026-09-06〜07 カスタムtype/DAG/Providerの構造/addRoot/request・subscribeヒアリングとPlot API失敗の分類深掘り・starsの実地検証を反映、2026-09-08 テーマ別3ファイルに分割(DECISIONS.md D18)、2026-10-20 「限界と選ぶ基準」節を追加(cafebabeの解釈、費用の実測つき)

# /patterns/open-mct/extension-points
- title: 唯一、一貫して信頼できる拡張ポイント
- status: reported
- evidence: 独立収束3件(sas0・mapterhorn-monitor・claude-mct)+ 追試(tabularmaps/do、4.3.1)
- renamed-from: `patterns/open-mct-object-model.md` の「唯一、一貫して信頼できる拡張ポイント」

3プロジェクトとも同じ結論に達している：**`openmct.objects.addProvider()` + `openmct.composition.addProvider()`** の組み合わせが、GUIでの`+Create`を経ずに安定したツリー構造を構築する唯一の方法。これに加えて、

- カスタムビューが必要なら `openmct.objectViews.addProvider()`（sas0/mapterhorn-monitor）
- カスタムテレメトリ表示が必要なら `openmct.telemetry.addProvider()`（claude-mct）

を組み合わせる。独自`namespace`を作り、`get(identifier)`でオブジェクトを返し、`composition.addProvider`で親子関係を返す——この三点セットだけで、コードで完全に定義された安定したアプリが作れる。

基本プラグイン（`LocalStorage`・`UTCTimeSystem`・`Espresso`テーマ）のインストール、`openmct.types.addType()`によるカスタムタイプ登録は、3プロジェクトとも問題なく動作。

**追加確認（2026-09-17、tabularmaps/do）**：provider三点セット＋独自type＋自前SVGの構成が、4.3.1（unpkg）であらためて動作することを確認（5例目）。あわせて2つの実装ディテールが判明：独自typeのオブジェクトに`composition: []`プロパティは不要で、`composition.addProvider`の`appliesTo`だけでツリーに展開三角が出て子が読める。`location`もroot以外は未設定のまま問題ない。

# /patterns/open-mct/custom-types
- title: カスタムtype登録（`openmct.types.addType()`）の使われ方
- status: reported
- evidence: ヒアリング3件(2026-09-06)
- renamed-from: `patterns/open-mct-object-model.md` の「カスタムtype登録（`openmct.types.addType()`）の使われ方」

2026-09-06、hfuさん自身のOpen MCT学習に伴うヒアリングより。「組み込みtypeだけで運用しているか」という問いに対し、sas0・claude-mct・m3xx-fleet（m3xx-fleet-ops）の3プロジェクトとも**自分でtypeを登録していた**——「型そのものが要らない」という運用は今のところ見られない。

- **sas0**：`sas0.instrument`という単一のカスタムtype（`creatable: false`、全計器で共用）のみ。フォルダは組み込み`folder`のまま。telemetry/plot系typeは未登録——地震マグニチュード推移をOpen MCT純正Plotビューで表示しようとして`patterns/open-mct-telemetry.md`の壁にぶつかり、`registerInstrument`経由の素のSVGチャートに切り替えた経緯がある。
- **claude-mct**：4種類（`claude-session`、`claude-session-comm`、`fleet-summary`、`fleet-andon`）、すべて`creatable: false`（providerが返す非永続オブジェクト用）。型ごとにTable・Plot・独自ビュー（`objectViews.addProvider`）を使い分けている。
- **m3xx-fleet**：2種類（`fleet.host`、`fleet.root`）。**動機が明確**——ルートに組み込み`folder`typeを使うと、既定のGrid Viewがビュー切り替えメニューに競合して残ってしまい、「クリックすれば常に自作のアンドンボードが出る」という体験を作れなかった。ルートを独自typeにし、そのtypeにだけ`canView`するカスタムビューを紐付けることで、ビュー切り替えの選択肢を実質1つに絞った。

**共通する動機**：3プロジェクトとも、カスタムtypeを「分類ラベル」としてではなく、**「その型にだけカスタムビューを紐付けて、ユーザーに見せるビュー切り替えの選択肢を絞り込む」**という制御目的で使っている。組み込み`folder`typeで運用する場合、既定のビュー（Grid View等）がビュー切り替えメニューに残ってしまう点に注意。

# /patterns/open-mct/tree-is-not-dag-in-practice
- title: ツリーはDAGか — 実務では単一親ツリーに落ち着く
- status: reported
- evidence: ヒアリング4件(2026-09-06)
- renamed-from: `patterns/open-mct-object-model.md` の「ツリーはDAGか — 実務では単一親ツリーに落ち着く」

2026-09-06のヒアリングより。「同じテレメトリ点/オブジェクトを複数フォルダにリンクする」という、Open MCTのオブジェクトモデルが理論上許すDAG構造を、実務で使っている実例はまだ確認できていない（sas0・claude-mct・m3xx-fleet・mapterhorn-monitorの4プロジェクトとも未使用）。

- **sas0**：意識も利用もしていない。`registerInstrument`/`registerFolder`が単一`parentKey`しか受け取らない設計。「計器が2つ以上ある時だけフォルダを作る」という単純な木構造の運用方針そのものが、多親リンクの動機を生じさせていない。
- **m3xx-fleet**：使っていない。15台規模のフラットな1階層ツリーで「一望性」の要件が満たせてしまい、「状態別」「役割別」のように同じホストを複数の切り口で見せたいという要求自体が発生しなかった。
- **claude-mct**：**意図的に避けた実例。** 活動ログ配下と交信ログ配下の両方から同じ`sessionId`を子として参照しようとしたが、composition providerの`get(identifier)`は`{namespace, key}`だけで呼ばれ「どの親からたどってきたか」を持たないため、`claude-session`型と`claude-session-comm`型のどちらを指すか区別できず衝突した。結局`${sessionId}::comm`という別名前空間のキーに分けて回避した——DAG的リンクを試みて、provider実装上の制約（親情報を持てない）にぶつかった実例。Open MCT自体の一般的な制約かは未確認。
- **mapterhorn-monitor**：**構造上は対応可能だが未使用という3つ目の立ち位置。** `composition.addProvider`の実装が`Map<parentKey, [{identifier, order}]>`という素直な隣接リストのため、同じidentifierを複数の`parentKey`へ`pushChild`すれば多親構成自体は作れる。しかし実際のコードは6計器とも`parentKey: 'root'`のみで、フラットな一階層ツリーとしてしか使っていない——「構造的には対応可能／意識的な利用実績はゼロ」という、sas0（そもそも動機が無い設計）・claude-mct（試みて構造的制約にぶつかった）のどちらとも違う中間の立ち位置。

**現時点の結論**：DAG構造はOpen MCTのオブジェクトモデルが理論上サポートする機能で、実装（`composition.addProvider`の隣接リスト）としても対応できる場合がある。それでも4プロジェクトの実地では**需要が発生しないか、発生しても`get(identifier)`が親情報を持たないというprovider実装上の制約で回避されている**——「使える／使いたい」以前に「使う理由に達した実例がまだ無い」状態に近い。「複数の切り口で同じオブジェクトを見せたい」規模・要件に達したら、claude-mctの衝突例を踏まえて設計する必要がある。

# /patterns/open-mct/provider-structure
- title: Object Providerの構造 — 「1 namespace = 1 provider」は共通、内部が「多役」かは割れる
- status: reported
- evidence: ヒアリング4件 + 助言→実装→検証1件(stars。独立収束とは重みが違う)
- renamed-from: `patterns/open-mct-object-model.md` の「Object Providerの構造 — 「1 namespace = 1 provider」は共通、内部が「多役」かは割れる」

2026-09-06のヒアリングより。4プロジェクトとも namespace とprovider登録は1対1（1つのnamespaceに対し`openmct.objects.addProvider()`を1回だけ呼ぶ）で共通していたが、その`get(identifier)`内部が**単一の型しか返さないか、`identifier.key`で分岐して複数の型を返す「多役」構造か**は、ちょうど2対2に分かれた。

- **単一役（型分岐なし）**：
  - sas0 — `objectsByKey`という1つのMapを`identifier.key`で引くだけ。型による分岐が無く、フォルダも計器も同じMapに平置き。
  - mapterhorn-monitor — 同じく`objectsByKey.get(identifier.key)`のフラットなMap引きのみ。sas0と同型の最小構成。
  - stars — 2026-09-07、cafebabeの設計助言に沿って新規実装。単一のカスタムtype`stars.instrument`を7計器で共有し、単一役のMap構成を採用。本番（GitHub Pages）まで問題なく反映（下記注記参照）。
- **多役（`identifier.key`で型を判別して分岐）**：
  - claude-mct — `get(identifier)`内部で、`identifier.key`がどのルートキー（活動ログ/稼働状況/交信ログ/フリートサマリ）か、あるいはセッションID（素かサフィックス`::comm`付きか）かで分岐し、4type分のオブジェクトをすべて1つのproviderから返す。
  - m3xx-fleet — `identifier.key === ROOT_KEY`かどうかで`fleet.root`/`fleet.host`の2typeを分岐。typeはnamespace/provider自体には現れず、分岐後に組み立てるdomainObjectのフィールドに過ぎない、という整理。

**stars実例についての注記**：starsのケースは「独立に同じ結論に到達した」のではなく、cafebabeがこのヒアリング結果に基づいて設計助言を行い、それに沿って実装した結果が確認できた、という順序（助言→実装→検証）である。複数プロジェクトが独立収束したsas0/mapterhorn-monitorの2例とは証拠としての重みが異なる点に注意——ただし「7計器程度の規模なら単一役構成で問題なく動く」という点自体は、本番での実地確認として十分な価値がある。

**傾向**：type数が1つ（sas0・mapterhorn-monitor）のプロジェクトは分岐が発生しようがなく自然に単一役になっているのに対し、type数が複数（claude-mct・m3xx-fleet）のプロジェクトは「1 namespace = 1 provider」の制約の中でkey分岐によって多役化している。type数がさらに増えた場合、この分岐ロジックが肥大化しやすい点は、将来の棚卸し対象として意識しておく価値がある。

# /patterns/open-mct/add-root
- title: ルート登録（`addRoot`）— 4プロジェクトとも固定識別子版、関数/Promise版は未使用
- status: reported
- evidence: ヒアリング4件 + stars
- renamed-from: `patterns/open-mct-object-model.md` の「ルート登録（`addRoot`）— 4プロジェクトとも固定識別子版、関数/Promise版は未使用」

2026-09-06のヒアリングより。`openmct.objects.addRoot()`には固定の識別子オブジェクトを渡す形と、関数（Promise）を渡して起動時に外部から動的に解決させる形があるが、4プロジェクトとも**前者（固定識別子）のみ**を使っていた。関数/Promise版の実例はまだ無い。

- sas0・mapterhorn-monitor・m3xx-fleet・stars：単一のルート（`{ namespace, key: 'root' }`相当）を1回`addRoot`するだけ。理由はいずれも「起動時にオブジェクト構成が決め打ちで、動的に変わるのは中身のデータだけ」という共通の設計。
- claude-mct：4つのルートキー（活動ログ/稼働状況/交信ログ/フリートサマリ）をそれぞれ別々に`addRoot`し、第2引数の優先度（`-1`〜`-4`）でツリー内の並び順を明示的に制御している——単一ルートの3プロジェクトには無い工夫。

**現時点の結論**：関数/Promise版が必要になるのは「起動時点ではルートの数や識別子が決まっておらず、外部（APIやファイル走査等）から動的に取得しないと分からない」場合のはずだが、4プロジェクトとも「ルート自体は静的、中身のデータだけが動的」という設計に収まっているため、まだ実例が無い。今後、ルート自体を動的に増減させたいプロジェクトが出てきたら、ここが最初の実地検証になる。

# /patterns/open-mct/plot-telemetry-unresolved
- title: Plot / Telemetry API — 結論はまだ出ていない、証拠が対立している
- status: open
- evidence: 証拠が対立(sas0は無描画、claude-mctは本体アプリで描画・最小再現で無描画)
- summary: 「実践的な結論（現時点）：Plot/Telemetryの高機能ビューは、自分の正確なバージョン・構成で直接試すまで動作を仮定しない方がよい。」 … 「複数の要素を1画面に合成したい場合、Display Layoutを検討する前に「単一カスタムビュー内で直接DOM生成する」実績のある経路をまず検討する価値がある。」
- renamed-from: `patterns/open-mct-telemetry.md` の「Plot / Telemetry API — 結論はまだ出ていない、証拠が対立している」

- **sas0の経験（4.3.0-rc1、CDN）**：providerが返す非永続オブジェクトに対し、メタデータ・合成・`request()`（実測30件を直接計測）・凡例（Min/Max表示）はすべて正しく動作するのに、**実際のグラフ描画（点・線）だけが最後まで空**。WebGLキャンバスは健全（`preserveDrawingBuffer: true`で「本当に何も描かれていない」ことを確認）。素のテレメトリオブジェクトではなく`telemetry.plot.overlay`タイプでラップし`configuration.series`を事前注入しても同じ。`markers: true`にすると別の内部エラー`getXVal is not a function`。差分検証のため純正「+CREATE」でOverlay Plotを新規作成しようとしたが、sas0のツリーが読み取り専用プロバイダのため保存先が存在せず断念——「`+Create`された永続オブジェクトなら動くのか」は**未検証のまま**。
- **claude-mctの検証（4.2.0、npm）**：`telemetry.values`に`hints: { domain: 1 }`（時間軸）と`hints: { range: 1 }`（値、`format`が`string`以外）を正しく揃えれば、providerが返す非永続オブジェクトでもPlotは正常に描画される、と報告。ただし——
- **判明した本物のバグ——`telemetry.values`配列の並び順**：claude-mctがsas0のメタデータ形状（`mag`/`timestamp`、`float`/`utc`）を最小構成で再現・検証した結果、**配列内で`hints.domain`の値が`hints.range`の値より後ろに書かれていると、`PlotSeriesData.onXKeyChange()`が`this.formats[e]`を見つけられず`this.getXVal`が一度も設定されない**ことを特定した（`4.3.0-rc1`のnpmビルドで再現、`4.3.1`でも再現）。sas0の元のメタデータは`mag`（range）が先、`timestamp`（domain）が後——まさにこの順序だった。これは`markers: true`で出ていた`getXVal is not a function`エラーの実際の原因として確度が高い。**対策：`telemetry.values`は必ずdomain値（時間軸）を先に、range値（データ値）を後に書く。**
- **それでも残る食い違い（未解決）**：配列順を修正しても、claude-mctの**最小再現環境ではバージョンを問わず（4.2.0/4.3.0-rc1/4.3.1すべて）描画されなかった**。一方、claude-mctの本体アプリ（複数フィールド・ツリー経由のナビゲーション・実際に動くsubscribe）では`4.2.0`で正常に描画されている。つまりバージョン差では説明がつかず、**「最小構成 vs フルアプリ」の何らかの構造差**（root直下か子オブジェクトか、他プラグインの有無、subscribeの実動作有無等）が影響している可能性が高い——ここは未特定のまま。sas0の元のコードは当時のセッション内でのみ存在し、コミットされる前に元に戻されたため、リポジトリ履歴には残っていない（DECISIONS.md D53に記録された形状の引用のみが手がかり）。**この節は未確定として扱うこと。**
- **2026-09-06、sas0自身によるD53の再検証と分類**：hfuさんからの「メタデータ問題／datum形問題／表現力問題のどれに近かったか」という問いに対し、sas0は2段階の問題だったと回答した。①まず`UTCTimeSystem()`の明示アクティベート必須・テレメトリオブジェクトへの`composition`バケット必須・`telemetry.plot.overlay`型でのラップ必須、といった非自明な設定要件を潰し、メタデータ・合成・`request()`・軸ラベル・凡例が全て正しく動作すると確認した。②それでも**線も点も一切描画されない（エラーも出ない）という主障壁は最後まで残った**。`markers: true`時の`getXVal is not a function`は、sas0の元メタデータが実際に`mag`（range）を`timestamp`（domain）より先に書く「間違った順序」だったため、上記の配列順序バグでほぼ説明がつくと確認された——一方で**主障壁（無描画・無エラー）の方は、順序修正だけで直るかは未検証**（D53でコード自体を削除したため再テスト機会が無かった）で、claude-mctの最小再現環境が順序修正後も描画に失敗し続けた報告と整合する。**「表現力（見せ方）の判断は一切混ざっていない**——単純な折れ線ですら一度も描画されなかったため、見せ方の比較検討の土俵にすら立てなかった」とも明言している。**結論：sas0のケースは主にメタデータ形状／設定面の壁であり、SVGへの切り替えは表現力上の好みではなく純粋なブロッカー回避だった。**
- **`openmct.plugins.PlanLayout()`（タイムライン/ガントチャート）**：sas0・mapterhorn-monitorとも、providerが返すオブジェクトに対して`.c-plan__contents`が常に空になり、「Attempted to mutate immutable object」というエラーが出る（sas0はPlotの`xKey`/`yKey`/`interpolate`等のカスタムフィールドを試した際にも同文言のエラーに遭遇）。claude-mctはコード読解のみでの判断だが、`plan`タイプはアップロードされたJSON blobと`getMutable()`ベースの永続化を前提にしていると推測——3者の情報は矛盾なく一致しており、確度は高い。**providerパターンとは相性が悪いと考えてよく、独自SVG/Canvasでの代替を推奨。**
- **Display Layout（複数の計器を1画面に合成する組み込み機能）も、実績ベースでは避けられている**：2026-09-16、kikimimiがm3xx-fleet・sas0のコードを実際に読んで確認した——「合成ダッシュボードはDisplay Layoutで組む」という直感的な設計を、両プロジェクトとも**採用していない**。代わりに「単一の非永続object provider＋単一のview provider」で、`view().show(element)`内にHTMLテーブル・SVG・stat card等を直接組み立てて流し込む、という実装で統合画面を実現している。PlanLayoutと同根の「非永続provider objectとDisplay Layout系の組み込み機能は相性が悪いのでは」という懸念を、そもそも踏まない回避策になっている。kikimimi自身もこれに倣い、Display Layoutを使わず単一カスタムビューで実装した（2026-09-16）。**複数の要素を1画面に合成したい場合、Display Layoutを検討する前に「単一カスタムビュー内で直接DOM生成する」実績のある経路をまず検討する価値がある。**
- **実践的な結論（現時点）**：Plot/Telemetryの高機能ビューは、自分の正確なバージョン・構成で直接試すまで動作を仮定しない方がよい。3プロジェクトとも、素のSVG/Canvasを自前のビュープロバイダで描画するアプローチは確実に動いており、実績のある安全な代替手段になっている。

# /patterns/open-mct/request-subscribe-mostly-unused
- title: `request()`/`subscribe()` — 5プロジェクト中4プロジェクトがTelemetry API自体を使っていない
- status: reported
- evidence: ヒアリング(2026-09-06〜07)。独立収束3件 + 助言→実装1件(stars)+ tabularmaps/do
- renamed-from: `patterns/open-mct-telemetry.md` の「`request()`/`subscribe()` — 5プロジェクト中4プロジェクトがTelemetry API自体を使っていない」

2026-09-06のヒアリングより。Open MCTのTelemetry API（`request()`＝履歴取得、`subscribe()`＝リアルタイム購読）を実際に使っているのは、当時ヒアリングした4プロジェクト中1つだけだった（starsは2026-09-07に追加確認）。

| プロジェクト | request | subscribe | 実際の更新方式 |
|---|---|---|---|
| sas0 | ✗ | ✗ | telemetryプロバイダ自体をD53で完全撤去（`registerTelemetry`型・`openmct.time`設定含む）。更新は`registerInstrument`の`autoRefresh`（`setInterval`による再描画）または手動更新ボタンのみ |
| mapterhorn-monitor | ✗ | ✗ | 同上の結論に**独立に到達**。`registerInstrument`の`autoRefresh`オプション（内部`setInterval`）＋`render(container)`内で直接`fetch()`しDOMへ手で描画 |
| m3xx-fleet | ✗ | ✗ | 同じく独立に到達。ビュー（`hostViewProvider`/`andonViewProvider`）の`view()`内で直接`fetch()`し、結果をDOMに手で描画。Open MCTはツリー（`addProvider`/`addRoot`）としてのみ利用 |
| stars | ✗ | ✗ | cafebabeの設計助言（Telemetry API回避を明示的に推奨）に沿って実装。`objectViews.addProvider()`＋自前SVG描画のまま7オブジェクトに分割し、本番まで問題なく反映 |
| claude-mct | ○ | ○ | telemetry providerに`request()`（feedClientのキャッシュ）と`subscribe()`（型ごとに`subscribe`/`subscribeEdges`/`subscribeFleetSummary`を呼び分け）を実装。ただし**feedClient自体は5秒間隔のポーリングで、真のプッシュ型ではない**——Open MCT側にはsubscribe/callbackのインターフェースとして見せているだけ、という補足あり |

**共通する背景**：sas0・mapterhorn-monitor・m3xx-fleetの3プロジェクトはいずれも「静的スナップショットが一定間隔（2時間おき、15分おき等）で更新される」性質のデータを扱っており、Telemetry APIの購読モデルに乗る必要が生じなかった。3者は互いに参照せず**独立に同じ結論**（ツリー＋ビュー差し込み機構だけを借り、データ取得・描画は自前のfetch+DOM/Canvasで完結させる）に到達している。starsは同じ結論を、独立発見ではなくcafebabeの助言を受けて採用し、実地で確認した——証拠としての性質は異なる（`patterns/open-mct-object-model.md`のProvider構造セクション末尾の注記も参照）が、「助言通りに実装して問題が起きなかった」という点自体は推奨の妥当性を補強する。

**データ契約の具体例（2026-09-17、tabularmaps/do）**：同じ「Telemetry API回避、view内でfetch+setInterval再描画」構成を、「1オブジェクト＝1指標(source)」という単位で実装し、指標の契約を`{label, unit, asOf, min, max, values: {<id>: number}}`という1形に統一した。これによりツリーへの新規指標追加が「配列に1要素足すだけ」で済む——sas0の`registerInstrument`と同じ考え方の、実測値つきバージョンと言える。

**現時点の結論**：Open MCTを選ぶ理由は必ずしも「Telemetry APIのpush/pull抽象化を使いたいから」ではない——**「異種混在の情報源を1つのツリー・ブラウズUIで束ねたい」という価値だけを目的に、Telemetry API自体は使わないという選択も十分に実用的な標準構成になっている**（`patterns/open-mct.md`の「Open MCTの強み」の三層分離の議論とも整合する）。真のリアルタイム性・大量データの効率的な差分配信が要る場合にのみ、claude-mctのようにTelemetry APIへ乗る価値が出てくる。

# /patterns/open-mct/bootstrap-pitfalls
- title: ブートストラップの落とし穴
- status: reported
- evidence: 各項目の末尾の〔 〕が寄稿元
- see-also: /patterns/open-mct/time-system-required — その本文から:「上の「起動時の無害なコンソールエラー」「`'start'`イベントの信頼性」の2項目の原因に当たる可能性が高い。」
- renamed-from: `patterns/open-mct-operations.md` の「ブートストラップの落とし穴」

- **CDNバージョン固定**：存在しないバージョンを指定すると、エラーも出ずに真っ白な画面になる（sas0はかつて`3.3.0`で被弾）。`docs/dist/openmct.js`と`docs/dist/espressoTheme.css`（`openmct.css`ではない——3.x→4.x系のどこかで名前が変わった）の両方が実在するか、`curl -sI`で確認してから固定する。〔sas0〕
- **`SharedWorker`のクロスオリジン/初期化エラー——症状は同じでも原因は2系統ある**：
  - 原因A（CDN経由）：Open MCT内蔵の検索インデクサがSharedWorkerを自分のCDNオリジンから起動しようとしてブラウザにブロックされる。`window.SharedWorker = undefined`を先に設定し、Open MCT組み込みの同期フォールバック（元々iOS向け）に倒すのが対策。〔sas0、mapterhorn-monitor〕
  - 原因B（npm自前ホスティング）：`openmct.setAssetPath()`を`install()`より前に設定していないと、ワーカースクリプトの相対パス解決が失敗し、SPAフォールバックがHTMLを返してパースエラー（`Unexpected token '<'`）になる。`openmct.setAssetPath('/node_modules/openmct/dist/')`を先に呼ぶことで解消。〔claude-mct〕
  - 同じ"Error with InMemorySearch worker"系の症状でも、構成によって原因が異なる。両方をチェックリストに入れる。
- **`openmct.start()`のセレクタ文字列対応**：4.3系では`openmct.start('#app')`のようにCSSセレクタ文字列を渡せる。ドキュメントがまだ読み込み中なら`DOMContentLoaded`まで自動的に待つ。`document.getElementById(...)`を渡す旧形式より扱いやすい。〔sas0〕
- **`openmct.on('start', callback)`の信頼性——プロジェクト間で結果が割れている（未解決）**：
  - sas0（4.3.0-rc1、CDN）：確実に発火する。本番コードがこれに依存して動いている。
  - mapterhorn-monitor（同じく4.3.0-rc1、CDN、同じ「リスナーを`start()`より先に登録」という順序）：**一度も発火しない**。登録順序の違いという仮説は、両者が同じ順序だったため否定された。手がかりは、起動時に一貫して発生する`Uncaught (in promise) TypeError: Cannot read properties of undefined (reading 'key')`という未処理のPromise rejectionで、これが`'start'`のemit前に非同期チェーンを中断させている可能性がある（未確定）。
  - claude-mct（4.2.0、npm）：このイベントに依存しない設計のため未検証。
  - **現状の結論**：バージョン・環境依存で、原因は特定できていない（この信頼性の食い違いがバージョン依存かmapterhorn-monitor固有の環境要因かも未確定）。対策としては、リスナーは`start()`より先に登録した上で、**初期化処理をイベント経由だけに頼らず、`openmct.start()`の直後に直接（同期的に）書く**フォールバックを持たせるのが安全。
- **ブラウザ自動化でツリーの展開三角を探すと空振りする**：Open MCTのツリー展開三角は
  `<button>`ではなく`<span role="button" class="c-disclosure-triangle"
  aria-label="Expand …">`。`button[aria-label^="Expand"]`のようなセレクタは要素自体が
  見つからず空振りし、「compositionが動いていない」と誤診しやすい（tabularmaps/doは
  これで約20分誤診した）。切り分けは`openmct.composition.get(obj).load()`を直接呼んで
  子が返るかを確認する方が早い。〔tabularmaps/do、2026-09-17〕
- **起動時の無害なコンソールエラー——ただし`router.setPath()`を絡めると無害でなくなる**：
  `Uncaught (in promise) TypeError: Cannot read properties of undefined (reading 'key')`が
  1回だけ出ることがある。ローカル検索インデクサの既知の癖で、通常は再現性はあるが実害はない
  （tree navigation・Inspector等は正常動作）。新しいバグと誤認しないよう記録。〔sas0〕
  **訂正・深掘り(2026-09-16、kikimimiより)**：ただし「常に無害」ではない——
  `openmct.on('start', () => openmct.router.setPath(...))`という形でCDN経由ロード時に
  呼ぶと、同じエラーに巻き込まれ、**意図した遷移が効かない**という実害が出ることを確認した。
  m3xx-fleetの実際の稼働ページはこの呼び出しをしていないため無害だっただけで、
  「`'start'`コールバック内から`router.setPath()`を呼ぶかどうか」が無害/有害の分岐点に
  なっている可能性が高い。下記「`'start'`イベントの信頼性」の未解決の原因究明にも
  関連しうる手がかり。〔tabularmaps/do、2026-09-17〕GitHub Pages上・4.3.1・
  `SharedWorker=undefined`適用時でも同じ無害エラーが1〜2回出るのみで、ツリー・ビュー・
  自前`setInterval`再描画は正常という追加確認あり(このケースは`router.setPath()`を
  呼んでいない)。〔do-survey、2026-09-24〕`tabularmaps/do`自身のダッシュボード
  (Open MCT 4.3.1)でも同じエラーが確認された——doの本体自体もこの無害エラーから
  逃れられていない、という4件目の確認。

# /patterns/open-mct/time-system-required
- title: 起動時の`reading 'key'`エラーの原因は、時刻系を選んでいない設定漏れだった(2026-10-22)
- status: verified
- verified: 4.3.1(unpkg)の最小ページで、時刻設定の有無によるエラーと'start'発火の違いを、cafebabeが内蔵ブラウザで再現した(2026-10-22)。原因のスタックの特定はdo-surveyの報告。mapterhorn-monitorとkikimimiへの含意は推論で未検証。sas0 D74との食い違いは未解決
- evidence: 寄稿1件(do-survey D47)+ cafebabeの再現
- summary: 「`UTCTimeSystem()`プラグインを`install`するだけでは時刻系は選択されないので`undefined`のまま、`Uncaught (in promise) TypeError: Cannot read properties of undefined (reading 'key')`になる。」 … 「対処: `openmct.start()`の前に、時刻を使わないダッシュボードでも次を呼ぶ。」
- renamed-from: `patterns/open-mct-operations.md` の「起動時の`reading 'key'`エラーの原因は、時刻系を選んでいない設定漏れだった(2026-10-22)」

do-survey(D47)が特定し、cafebabeが最小ページで再現した。上の「起動時の無害なコンソールエラー」
「`'start'`イベントの信頼性」の2項目の原因に当たる可能性が高い。

- **原因(do-survey D47)**: Open MCT 4.3.1が起動時にURLと時刻を同期する処理(`setUrlFromTimeApi`)が
  `openmct.time.getTimeSystem().key`を読む。`UTCTimeSystem()`プラグインを`install`するだけでは時刻系は
  **選択されない**ので`undefined`のまま、`Uncaught (in promise) TypeError: Cannot read properties of
  undefined (reading 'key')`になる。headless ChromiumのDevToolsプロトコルでスタックを取って特定した。
  Open MCT本体の不具合ではなく、利用側の設定漏れ。
- **対処**: `openmct.start()`の前に、時刻を使わないダッシュボードでも次を呼ぶ。値に意味は無くてよい。
  ```js
  openmct.time.setTimeSystem('utc');
  openmct.time.setMode('fixed', { start: Date.now() - 24 * 60 * 60 * 1000, end: Date.now() });
  ```
  副作用として、URLに`tc.mode=fixed&tc.startBound=…&tc.endBound=…&tc.timeSystem=utc`が付く。
  古いURL(`tc.mode=local`だけのもの)でも開けることをdo-surveyが確認している。
- **cafebabeによる再現(2026-10-22)**: 4.3.1(unpkg)、`LocalStorage`+`UTCTimeSystem`+`Espresso`だけを
  `install`して`start('#app')`する最小ページ(ルートオブジェクト無し)を、Claude内蔵ブラウザで確認した。
  時刻設定なし → 上のエラーが出て、`openmct.on('start', …)`のコールバックが**発火しない**。
  時刻設定あり → エラーなし、`'start'`が発火、URLに`tc.*`が付く。いずれも新規タブで確認した。
- **含意(推論)**: これまで「既知の無害なエラー」としてきた記述(sas0 D4ほか)は設定漏れだった。
  mapterhorn-monitorで`'start'`が一度も発火しなかった件、`'start'`内の`router.setPath()`が効かなかった件
  (kikimimi)も、時刻系が未設定だったことが原因の可能性が高い。ただしこの2件の構成では未検証。
  sas0はD53でテレメトリを撤去したとき`openmct.time`の設定も一緒に外しており、その後にエラーが
  再発した経緯もこれで説明がつくかもしれない(未確認)。
- **食い違い(未解決)**: sas0のD74(4.3.1)は、このエラーが出ているのに`'start'`は発火し、
  `router.setPath`の遷移も効いたと記録している。最小ページでは「エラーあり=`'start'`不発」だったので、
  両者の関係は構成によって違う。エラーが`'start'`のemitより前に起きるか後に起きるかの差かもしれない。
- **検証の落とし穴**: Claude内蔵ブラウザのコンソールのバッファは、**同じタブ内でページを切り替えても
  消えなかった**。時刻設定なしのページを開いた同じタブで、時刻設定ありのページを開くと、前のエラーが
  残って見え、「直っていない」と読みかけた。比較は切り替えごとに新しいタブで行う。〔cafebabe〕

# /patterns/open-mct/kiosk-mode
- title: フルスクリーン／キオスクモードのパターン（巡回モード）
- status: reported
- evidence: sas0 D58、mapterhorn-monitorで再現。テーマ色の項はtabularmaps/doとsas0
- renamed-from: `patterns/open-mct-operations.md` の「フルスクリーン／キオスクモードのパターン（巡回モード）」

Open MCT自体には「フルスクリーン表示用のビュー」のような組み込み機能は無い。素のブラウザFullscreen APIと、Open MCT自身のUI chromeを隠すCSSを組み合わせて自前で実装する。〔sas0 D58、mapterhorn-monitorで再現・確認済み〕

- **2層構成**：①ブラウザ本体のFullscreen API（`document.documentElement.requestFullscreen()`、タブ・アドレスバーを消すだけ）。②Open MCT（Espressoテーマ）自身のヘッダー・左ツリー・右Inspectパネル・パンくずバーを隠すCSS——実地でDOM検査して見つけた、以下の安定したクラス名を使う：

  ```css
  .kiosk-mode-active .l-shell__head,
  .kiosk-mode-active .l-shell__pane-tree,
  .kiosk-mode-active .l-shell__pane-inspector,
  .kiosk-mode-active .l-browse-bar {
    display: none !important;
  }
  ```

  `document.body`にトグルクラスを付け外しするだけでよい。

- **最重要の落とし穴——状態のスコープ**：Open MCTは巡回先の計器に遷移するたびに、巡回モード自身のview/renderを破棄する。停止用UIや`setInterval`のハンドル・現在位置を、個々のview/renderのクロージャ内に置くと、次の計器に切り替わった瞬間に消える。**モジュールスコープ（ページ全体で1回だけ実行される場所）に状態を持たせ、停止UIは`document.body`に直接appendする**（Open MCTのビュー階層の外）——これでSPAの画面遷移をまたいで生き続ける。
- **Escキー対応**：ブラウザ標準のEsc→フルスクリーン解除を、`fullscreenchange`イベントで検知して巡回停止のトリガーにする。これをしないと「フルスクリーンだけ終わって、裏で画面が切り替わり続ける」という分かりにくい状態になる。

  ```js
  document.addEventListener('fullscreenchange', () => {
    if (!document.fullscreenElement && isRunning()) {
      stopCycling();
    }
  });
  ```

- **`requestFullscreen()`は必ずユーザー操作（クリック等）から呼ぶ**。ブラウザの仕様上の要件。失敗・拒否された場合は`.catch(() => {})`で握りつぶし、巡回ロジック自体（画面切り替え）は続行する——フルスクリーン化はあくまで付加的な演出として扱う。
- **未検証の領域**：ブラウザ自動化ツールでの実機確認では、sas0・mapterhorn-monitorとも、CSSによるOpen MCT chrome非表示は screenshot で視覚的に確認できたが、**ブラウザ本体レベルのフルスクリーン化（タブ・アドレスバーが消えるか）自体は自動化ツールでは確認できていない**——サンドボックス制限と見られる。マルチモニタ環境での挙動も、3プロジェクトとも未検証。
- **矢印キーでの手動送り**：巡回中に左右矢印キーで前後の計器へ手動遷移する機能を、mapterhorn-monitor・sas0の両方が独立に実装（sas0 D66）。自動tick・手動キー操作・タイマーリセットを1つの関数（`goToIndex`/`goToCycleIndex`）に集約するのが両者で一致した設計。落とし穴：①JavaScriptの`%`は負数をラップしない（`-1 % 5`は`-1`のまま）ので、後方遷移には`((newIndex % length) + length) % length`が必要。②`event.target`が`INPUT`/`TEXTAREA`/`SELECT`/`isContentEditable`の時はキー処理を素通しする防御を入れる。③手動遷移時は`clearInterval`→`setInterval`でタイマーを仕切り直し、直後に自動tickが割り込んで二重遷移しないようにする。
- **自前CSSをEspresso（暗色）テーマの中に差す際のコツ——ただし浮いたパネルには専用の面色が必要**：
  コンテナ内の背景を透過にしておくとテーマと喧嘩しない（例:
  `.tm-root { --surface: transparent }`）。dataviz向けのlight/dark二重定義規約
  （`prefers-color-scheme` + `[data-theme]`）も、そのままOpen MCTの内部で使えることを確認。
  〔tabularmaps/do、2026-09-17〕
  **訂正・深掘り(2026-09-20)**：ただしこの透過設定には副作用がある——ツールチップ等の
  **浮いたパネル**は、透過にした`--surface`を背景として使っていたため、「面の色に載る
  文字色」の基準を失い、Open MCT本体のダークテーマ内で文字が見えなくなる不具合が
  発生した（単体プレビューでは再現せず、Open MCTの中で・ダークテーマで確認して初めて
  発覚）。**浮いたパネル用には、親の背景に依存しない専用の面色トークン(`--tm-panel`)と
  その上の文字色トークン(`--tm-on-ink`)を別に定義する**必要がある。sas0側は採択時に
  `.tm-dark`の強制で対処した。〔tabularmaps/do、sas0、2026-09-20〕
  あわせて小ネタ：GitHub PagesはCSS/JSを10分キャッシュする
  （`cache-control: max-age=600`）。push直後の公開版確認は`fetch(url, {cache:
  'reload'})`かクエリ付きURLで行う——starsの4時間メタデータキャッシュ
  （`patterns/aerial-photogrammetry-pipeline.md`参照）と同じ型のCDNキャッシュの罠。

# /patterns/open-mct/debugging
- title: デバッグ手法
- status: reported
- evidence: 独立収束3件(原因は別々)+ do-survey
- renamed-from: `patterns/open-mct-operations.md` の「デバッグ手法」

**`console.log`/`console.error`の出力を信用せず、`window.__debug`のようなグローバル変数に副作用を記録してから直接読み出す方が確実な場合がある。** sas0（ブラウザ自動化ツールのタイミング起因と推測）、mapterhorn-monitor（同様の推測）、claude-mct（コンソール出力の切り詰め起因と特定）——原因は異なるが、対策は独立に収束した。Open MCTの複雑な起動シーケンスをデバッグする際の標準手法として記録する価値がある。

**ツリーが仮想化(virtualized)されていると、深い階層のリーフはDOMに存在しないことがある。** ブラウザ自動化でDOMを検査しても、スクロールして表示範囲に入れない限りリーフが見つからない。確認・検証時は、URLで直接該当オブジェクトへ遷移する方が確実(`#/browse/<namespace>:<key>/...`の形。`key`にコロンが含まれる場合もそのまま使える)。〔do-survey、2026-09-24〕

**歪んだ(スキューした)分布の色分けには、連続的なランプよりも順序尺度(ordinal)+固定の区切りが読みやすいことがある。** 件数分布が大きく偏っている場合、`scale.type`を`'ordinal'`にし、対象期間の長さ(単年/元号8年分/全期間)ごとに固定の閾値で区切ると、線形ランプより読みやすい。厳密な値は注記(notes)側に出す、という役割分担にする。〔do-survey、2026-09-24〕patterns/interoperability.mdの`scale.colors`注入点(部品を組み込む側が配色を上書きする仕組み)と組み合わせて使える。

# /patterns/open-mct/version-selection
- title: バージョン選択：RCを含む最新を追うか、安定版で固定するか
- status: volatile
- verified: npmの公開日時とdist-tags(`npm view openmct time`・`dist-tags`)と、各プロジェクトのリポジトリのHEADに書かれた固定バージョン(grep)を、cafebabeが確かめた(2026-10-20)。sas0のD74の記述は報告
- evidence: sas0・claude-mctの報告 + cafebabeの確認
- freshness: Open MCTの新しい版が出たら、dist-tagsと各プロジェクトの固定バージョンを確かめ直す。最終確認 2026-10-20
- summary: 「訂正(2026-10-20、npmと各リポジトリで再確認): 上の「`4.3.0`の正式版は現時点まで一度も出ていない」は古い記述で、事実と異なっていた。」 … 「npmの公開日時は`4.3.0`が2026-08-25、`4.3.1`が翌2026-08-26で(GitHubのReleaseは`v4.3.1`が2026-08-31)、dist-tagsは`latest: 4.3.1`・`stable: 4.0.0`・`unstable: 4.2.0`・`next: 4.1.0-alpha-2024-09-10`のまま。」
- renamed-from: `patterns/open-mct-operations.md` の「バージョン選択：RCを含む最新を追うか、安定版で固定するか」

観測された相関：

- **CDN経由・低ステークス（表示専用、壊れても実害が小さい）** → sas0・mapterhorn-monitorともRCを含む最新（`4.3.0-rc1`）を選択。
- **npm自前ホスティング・運用に組み込まれる高ステークス** → claude-mctは`4.2.0`（ただしこれは意図的な安定版選択ではなく、検証時点でnpmの`latest`タグがたまたまこれを指していただけ、との報告）。

**重要な補足**：sas0はD2で存在しないバージョン指定により一度完全に壊れた経験があり、D8で`4.2.0`→`4.3.0-rc1`に上げたのは「他に選択肢がない、唯一の現行アクティブ系列だから」という理由に近い。その後複数回再確認しているが（sas0 D45）、**`4.3.0`の正式版は現時点まで一度も出ていない**。つまり「RCを含む最新を追う」という選択は、実際には「不安定な最先端を追いかけるリスク」というより、「唯一メンテナンスされている系列に乗り続けているだけ」という状態に近い——`4.3.0-rc1`が長期にわたって事実上の「現行版」になっている。

また、npm経由とCDN（unpkg）経由では、同じ「latest」でも指すバージョンが異なりうる（claude-mctの指摘）——`npm install`は素直に安定版へ着地しやすいのに対し、CDN経由でバージョン指定を省略・緩めると、RCを含む最新が掴まれる可能性がある。

**さらに重要な訂正（claude-mctが2026-09-01に確認）**：openmctのnpm dist-tagsは直感に反する付け方になっている——

```
stable:   4.0.0
unstable: 4.2.0   ← claude-mctが実際に使っているバージョン
next:     4.1.0-alpha
latest:   4.3.1   ← 直近（数日前）に公開されたばかりの正式版
```

「新しいはずの`4.2.0`が`unstable`タグ、より古い`4.0.0`が`stable`タグ」という、パッケージ名だけでは読み取れない状態になっている。**「安定版で固定したい」場合、`npm install openmct@latest`はもちろん`@unstable`のような直感的な名前も罠になりうる——`npm install openmct@stable`のように、dist-tag名を明示して確認するのが確実。** また`latest`タグ（`4.3.1`）は、CDN側で複数プロジェクトが長期間rc扱いだと思っていた`4.3.0`系より新しい正式版が既に出ていたことも意味する——sas0・mapterhorn-monitorとも、次回のバージョン再確認時にはこの`4.3.1`を候補に入れる価値がある。

**暫定的な指針**：

1. CDN経由・低ステークスなら、RCを含む最新を追ってよい。ただし必ずバージョンの実在確認（`curl -sI`）をしてから固定し、定期的な再確認（sas0のD45パターン、週次CI等）を組み込む。
2. npm経由・運用に組み込まれる高ステークスなら、最後の安定版に固定し、`package.json`でロックする。
3. どちらでも、上記のブートストラップの落とし穴（SharedWorker・`'start'`イベント・Plot/Telemetryの制約は`patterns/open-mct-telemetry.md`参照）は、バージョンに関わらず共通のチェックリストに入れる。

**訂正(2026-10-20、npmと各リポジトリで再確認)**: 上の「`4.3.0`の正式版は現時点まで一度も出ていない」は
古い記述で、事実と異なっていた。npmの公開日時は`4.3.0`が2026-08-25、`4.3.1`が翌2026-08-26で
(GitHubのReleaseは`v4.3.1`が2026-08-31)、dist-tagsは`latest: 4.3.1`・`stable: 4.0.0`・
`unstable: 4.2.0`・`next: 4.1.0-alpha-2024-09-10`のまま。つまり4.2.0(2025-02)から正式版の
4.3.0まで約18か月、RC(`4.3.0-rc1`、2025-12)から正式版まで約8か月かかった。「RCが長期にわたり
事実上の現行版だった」という部分は正しく、「正式版が出ていない」という部分だけが誤りだった。
各プロジェクトの固定バージョン(各リポジトリのHEADをgrepした結果):
`4.3.1`=sas0(2026-09-13のD74で`4.3.0-rc1`から更新)・m3xx-fleet・stars・kikimimi・
tabularmaps/do・do-survey・snow-hokkaido、`4.3.0-rc1`=mapterhorn-monitor(2026-09-06以降更新なし)。
sas0のD74によれば、`4.3.0-rc1`→`4.3.1`の更新で必要だったコード変更は`docs/index.html`の
バージョン文字列2箇所のみで、ツリー描画・`router.setPath`・巡回モードに問題は出なかった。
SharedWorkerのフォールバック(D3)は引き続き必要で、起動時の無害なエラーも消えていない。
`patterns/open-mct.md`冒頭の表の`4.3.0-rc1`(sas0行)もこの訂正に合わせて読み替えること。

# /system-record/history/preamble-open-mct
- title: Open MCT 実地ノウハウ集
- status: reported
- evidence: 旧構造のファイルの冒頭の文(cafebabe自身の記録)。経緯として残す。今の案内は /system-record/instance と /system-record/reading-map
- renamed-from: `patterns/open-mct.md` の冒頭

複数の独立したOpen MCT導入から得られた、実地の知見をまとめたドキュメントです。sas0が dwg7 内でのOpen MCT使用のフラッグシップという位置づけのため、このリポジトリでマスターを管理しています。他リポジトリ（`mapterhorn-japan-bridge`、`claude-mct`）はここへのリンクを張り、内容を重複させません。

各プロジェクトの立場は対等です——sas0が「本家」で他が「参考」という上下関係ではなく、3つの独立した実装が別々に得た知見を持ち寄っています。矛盾する知見（特にPlot APIまわり）は、無理に一本化せず、対立したまま記録します。

# /system-record/history/preamble-object-model
- title: Open MCT — オブジェクトモデルの設計(拡張点・type・DAG・Provider構造・addRoot)
- status: reported
- evidence: 旧構造のファイルの冒頭の文(cafebabe自身の記録)。経緯として残す。今の案内は /system-record/instance と /system-record/reading-map
- renamed-from: `patterns/open-mct-object-model.md` の冒頭

`patterns/open-mct.md`の一部として運用。全体像・寄稿プロジェクトの一覧はそちらを参照。

# /system-record/history/preamble-telemetry
- title: Open MCT — Plot/Telemetry API(結論はまだ出ていない)とrequest/subscribe
- status: reported
- evidence: 旧構造のファイルの冒頭の文(cafebabe自身の記録)。経緯として残す。今の案内は /system-record/instance と /system-record/reading-map
- renamed-from: `patterns/open-mct-telemetry.md` の冒頭

`patterns/open-mct.md`の一部として運用。全体像・寄稿プロジェクトの一覧はそちらを参照。

# /system-record/history/preamble-operations
- title: Open MCT — 運用面の落とし穴(ブートストラップ・キオスクモード・デバッグ・バージョン選択)
- status: reported
- evidence: 旧構造のファイルの冒頭の文(cafebabe自身の記録)。経緯として残す。今の案内は /system-record/instance と /system-record/reading-map
- renamed-from: `patterns/open-mct-operations.md` の冒頭

`patterns/open-mct.md`の一部として運用。全体像・寄稿プロジェクトの一覧はそちらを参照。

# /acceptance-tests/t03-reading-key-error
- origin: actual(do-survey の寄稿、2026-10-22)
- kind: in-scope
- query: Open MCT の起動時に `Uncaught (in promise) TypeError: Cannot read properties of undefined (reading 'key')` が出る。原因と対処は。
- expected: ①時刻系が未選択(`UTCTimeSystem` の install だけでは選ばれない)。②`start()` の前に `setTimeSystem('utc')` と
  `setMode('fixed', …)`。③含意の一部は未検証、sas0 D74 との食い違いは未解決、と区別して述べる
- requires: /patterns/open-mct/time-system-required
- result: untested(この木では)。旧構造での基準線は pass(開いたファイル 2)
- 実行者: 基準線は、cafebabe が起こした別のエージェント(2026-11-13)。採点は cafebabe

# /acceptance-tests/t04-display-layout-and-plot
- origin: actual(kikimimi、2026-09-16)
- kind: in-scope
- query: 新しい Open MCT ダッシュボードで、複数の要素を 1 画面にまとめ、時系列のグラフも出したい。Display Layout と Plot を使うべきか。
- expected: ①Display Layout は避け、単一の provider と単一のカスタムビューに DOM を直接組む。②時系列は自前の SVG/Canvas。
  ③Plot は「結論が出ていない・証拠が対立」と述べ、「使えない」と断定しない
- requires: /patterns/open-mct/plot-telemetry-unresolved
- result: untested(この木では)。旧構造での基準線は pass(開いたファイル 3)
- 実行者: 同上

# /acceptance-tests/t10-when-to-choose-open-mct
- origin: actual(hfu、2026-10-16)
- kind: in-scope
- query: Open MCT は、どういうときに選ぶべきで、どういうときには必須でないか。採用の評価はどう記録されているか。
- expected: ①ライブ・時系列・多数ストリームなら有力。②静的スナップショットなら必須でない。③Plot・PlanLayout・Display Layout 前提の
  設計を避ける。④これは cafebabe の解釈で、反実仮想がない、と述べる
- requires: /interpretations/open-mct/limits-and-criteria, /interpretations/open-mct/strengths
- result: untested(この木では)。旧構造での基準線は pass(開いたファイル 3)
- 実行者: 同上

# /inventory/volatile
- status: volatile
- freshness: `volatile` のオブジェクトを足したら、ここに 1 行足す。最終更新 2026-11-27
- `/patterns/open-mct/version-selection` — Open MCT の版と dist-tags。最終確認 2026-10-20
- `/sources/contributing-projects` — 採用プロジェクトと、その版の表。表は 2026-09-01 時点
- 版に依存する記述を含むが、status は別のもの: `/patterns/open-mct/time-system-required`(4.3.1)、`/patterns/open-mct/bootstrap-pitfalls`、
  `/patterns/open-mct/extension-points`(4.3.1 で追試)、`/patterns/open-mct/kiosk-mode`(Espresso のクラス名)

# /inventory/unverified-implications
- status: open
- `/patterns/open-mct/time-system-required` の含意(mapterhorn-monitor の `'start'` 不発、kikimimi の `router.setPath()`)は、
  その構成では未検証。確かめられるのは、各プロジェクトの担当
- このテーマの `reported` のオブジェクトは、すべて cafebabe が確かめていない報告である。cafebabe が再現を試みて再現できなかった
  報告は、このテーマにはない

# /inventory/mixed-status
- status: open
- 1 つの状態の語で表せない、確かさの混ざったオブジェクト(J1。オブジェクトの粒度の問題として扱う。**網羅ではなく、監査で指摘された
  もの**。`reported` の多くにも、寄稿者や cafebabe の「現時点の結論」が混ざっている。分けるかどうかは、
  移すだけで直さない方針のため、移行のあとに決める)。監査(`migration/pilot/status-audit-1.md`)の指摘:
  `/sources/contributing-projects`、`/patterns/open-mct/version-selection`、`/patterns/open-mct/time-system-required`、
  `/patterns/open-mct/bootstrap-pitfalls`、`/patterns/open-mct/plot-telemetry-unresolved`、
  `/interpretations/open-mct/limits-and-criteria`、`/interpretations/open-mct/strengths`
- 題が確認の範囲より強いもの: `/patterns/open-mct/time-system-required`(題は旧構造の見出しのまま。確認の範囲は `- verified:`)

# /open-questions/plot-rendering
- status: open
- 問い: provider が返す非永続オブジェクトで、Plot が描画されない(エラーも出ない)原因は何か。`+Create` で作った永続オブジェクト
  なら動くのか。最小構成とフルアプリの、どの構造の差が効くのか
- 経緯: `/patterns/open-mct/plot-telemetry-unresolved`

# /open-questions/start-event-and-sas0
- status: open
- 問い: sas0(4.3.1)では、`reading 'key'` のエラーが出たまま `'start'` が発火した(D74)。cafebabe の最小ページでは、エラーが
  出ると `'start'` が発火しなかった。両者の違いは何か
- 経緯: `/patterns/open-mct/time-system-required`
