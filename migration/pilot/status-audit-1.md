# 段階 1 の状態付けの監査(別の文脈のエージェント、2026-11-27)

出力そのまま。cafebabe は手を入れていない。

## 状態ラベル監査（miso/cafebabe.md・miso/open-mct.md）

ファイルの本文だけを読んで判断しました。外部の一次情報（npm、各リポジトリ、DECISIONS.md の D 番号など）は照合していません。そのため、「cafebabe が実際に確かめたか」はテキストにそう書いてあるかどうかでしか判断できていません。

| file | path | status given | verdict | reason |
|---|---|---|---|---|
| cafebabe.md | /system-record/agent-contract | normative | FORMAT | hfu さんが承認したこと（誰が・いつ）が書かれておらず、「このインスタンスの取り決め」だけです。承認がまだなら derived が相当です。 |
| cafebabe.md | /system-record/vocabulary | normative | AMBIGUOUS (normative / open) | 本人が「試行で確かめている」と書き、/open-questions/pilot でも語彙の妥当性を問うているので、確定した決定とは読めません。 |
| cafebabe.md | /authorities/source-precedence | normative | FORMAT | 規則の出典（旧構造の CLAUDE.md 等）は示されていますが、承認者と日付がありません。 |
| cafebabe.md | /authorities/private-repository-information | normative | OK | D19、hfu さんの承認、2026-09-09 と明記されています。ただし 2026-09-13 の追記（「第三者」の項）も承認済みかどうかは読み取れません。 |
| cafebabe.md | /themes/open-mct | reported | AMBIGUOUS (reported / derived) | 中身は cafebabe 自身が作った案内と読み順の推奨で、寄稿元の自己報告ではありません。 |
| cafebabe.md | /themes/local-dev-pitfalls | reported | AMBIGUOUS (reported / derived) | 同上です。索引に寄稿の語彙を当てています。 |
| cafebabe.md | /themes/not-yet-migrated | volatile | OK | freshness に更新条件と最終更新日があります。 |
| cafebabe.md | /patterns/local-dev-pitfalls/json-line-surgery | reported | OK | kitavolca の単一事例で、cafebabe が確かめたとは書かれていません。 |
| cafebabe.md | /patterns/local-dev-pitfalls/http-server-browser-cache | reported | OK | 単一事例です。キャッシュの仕組みの説明も寄稿元の説明として読めます。 |
| cafebabe.md | /patterns/local-dev-pitfalls/bash-32-no-assoc-array | reported | OK | 単一事例です。周知の事実ですが、確認した記録がないので reported で正しいです。 |
| cafebabe.md | /patterns/local-dev-pitfalls/non-utf8-locale-grep | reported | OK | sas0 の単一事例で、Issue と D 番号つきです。 |
| cafebabe.md | /patterns/local-dev-pitfalls/macos-ssh-external-volume-tcc | reported | OK | evidence に「hfu さんの操作の結果を会話で聞いた」と正直に書かれています。ただし TCC や sshd-keygen-wrapper の仕組みの説明は、出典なしの断定調です（問4）。 |
| cafebabe.md | /patterns/local-dev-pitfalls/dev-server-port-collision | reported | OK | tabularmaps/do の単一事例です。 |
| cafebabe.md | /patterns/local-dev-pitfalls/keep-access-log | reported | OK | doverture の事例に dorayaki の報告を添えています。Range の項などの付帯助言も、確認済みとは書かれていません。 |
| cafebabe.md | /patterns/local-dev-pitfalls/gitignore-data-slash | reported | OK | plateau-juice の単一事例です。 |
| cafebabe.md | /patterns/local-dev-pitfalls/git-add-missing-path | verified | OK | 何を（全体失敗と、ステージ済みの削除だけが残ること）、いつ（2026-10-02）、どう（使い捨てリポジトリ）がそろい、zukaku の件は報告だと切り分けています。ただし本文の「終了コード128」は確認範囲に含まれていません。 |
| cafebabe.md | /inventory/volatile | volatile | OK | freshness があります。 |
| cafebabe.md | /open-questions/pilot | open | OK | 未決事項の一覧です。 |
| open-mct.md | /system-record/agent-contract | normative | FORMAT | メインツリーと同じく、承認者と日付がありません。 |
| open-mct.md | /system-record/reading-map | derived | OK | cafebabe による読み順の解釈です。 |
| open-mct.md | /sources/contributing-projects | reported, volatile | FORMAT | freshness に最終確認日がありません（表は 2026-09-01 時点と evidence や inventory にあるだけ）。ラベルも2つ併記です。 |
| open-mct.md | /system-record/history/split-2026-09-08 | reported | AMBIGUOUS (reported / derived) | cafebabe 自身の記録（D18）で寄稿元の報告ではありません。語彙に「自分の作業記録」に当たる語がありません。 |
| open-mct.md | /interpretations/open-mct/strengths | derived | OK | 採用側の声を cafebabe がまとめた解釈です。ただし中に報告された事実が混ざっています（問4）。 |
| open-mct.md | /interpretations/open-mct/limits-and-criteria | derived | OK | 解釈であること、反実仮想がないこと、hfu さんの推奨ではないことを明記しています。ただし cafebabe の実測値が verified の記録なしで混ざっています（問4）。 |
| open-mct.md | /system-record/history/origin | reported | OK | 決定ログに基づく経緯です。ただし移管以降の記述は cafebabe 自身の記録です。 |
| open-mct.md | /patterns/open-mct/extension-points | reported | OK | 独立収束3件と追試で、すべて寄稿元の確認です。 |
| open-mct.md | /patterns/open-mct/custom-types | reported | OK | ヒアリング3件です。 |
| open-mct.md | /patterns/open-mct/tree-is-not-dag-in-practice | reported | OK | ヒアリング4件で、「一般的な制約かは未確認」と限定しています。 |
| open-mct.md | /patterns/open-mct/provider-structure | reported | OK | stars の事例が「助言→実装→検証」であることを注記しています。ただし誰が検証したかは不明です（問5）。 |
| open-mct.md | /patterns/open-mct/add-root | reported | OK | ヒアリング4件と stars です。 |
| open-mct.md | /patterns/open-mct/plot-telemetry-unresolved | open | OK | 証拠の対立を明示しています。ただし summary が言い過ぎです（問3）。 |
| open-mct.md | /patterns/open-mct/request-subscribe-mostly-unused | reported | OK | ヒアリングと助言による実装です。ただしタイトルの「5プロジェクト中4」は古い数字です（問5）。 |
| open-mct.md | /patterns/open-mct/bootstrap-pitfalls | reported | OK | 各項目に寄稿元があります。ただし未解決の項目を含み、summary の「今も有効」に裏付けがありません（問3・問4）。 |
| open-mct.md | /patterns/open-mct/time-system-required | verified | OK | 何を・いつ・どうがそろい、報告・推論・未解決の部分を verified 行の中で除外しています。ただしタイトルと「含意」の書きぶりが確認範囲より強いです（問2・問5）。 |
| open-mct.md | /patterns/open-mct/kiosk-mode | reported | OK | 「再現・確認済み」は mapterhorn-monitor による確認で、cafebabe の確認ではありません。 |
| open-mct.md | /patterns/open-mct/debugging | reported | OK | 独立収束3件と do-survey です。 |
| open-mct.md | /patterns/open-mct/version-selection | volatile | FORMAT | freshness と最終確認日はあります。ただし verified 行に「どう」がなく（「確かめた」のみ）、方法は本文の訂正（npm と、各リポジトリの HEAD を grep）にしか書かれていません。 |
| open-mct.md | /system-record/history/preamble-open-mct | reported | OK | 旧構造の冒頭文の引用で、summary で経緯と明示しています。 |
| open-mct.md | /system-record/history/preamble-object-model | reported | OK | 同上です。 |
| open-mct.md | /system-record/history/preamble-telemetry | reported | OK | 同上です。 |
| open-mct.md | /system-record/history/preamble-operations | reported | OK | 同上です。 |
| open-mct.md | /inventory/volatile | volatile | OK | freshness はあります。ただし一覧が不完全です（問5）。 |
| open-mct.md | /inventory/unverified-implications | open | OK | 1項目めは正しいです。ただし2項目めの記述が誤解を招きます（問5）。 |
| open-mct.md | /open-questions/plot-rendering | open | OK | 未解決の問いです。 |
| open-mct.md | /open-questions/start-event-and-sas0 | open | OK | 未解決の問いです。 |

