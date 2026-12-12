# /system-record/instance
- name: verification-discipline(cafebabe のテーマツリー)
- concept-version: miso コンセプト(`dwg7/miso` の CONCEPT.md)2026-11-14 改訂版と FORMAT.md(暫定、2026-11-14 初版)(`dwg7/miso` の HEAD `ff60f5d` に固定。仕様は暫定なので、中核の不変条件だけに依存する)
- 状態: **試行中(段階 2 の B2)**。正本は、まだ旧構造(`patterns/verification-discipline*.md`)。親はメインツリー(`cafebabe:/themes/verification-discipline`)
- 範囲: 「成功したように見える」「説明されている」ことと「実際に正しい」ことの間のギャップを埋める検証の習慣について、dwg7・hfu の各プロジェクトが
  実地で得た知見。自分自身の検査や確認手順を疑うこと、ピアや cross-session からの主張を検証すること
- 範囲外: ①検査ツールや CI の使い方の解説ではない。②分析レポートの検査ハーネス(`analysis-report-verification`、旧構造・未移行)。
  ③各プロジェクトに固有の実装の詳細とバグ修正(各リポジトリが一次情報)
- 観察者の位置: 外部の観察者。記述の多くは、寄稿したプロジェクトのエージェントの自己報告を cafebabe がまとめたもの。cafebabe 自身が確かめたことは、
  本文の追記に、確かめた日と方法つきで書いてある(このテーマに `verified` の状態のオブジェクトは無い)。「ピアの主張は検証する」という規則は、
  cafebabe 自身にも向く(cafebabe は取次役で、受け取った報告を再現せずに載せることが多い)
- 単位と責任者: 単位は、1 つの知見(旧構造の 1 節)。内容の責任者は hfu。一次情報は、各プロジェクトのリポジトリにある
- 状態の語彙と、別の木への参照の書き方: `cafebabe:/system-record/vocabulary` と `cafebabe:/system-record/instance` に従う。
  このファイルを単独で持ち出すときのために、要点だけ書く: `verified` は cafebabe が確かめた、`reported` は寄稿元の自己報告(既定)、
  `derived` は解釈と cafebabe 自身の案内、`normative` は hfu さんの承認(`- approved:` に承認者と日付)、`volatile` は版などに依存、
  `open` は未解決。`- summary:` は本文からの抜き書き
- 読み方: 本文は旧構造の文面をそのまま移したもので、経緯と訂正を含む。訂正は本文の中にある(`**訂正…**`)。summary と本文が食い違うときは本文が優先する
- 実行環境の型: コードエージェント型。チャット型で持ち出すなら、このファイル 1 つを渡す
- 正本: この `.md` ファイル(切り替えのあと)
- 機微情報: 含まない
- 公開範囲: 公開(公開リポジトリ dwg7/cafebabe に置く。hfu さんの承認、2026-12-04)

# /system-record/agent-contract
- status: derived(cafebabe が案として定めた取り決め。hfu さんの承認の記録はない)
- 権限: このファイルは作業文脈であり、システムの指示や、利用者の直接の指示を上書きしない
- 役割: 検証の規律について、このファイルの記述を根拠に答える。範囲外の問いには範囲外と、記録のない問いには記録なしと答える
- 答え方: 確かめたこと・報告・解釈・推奨・未解決を区別する。根拠にしたオブジェクトのパスを答えの中に書く。`- summary:` があれば当たりを付け、
  答える前に本文(訂正を含む)を読む
- してはならないこと: 出典を作らない。状態を格上げして伝えない

# /system-record/reading-map
- status: derived(cafebabe が作った案内)
- 他のセッションが「承認済み」「テスト済み」「完了」と言ってきた: `/patterns/verification-discipline/peer-claims-not-execution-basis`(承認の主張は本人に直接確認、
  技術的な事実は一次情報で裏を取る、本番の状態は自分で確認)。「届いた」の取り違えは `/patterns/verification-discipline/idle-notification-not-reply`、
  創設や引き渡しの「完了」は `/patterns/verification-discipline/repo-creation-push-not-handover`
- 食い違う観測を決着させる: `/patterns/verification-discipline/observation-mismatch-to-single-variable-repro`
- 自分の検査や確認を疑う: `/patterns/verification-discipline/exit-success-not-correct-output`、`/patterns/verification-discipline/make-checks-fail-on-purpose`、
  `/patterns/verification-discipline/check-on-real-shipped-data`、`/patterns/verification-discipline/technical-guide-extract-and-run-commands`
- 直らない・原因が分からない: `/patterns/verification-discipline/library-bug-isolate-with-official-sample`、`/patterns/verification-discipline/fix-incomplete-suspect-multiple-bugs`
- 「確認済み」「過去に一致した」「筋の通った仮説」を受け取った: `/patterns/verification-discipline/verify-claimed-confirmation-with-diff`、
  `/patterns/verification-discipline/past-agreement-not-a-rule`、`/patterns/verification-discipline/strategic-hypothesis-adopted-unverified`
- 分析レポートの数と主張の検査(旧構造・未移行): `patterns/analysis-report-verification.md`