### 1. 件数と判定の内訳

`- status:` を持つ第1レベルのオブジェクトは **45件**です（cafebabe.md 18件、open-mct.md 27件）。「約30」より多いのは、system-record・inventory・history・open-questions も含めたためです。

- OK: 36件
- FORMAT: 5件（agent-contract ×2、source-precedence、contributing-projects、version-selection）
- AMBIGUOUS: 4件（vocabulary、themes/open-mct、themes/local-dev-pitfalls、history/split-2026-09-08）
- DOWNGRADE: 0件
- UPGRADE-CANDIDATE: 0件

全体として、確かさを実際より高く主張するラベルの格上げは見つかりませんでした。問題の中心は次の3つです。
- normative の承認記録が欠けている。
- 索引や自分の記録に、寄稿を表す `reported` を当てている（語彙に適切な語がない）。
- `summary` や本文の書きぶりが、ラベルより強いことを言っている。

### 2. 何を・いつ・どうの裏付けがない `verified`

`status: verified` は2件で、どちらも何を・いつ・どうがそろっています。裏付けのない `verified` はありません。ただし弱い点があります。

- **/patterns/local-dev-pitfalls/git-add-missing-path**: 確認範囲は「全体が失敗し、ステージ済みの削除だけが残る」ことです。本文の「終了コード128」はこの範囲の外です。git の版も記録されていません（挙動は安定しているはずですが）。
- **/patterns/open-mct/time-system-required**: 何を・いつ・どうは十分です。ただし次の3点を指摘します。
  - 再現に使った最小ページのソースや保存先が示されておらず、第三者が同じ確認をやり直せません。
  - 確認は 4.3.1 の最小ページ1構成だけです。それなのにタイトルは「原因は…設定漏れだった」と断定し、本文の「含意（推論）」も「既知の無害なエラーとしてきた記述（sas0 D4ほか）は設定漏れだった」と断言しています。どちらも確認範囲より強い言い方です。
  - 版に依存する内容（`setUrlFromTimeApi`）なのに freshness がありません。

これとは別に、**/patterns/open-mct/version-selection** は status が `volatile` なのに `- verified:` 行を持っています。その行には「どう」が書かれていません（FORMAT）。

### 3. `summary` が本文や evidence にない主張を足している例

- **/sources/contributing-projects**: 「2026-11-13時点の各プロジェクトの固定バージョンは version-selection の訂正を参照」とあります。しかし参照先の訂正と freshness の最終確認日は **2026-10-20** です。2026-11-13 時点の確認はどこにも記録されていません。
- **/patterns/open-mct/plot-telemetry-unresolved**: 「確かなのは、telemetry.values は domain を先・range を後に書くこと」とあります。これは claude-mct の報告で、本文の言い方も「確度が高い」止まりです。cafebabe は確かめていません。さらに、順序を直しても描画されなかったと本文にあるので、「確か」と言える範囲は `getXVal` エラーの回避に限られます。
- **/patterns/open-mct/bootstrap-pitfalls**: 「CDNの版の固定、SharedWorkerの2系統、展開三角のセレクタは、今も有効」とあります。「今も」を再確認した記録はありません。SharedWorker の対処が今も必要なことだけは version-selection が引く sas0 D74 で一部裏付けられますが、それも報告です。
- **/interpretations/open-mct/limits-and-criteria**（軽微）: 本文の「選ぶときの基準（案）」「推論を含む」という留保が summary から落ちています。「…を避ける」と言い切る形で、推奨に見えます。status の derived で一応表されてはいます。
- **/patterns/open-mct/time-system-required**（軽微）: summary は対処法を一般則として書いていますが、sas0 D74 との食い違いが未解決であることに触れていません。

これらは open-mct.md の /system-record/instance にある「本文と summary が食い違うときは summary が新しい」という規則と組み合わさると危険です。summary の誤りが、本文の正しい記述より優先されてしまいます。

### 4. 1つのラベルでは表せない状態の混在

- **/sources/contributing-projects**: `reported, volatile` と2つ併記しています。語彙は単一ラベルを前提にしているように読めます。
- **/patterns/open-mct/version-selection**: 3種類が混ざっています。
  - verified: npm と各リポジトリの訂正
  - reported: sas0・claude-mct の観察した相関や dist-tags の初出
  - derived: 「暫定的な指針」。cafebabe または寄稿元の解釈で、hfu さんの承認はありません
- **/patterns/open-mct/time-system-required**: 次の5種類が混ざっています。
  - verified: 再現
  - reported: スタックの特定、古い URL の互換性、「本体の不具合ではなく利用側の設定漏れ」という判断（do-survey）
  - derived: 含意
  - open: sas0 D74 との食い違い
  - volatile: 版への依存

  verified 行で範囲は限定されていますが、ラベル自体は全体が確認済みに見えます。
- **/patterns/open-mct/bootstrap-pitfalls**: reported の中に、未解決（open）の「'start' の信頼性」の項目があります。版に依存する記述（4.3系のセレクタ対応、ファイル名の変更）もありますが freshness がありません。
- **/patterns/open-mct/plot-telemetry-unresolved**: open の中に、比較的合意のある reported の部分が混ざっています（PlanLayout は3者一致、Display Layout は回避の実績）。
- **/interpretations/open-mct/limits-and-criteria**: derived の中に、cafebabe 自身の測定値が verified 行なしで埋め込まれています（openmct.js 5.2MB / gzip 1.27MB / CSS 321KB の「実測」、npm の公開日、コミット検索）。読み手には、どれが cafebabe の実測でどれが報告かが分かりません。
- **/interpretations/open-mct/strengths**: derived の中に、sas0 の D 番号つきの報告された事実が混ざっています。
- **/system-record/vocabulary**: normative でありながら、/open-questions/pilot で open として扱われています。

### 5. その他、確かさについて読み手を誤らせうる点

- **/inventory/unverified-implications** の「未再現のまま記録している報告は、このテーマにはない」は、語彙の定義と矛盾します。`reported` は「cafebabe が確かめていない」という意味なので、このテーマの大半（reported のパターン十数件）は「未再現のまま記録している報告」です。意図が「再現を試みて失敗したもの」なら、そう書くべきです。
- **/inventory/volatile**（open-mct）に載っているのは2件だけです。版に依存する time-system-required、bootstrap-pitfalls、extension-points（4.3.1 で確認）、kiosk-mode（Espresso のクラス名）は volatile として扱われていません。
- **/patterns/open-mct/provider-structure** の stars 実例: 「本番まで問題なく反映」「実装した結果が確認できた」が、cafebabe 自身の確認なのか stars の報告なのか書かれていません。cafebabe が確かめたのなら verified 行が要り、そうでないなら「報告」と明記すべきです。同じ記述は request-subscribe にもあります。
- **/patterns/open-mct/bootstrap-pitfalls** の「訂正・深掘り（2026-09-16、kikimimiより）」の段落末尾に〔tabularmaps/do、2026-09-17〕とあり、寄稿元がどちらか分かりません。
- 古い数字がタイトルや本文にそのまま残っていますが、summary がありません。
  - request-subscribe のタイトル「5プロジェクト中4」
  - strengths の「3プロジェクトとも」
  - version-selection 本文の「4.3.0の正式版は一度も出ていない」（こちらは summary で訂正済み）

  limits-and-criteria は採用8件と数えているので、strengths と並べると食い違って見えます。
- **/patterns/local-dev-pitfalls/macos-ssh-external-volume-tcc**: 出典は寄稿プロジェクトではなく hfu さん本人の操作で、`reported`（寄稿元の自己報告）の定義に厳密には当てはまりません。evidence には正直に書かれているので、実害は小さいです。
- 単一事例のまま `generality: 一般則` のものが、local-dev-pitfalls の8件にあります。CONTRIBUTING の「投稿時は一般則寄り」とは矛盾しませんが、移行の時点で見直したかどうかの記録はありません。
- normative の4件のうち、承認者と日付があるのは private-repository-information だけです。agent-contract ×2、vocabulary、source-precedence は「このインスタンスの取り決め」としか書かれておらず、hfu さんの承認があるかどうかをテキストから判断できません。
