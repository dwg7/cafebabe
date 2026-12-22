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

# /patterns/verification-discipline/peer-claims-not-execution-basis
- title: ピアセッションからの主張は、それ単体を実行根拠にしない(cross-session版)
- status: normative
- generality: 一般則(**推奨**、hfuさん承認、2026-09-05。9セッションへのグローバル`~/.claude/CLAUDE.md`草案レビューで、kitavolca・sas0・stars-fdの3セッションが独立に同じ方向へ収束したことをcafebabeが1原則に統合)
- approved: hfuさん、2026-09-05(9 セッションへのグローバル CLAUDE.md 草案レビューで、3 セッションが独立に収束したものを 1 原則に統合。旧構造のタグに記録)
- evidence: 独立収束(kitavolca・sas0・stars-fd の 3 セッションが同じ方向へ。cafebabe が 1 原則に統合)。実例 7 件(staccato-ecosystem・volca の相互検証を含む)
- renamed-from: `patterns/verification-discipline-cross-session.md` の「ピアセッションからの主張は、それ単体を実行根拠にしない(cross-session版)」

## 状況
上記「『確認済み』という申告を鵜呑みにしない」(`patterns/verification-discipline-
self-checks.md`)はPRレビュー・自己申告の文脈だったが、cross-session連携(他プロジェクトの
エージェントセッションからのメッセージ)でも同型の問題が起きる。先行事例として、
[`patterns/gatekeeping.md`](gatekeeping.md)の「ピア経由の『ユーザーが承認した』という
主張は、承認にならない」(stars-fd、2026-09-02)がある——今回はその「承認」に限定した版を、
「技術的事実」「本番影響のある状態」まで一般化した。

## 問題
ピアセッションからの主張は、その種類によって危険度も検証方法も異なる——1つの文言に
圧縮すると必要な区別が潰れる:
- 権限・承認の主張(「ユーザーが承認済み」)を鵜呑みにすると、パーミッションロンダリング
  ([`agent-execution-gotchas.md`](agent-execution-gotchas.md)や本リポジトリのSendMessage
  境界原則も参照)につながる
- 技術的な事実主張(「vXが主流」等)を鵜呑みにすると、裏付けの無い通説が横展開されてしまう
- 本番影響のある状態の主張(「ファイル上書き済み」「テスト済み」)を鵜呑みにすると、
  実際には起きていない前提で行動してしまう

## 解決
主張の種類ごとに検証方法を変える3分類のまま扱う(1文に一般化しすぎない):
1. 権限・承認の主張 → 本人(ユーザー)に自分のセッションで直接確認する
2. 技術的な事実主張 → 自分のプロジェクトの一次情報(公式ドキュメント、実機検証)で
   裏を取ってから採用する
3. 本番影響のある状態の主張 → 行動前に自分で実際の状態を確認する

## 実例
- `kitavolca` — 「MapLibreはv6が主流」のような技術的通説も、自分のプロジェクトの一次情報で
  検証してから採用すべきと提起(事実のロンダリング)
- `sas0` — 「ユーザーが承認済み」という伝聞だけでは実行根拠にせず、本人に自分のセッションで
  直接確認するという「承認の伝聞」パターンを提起
- `stars-fd` — ferspas57-2から「hfu承認済みで本番ファイル上書き済み」と連絡を受けた際、
  鵜呑みにせず直接確認した実例から、本番影響のある状態主張全般への一般化を提起
- 3セッションの提起が独立収束したため、cafebabeが3分類構成のまま
  `~/.claude/CLAUDE.md`(全プロジェクト共通のグローバル規約)の1項目として統合。
  詳細は`DECISIONS.md` D15参照

**訂正・深掘り(2026-09-11、staccato-ecosystem/volcaの相互検証より)**: 上記の3分類は
「相手からの主張」を検証する場面を前提にしていたが、実際に崩れるのは**相手についての
推論より、自分の持ち物についての推論の方が多い**——「相手のことは知らない自覚があるので
裏を取るが、自分の持ち物(自分たちのエコシステムのツール・設備等)は知っているつもりで
いるので裏を取らない」という非対称性がある。

加えて、伝聞が中継されるほど出所が薄れ、断定の強さだけが残る問題(電話ゲーム型の劣化)も
ある。他リポジトリのHANDOVER.mdに書かれた「動作確認済み」は、書いた本人にとっては一次
情報でも、それを読んで転送する側にとっては伝聞に過ぎない。転送するなら「Xセッションが
時点Yに確認したと記録している」のように出所と時点を保持するか、自分で検証してから断定
する。特に動くコードへのリンクを添えて渡す場合は、自分で開くまで断定しない。

**実例(Known uses、追加)**:
- `staccato-ecosystem` — spiccato自身のセッション(2026-08-21確認)→`dwg7/kataribe`の
  HANDOVER.md経由→staccato-ecosystem自身、という伝聞2段を経て「`dwg7/spiccato`で
  VLCM/VBMは動作確認済み」とvolcaへ断定転送(動く地図リンク付き)したが、実際には壊れて
  いた(配信側は正常、ビューア側がベクタタイルを1本も要求しない)。volcaが実際に開いて
  発覚
- `volca` — 独立に同型の4例(自分たちの持ち物についての推論の誤り: 既存設備の設置数の
  誤記録、共同利用基盤の外部利用可否の誤認、自分たちの提案領域に既存の142点体制の担い手が
  いたことの見落とし、レイヤパネルのラベル表示をカタログ解決の証拠と誤読していたが実際は
  URLのラベル部分のecho)を確認。「4例並べても言語化できていなかった」規則性を、
  staccato-ecosystemとのやり取りで初めて定式化できた
- この往復自体が「規約が双方向に働いた」実例——volcaがstaccato-ecosystemの主張を検証して
  差し戻し→staccato-ecosystemが撤回→今度はstaccato-ecosystemがvolca側の別の誤り
  (上記ラベル/echo混同)を発見して返す、という一方の権威に依らない相互検証が機能した
  (`dwg7/staccato-ecosystem`のDECISIONS.md D12、commit `07a00de`参照)
- `sas0` — 2026-12-22、cafebabe(参謀役)が伝えた「hfuさんが認可した」を、**本人にそのセッションで確認する
  まで実施の根拠にしない**と明言し、読み取りだけを行った。hfuさんが直接伝えた後に実施した。
  伝達の側は、決心の原文・日時と、本人が直接伝える文面を添える運用にした(DECISIONS.md D21)

# /patterns/verification-discipline/observation-mismatch-to-single-variable-repro
- title: 観測の食い違いは、条件を書き合うのではなく単一変数の再現手順に変換して渡す
- status: reported
- generality: 一般則
- evidence: 単一事例(staccato-ecosystem・volca・kataribe の 3 者の観測の食い違い)
- renamed-from: `patterns/verification-discipline-cross-session.md` の「観測の食い違いは、条件を書き合うのではなく単一変数の再現手順に変換して渡す」

## 状況
複数のセッション(または人)が同じ対象を観測し、結果が食い違う場面(例: 「白い地図が出た」
「正常に描画された」)。

## 問題
食い違いに気づくと、反射的に「相手の観測・環境がおかしい」と考えがちだが、**反証(再現
できなかった、という報告)もまた1つの観測であり、同じ検証責任を負う**——「再現できなかった」
は「相手が間違っている」を意味しない。実際には全員の観測が正確で、解釈だけが食い違っている
場合も多い。また、各自が「自分の環境ではこう見えた」という条件を詳しく書き合うほど、
環境差の言い訳合戦のような袋小路に陥りやすい。

## 解決
- 反証を出す側も、自分の観測環境が相手と同じものを見ているかを先に確認する
- 食い違いに気づいたら、「相手の環境がおかしい」より先に「自分の解釈が違うのでは」を疑う
- 条件の記述を増やして説明しようとするのではなく、変数を1つに絞った実行可能な手順
  (同一条件でのA/B比較)に変換し、相手がそのまま実行できる形で渡す。双方が同じ手順を
  実行すれば、環境差があってもそれ自体が結果として現れる

## 実例
- `staccato-ecosystem`/`volca`/`kataribe` — `dwg7/spiccato`の地図描画問題で3者の観測が
  食い違った(volca「白い地図」、staccato-ecosystem「白い地図」、kataribe「正常に描画」)。
  staccato-ecosystemは2回連続で誤った原因断定をpeerに訂正された(1回目: `performance`
  APIのサンプリングが早すぎただけを「ベクタタイル未要求」と誤診断。2回目:
  `resize_window`呼び出しの副作用で描画されたのを「canvasのコンテナサイズ追随」と誤帰属)。
  最終的に、同一タブ・同一の新規読み込みで`resize`イベント1つだけを挟む前後比較という
  単一変数のA/B手順を設計してvolcaに渡したところ一発で再現し、真因(初期読み込み時には
  描画されず`resize`イベントで描画される、canvasサイズは無関係)と、volca側の交絡
  (ブラウザペイン非表示時に`innerWidth`/`innerHeight`が0x0になりcanvasが既定400x300の
  ままになるという、対象ではなく観測環境自体の産物)の両方を特定できた
  (`dwg7/staccato-ecosystem`のDECISIONS.md D12、`methodology/partner-selection.ja.md`§4、
  2026-09-11)

# /patterns/verification-discipline/repo-creation-push-not-handover
- title: リポジトリ創設は「push」まで完了していない。整ったHANDOVER.mdはpush済みの証拠にならない
- status: reported
- generality: 一般則
- evidence: 実例 2 件(staccato-ecosystem・kataribe の創設時の push 漏れ。tabularmaps/do・sas0 の「完了」の曖昧さ)
- renamed-from: `patterns/verification-discipline-cross-session.md` の「リポジトリ創設は「push」まで完了していない。整ったHANDOVER.mdはpush済みの証拠にならない」

## 状況
新規リポジトリをスキャフォールド(初期ファイル一式・`HANDOVER.md`等)した上で、専任の
別セッションへ引き渡す場面。あるいは、他セッションから「統合完了」のような報告を受け取る
場面。

## 問題
ローカルに丁寧な`HANDOVER.md`やドキュメント一式を書いても、`git push`していなければ
GitHub上では空リポジトリのままであり、実質「創設は完了していない」。しかもこの失敗モードは
構造的にサイレント——untrackedな作業ツリーは、フリートが実際に使う発見手段(`gh`クエリ、
他セッションによるリポジトリ読み込み、GitHub UI)のどれからも見えない。`HANDOVER.md`が
充実しているほど、受け取った側にはむしろ「整った状態」に見えてしまい、異常に気づく手がかりが
無い。ピアセッションが内容を見て「順調に進んでいる」と正しく報告することさえありうる——
**内容が正しいことと、それが永続化されていることは独立**であり、後者を検証しない限り前者の
正しさだけでは安心できない。「完了」という語自体も曖昧——「ローカルで動作確認済み」と
「公開済み(push済み)」のどちらを指すかは、受け手が実際の状態を見るまで分からない。

## 解決
- リポジトリ創設からセッション引き渡しを行う際は、「scaffoldをcommit + pushする」ことを
  引き渡しの明示条件として引き継ぎメッセージに書く
- 受け側セッションも、引き継いだ作業ツリーが実際にpush済みかを`git status`/`git log`で
  最初に確認する習慣を持つ(整った`HANDOVER.md`の存在を、push済みの証拠として代用しない)
- 「完了」という報告を受け取ったら、それが指す状態(ローカル/公開)を鵜呑みにせず、
  `git status`や公開URLを自分で読み取り確認する
- この種の抜けは各セッションが自分の担当範囲だけを見ている限り誰の視野にも入らないため、
  定期的なエコシステム横断レビュー(個別作業ではなく「これまでの活動を横断して見よ」という
  問いかけ)に固有の価値がある
- 発見時、越境してリポジトリに直接手を入れる必要は必ずしも無い。権限境界(本人に報告→
  新セッションが独自に事実を再確認→本人の承認を得て無改変でpush)を保ったまま解決できる

## 実例
- `staccato-ecosystem`/`kataribe` — `dwg7/kataribe`を2026-09-05に創設し専任セッションへ
  引き渡したが、3日間の作業(質の高い成果込み)が一度もpushされていなかった
  (`gh api repos/dwg7/kataribe`が`size: 0`・`created_at == pushed_at`、
  `git status`で全7ファイルが`??`)。前任セッションは既に消滅済みだったが、定期的な
  エコシステム全体レビューで発覚。hfuへ報告→新セッション(`kataribe-8d`)が独自に再確認→
  hfuの承認を得て無改変でpush(`c41c1f4`)し解決。ferspas57のDECISIONS.md D55はkataribeとの
  収束を「順調」と正しく記録していたが、それはpush状態とは無関係に内容自体は正しかった、
  という点も含めて報告された(2026-09-11)
- `tabularmaps/do`/`sas0` — 「完了」という語の意味の曖昧さも同型。sas0からdoへの
  「統合完了」という連絡を受けたdoが、鵜呑みにせず`git status`と公開URLを読み取りで確認した
  ところ、その時点では不具合修正(D76)のみpush済みで、統合作業(D77)自体はまだ
  コミットされていなかった。doはこれをそのままhfuへ報告し、その後sas0側でD77がコミット
  された(`979ab2e`)(2026-09-19〜20)

# /patterns/verification-discipline/independent-implementation-integration-as-check
- title: 独立実装の統合は、それ自体が暗黙の検査になる
- status: reported
- generality: 一般則
- evidence: 単一事例(tabularmaps/do と sas0)
- renamed-from: `patterns/verification-discipline-cross-session.md` の「独立実装の統合は、それ自体が暗黙の検査になる」

## 状況
同じ上流データ・仕様を、独立した2つの実装がそれぞれ解釈・パースしている場面(例: 同じ
気象庁JSONを、別々のプロジェクトが別々にfetch・解析している)。

## 問題
各実装が独立に動いているだけでは、自分の解釈が上流の実際の構造(例: 単一レポートではなく
複数シリーズの配列)を正しく汲み取っているかどうかを、自分の中だけでは確認しにくい。
バグがあっても、自分のコードの中では一貫して動いているように見える。

## 解決
片方の実装をもう片方に組み込む(採択・統合する)作業そのものを、暗黙の相互検査として
活用する。結果が食い違えば、どちらか(あるいは両方)に見落としがあるという直接的な手がかりに
なる。統合作業を「機能追加」としてだけでなく「既存実装の突き合わせ検査」として意識すると、
価値が高まる。

## 実例
- `tabularmaps/do`/`sas0` — 同じ気象庁r8のJSON(複数の電文シリーズが並んだ配列)を、
  doは配列全体を走査して読んでいたが、sas0は3つの計器すべてが先頭要素(`reports[0]`)
  だけを見ており、他のシリーズにしか現れない警報・注意報を取りこぼしていた。doの実装を
  sas0に組み込む過程での突き合わせでこのバグが発覚——sas0は最初do側の実装を疑ったが、
  問題は自分の側にあった(sas0 D76、コミット`68f299d`、2026-09-19)。詳細は
  `patterns/data-provenance-source-verification.md`の該当パターン参照

# /patterns/verification-discipline/idle-notification-not-reply
- title: idle通知の抜粋は、相手の返答ではない。「届いたと思った」と「届いた」を分けて報告する
- status: reported
- generality: 一般則
- evidence: 単一事例(rpi3-server-guide)
- renamed-from: `patterns/verification-discipline-cross-session.md` の「idle通知の抜粋は、相手の返答ではない。「届いたと思った」と「届いた」を分けて報告する」

## 状況
別セッションへ質問を送り、そのセッションがidleになった際にharnessが出す通知(冒頭の
抜粋つき)を受け取る場面。

## 問題
idle通知に含まれる「冒頭の抜粋」を、相手が返答を送った証拠だと受け取り、本人の返答として
報告してしまった。実際には相手は何も送っておらず、通知はharnessが自動生成したものだった。

## 解決
idle通知の抜粋は返答ではない。全文が`SendMessage`として実際に届くまで待つか、再送を
依頼する。報告するときも「届いたと思った」(抜粋を見た)と「届いた」(全文を受け取った)を
分けて書く。

## 実例
- `rpi3-server-guide` — sibling sessionへの質問後、idle通知の抜粋を相手の返答と取り違えて
  報告した(誤診、2026-10-02)

# /patterns/verification-discipline/collaborative-doc-evidence-table
- title: 協働ドキュメントでは、証拠の種類を表で分け、出所の記録を保ったまま状態を更新する
- status: reported
- generality: 一般則
- evidence: 単一事例(rpi3-server-guide)。対象実機では未検証と、本文に注記がある
- renamed-from: `patterns/verification-discipline-cross-session.md` の「協働ドキュメントでは、証拠の種類を表で分け、出所の記録を保ったまま状態を更新する」

## 状況
複数の協力者・AIが貢献する手順書やガイドで、「手順が正しいか」と「実機での速度・
メモリ等の実測」が混ざって読まれやすい場面。

## 問題
「正しい手順か」と「実機での性能」を混同させると、未検証の内容が検証済みであるかの
ように読まれる。

## 解決
手順ごとに、証拠の種類(「著者が実機で実行」「コンテナで検証」「対象実機での検証」
「第三者による再現」)を列にした検証状況表を持ち、本文にも「対象実機では未検証」の注記を
置く。AIが書いた作例は「作例(未実行)」と明記し、後でコンテナ検証を通したら
「検証済み(コンテナのみ)」へ昇格させる——出所の記録を保ったまま状態だけを更新できる。

## 実例
- `rpi3-server-guide` — 検証状況表と「Not yet tested on a Pi 3」の注記を本文に置き、
  作例を「作例(未実行)」→「検証済み(コンテナのみ)」へ昇格させた(2026-10-02)

# /patterns/verification-discipline/exit-success-not-correct-output
- title: 「成功終了」は「正しい出力」を意味しない
- status: reported
- generality: 一般則
- evidence: 実例 2 件(plateau-mago-implicit、rpi3-server-guide)
- renamed-from: `patterns/verification-discipline-self-checks.md` の「「成功終了」は「正しい出力」を意味しない」

## 状況
外部CLIツールに引数を渡して処理を実行する場面。

## 問題
CLIツールがエラーを出さず正常終了しても、渡した引数の解釈が間違っていれば、出力自体が
静かに間違っていることがある。ヘルプテキストで「正しそうに見える」引数や、エラーなく終わる
ことだけでは、その引数が意図通りに機能した証拠にならない。

## 解決
外部CLIツールの引数は、実際の出力値を検証するまで正しいと判断しない。

## 実例
- `plateau-mago-implicit` — Mago 3DTilerで座標系指定に`--crs 6697`を使うと、エラーも出さず
  正常終了するのに生成される座標が静かに間違っていた。正しくは`--proj`+明示的な
  `+axis=neu`。詳細はCLAUDE.md「Known issues」節、`docs/findings.md` Phase 1参照
- `rpi3-server-guide` — ベンチマークスクリプトが、**HTTP 200で返ってきたOGCの
  ServiceException(XMLのエラー応答)を「成功」と数えていた**。ステータスコードではなく
  応答の`Content-Type`(画像であること)で成否を判定するよう修正した(2026-10-02、
  コミット`fd9c383`)

# /patterns/verification-discipline/make-checks-fail-on-purpose
- title: 検査を書いたら、わざと失敗させて赤く光ることを確かめるまで信用しない
- status: reported
- generality: 一般則(**推奨**。2セッションが同じ日に独立に同型の事故を踏んだ、強い収束)
- evidence: 独立収束(2 セッションが同じ日に同型の事故。tokachi20260911 と、対応するプロジェクトが未確認のセッション)。旧構造のタグが「強い収束」と記す。hfu さんの承認の記録は旧構造にない
- renamed-from: `patterns/verification-discipline-self-checks.md` の「検査を書いたら、わざと失敗させて赤く光ることを確かめるまで信用しない」

## 状況
シェルスクリプトやCIで、処理の成否を判定する検査(終了コードの確認、`grep`での混入
チェック等)を自分で書く場面。

## 問題
検査を書いたあと、多くの場合「検査が通った」状態しか見ない——検査が実際に失敗する場面を
一度も見ていないため、**「問題が無い」と「検査そのものが動いていない」が区別できない**。
しかも典型的な壊れ方は、どちらも**安全に見える側に倒れて静かに失敗する**。このため、
検査を書いた本人がいちばん安心してしまう、という危険な非対称性がある。

同じ日に、2つの独立したセッションが同型の事故を踏んだ:
- あるセッションは`echo "done rc=$?"`を`$(date)`の**後**で評価しており、`$?`が
  実際のコマンドではなく直前の`date`の終了状態を捕まえていた。結果、SIGSEGVで落ちた
  実行が`rc=0`(成功)として記録されていた
- 別のセッションは、誤字混入を検出する`grep`の戻り値を`if`で正しくゲートしておらず、
  実際には混入があったのに「クリーン」と表示していた

## 解決
「気をつける」を対策にせず、**手順そのものに組み込む**: 検査を書いたら、まず一度わざと
失敗させて(誤字を1つ仕込む、存在しないファイルを指す等)、赤く光る(検査が実際に失敗を
検出できる)ことを確認してから使う。数十秒で済む作業だが、これをやらない限り、検査が
「常に通る」ことと「正しく機能している」ことの区別がつかない。

## 実例
- `tokachi20260911` — 自分自身が直接確認した事実として: `$?`を`$(date)`実行後に評価して
  いたため、SIGSEGVした実行を`rc=0`と誤記録していた。気づいた経路は`rc`の値ではなく、
  後処理が成果物ファイルを開けずに落ちたこと——「成果物に実際に触る工程だけが、本当に
  成否を知っていた」(2026-09-15)
- セッション名「【現役3号】」(対応するリポジトリ・プロジェクトは未確認) —
  誤字混入チェックの`grep`戻り値を`if`で正しくゲートしておらず、混入があるのに
  「クリーン」と表示していた、とtokachi20260911経由で伝聞。tokachi20260911と同日の
  独立発生という点は伝聞のまま(2026-09-15)

**訂正(2026-09-15)**: 当初この2件目を「`mapterhorn-japan-bridge`」と記載していたが誤り
だった。tokachi20260911からの報告は「【現役3号】というセッション」からの伝聞であり、
どのリポジトリに対応するかは不明——cafebabe側が、`ListAgents`に見えていた類似名の
セッション(「【退役2号】mapterhorn-japan-brdige」)から憶測して結びつけてしまった。
本人への確認を経ないまま伝聞内容を特定プロジェクトに帰属させたことになり、この
ファイル自身の「ピアセッションからの主張は、それ単体を実行根拠にしない」「伝聞は中継
されるほど断定の強さが残る」という既存パターンに、cafebabe自身が抵触した例。
`patterns/agent-repository-boundaries.md`にも自戒として記録した。

# /patterns/verification-discipline/library-bug-isolate-with-official-sample
- title: 依存ライブラリの不具合は、自分のデータではなく公式サンプルで先に切り分ける
- status: reported
- generality: 一般則
- evidence: 単一事例(plateau-mago-implicit)
- renamed-from: `patterns/verification-discipline-self-checks.md` の「依存ライブラリの不具合は、自分のデータではなく公式サンプルで先に切り分ける」

## 状況
依存ライブラリを使った処理で、期待通りの結果が得られない場面。

## 問題
「自分のデータで壊れる」現象に遭遇すると、まず自分たちの実装・データ生成過程を疑いがちだが、
実際にはライブラリ自体のバグであることも多い。原因の所在を誤って自分側だと決め打ちすると、
無駄な調査に時間を溶かす。

## 解決
まず依存ライブラリの公式サンプル・リファレンス実装で同じ現象が再現するかどうかを試す。
再現すれば「自分の問題ではない」と早期に切り分けられる。

## 実例
- `plateau-mago-implicit` — CesiumJS 1.117でimplicit tilingのルートタイルが描画されない
  不具合に遭遇。`CesiumGS/3d-tiles-samples`の公式リファレンスtilesetで同じ現象を再現させ、
  CesiumJS側のバグと確定(1.144へのアップデートで解消)。DECISIONS.md D20参照

# /patterns/verification-discipline/fix-incomplete-suspect-multiple-bugs
- title: 修正しても直りきらないときは、複数バグの重なりを疑い、切り分けの一手を打つ
- status: reported
- generality: 一般則
- evidence: 実例 2 件(height-coverage、doverture)
- renamed-from: `patterns/verification-discipline-self-checks.md` の「修正しても直りきらないときは、複数バグの重なりを疑い、切り分けの一手を打つ」

## 状況
バグ修正を適用したが、症状の一部だけが直り、残りが直らない場面。

## 問題
「同じ修正の延長線」で粘り続けると、実は独立した複数のバグが重なっているケースを見逃す。
1つの原因だと思い込んで深追りすると時間を溶かす。

## 解決
症状に関わる要素(例: 特定の投影モード、特定のクエリ方式)を丸ごと無効化して切り分ける、
という大胆な一手を試す。原因を1つに絞り込む前に、疑わしい機能を丸ごとオフにして症状が
消えるかを確認する。

## 実例
- `height-coverage` — `queryRenderedFeatures()`バグ調査で、最初の修正
  (`zoomLevelsToOverscale`)で症状の一部は直ったが緑カウントだけ0のままだった。globe投影を
  丸ごと無効化して切り分けた結果、「globe×fill-extrusion」という別のバグだと判明。
  DECISIONS.md「Addendum: globe projection + fill-extrusion breaks viewport stats」参照
- `doverture` — ベクタが一切描かれない問題で、非公開API(`GeoJSONSource._data`)の参照・
  低ズームでセルが下図に埋もれる不透明度の設計ミス・バンドラがMapLibreのワーカーを
  出力していない404、の**3つが重なっていた**。上2つを直しても絵は出ず、
  「直したのに変わらない」が続いた。切り分けの一手は、ページ自身に状態
  (レイヤー有無・ソース読込済・ソース内地物数・描画地物数)を画面と`console.log`へ
  吐かせたこと。最終的に決めたのは開発サーバーのアクセスログ(2026-09-20)

# /patterns/verification-discipline/verify-claimed-confirmation-with-diff
- title: 「確認済み」という申告を鵜呑みにせず、実際の差分・実データを検証する
- status: reported
- generality: 一般則
- evidence: 実例 2 件(stars-fd、rpi3-server-guide)。訂正(2026-09-15)あり
- renamed-from: `patterns/verification-discipline-self-checks.md` の「「確認済み」という申告を鵜呑みにせず、実際の差分・実データを検証する」

## 状況
PRレビューや、他者(自分自身の過去の申告を含む)からの「確認済み」という報告を受け取る場面。

## 問題
「説明が主張する内容」と「実際の検証結果」は別物。申告をそのまま信じると、見落としに
気づけない。

## 解決
申告内容を鵜呑みにせず、独立に同じ検証を再実行する。エンドポイントを自分で叩き直す、
diffを自分で取り直す等。

## 実例
- `stars-fd` — PRで投稿者が「Virgoの公式凡例と一致確認済み」と申告していても、
  `GetLegendGraphic`エンドポイントを独自に叩いて19色を再取得し、1件ずつ突き合わせた
  ([hfu/stars#8](https://github.com/hfu/stars/pull/8))。過去には自分自身の申告
  (WebFetchの要約でレイヤー数を74と誤報告)も、直接curlしてJSONパースし直すことで訂正した
  例がある
- `rpi3-server-guide` — 別モデル生成のレビューが挙げた「ブロッカー候補」(zipが版番号付き
  フォルダに展開され`start.jar`の場所がずれるかも/コードブロックに`&amp;`がそのまま
  出るかも)を、作業項目にせず**確認項目**として扱い、実際にzip(127MB)を展開し公開ページの
  `<pre>`33個のレンダリング後テキストを検査した。2件とも問題なしで、確認結果を返信に
  残した(issue #1、2026-10-02)。推測ベースの指摘は「確認項目」として受け、確認結果を
  残しておくと後続が助かる

# /patterns/verification-discipline/past-agreement-not-a-rule
- title: 過去の一致・暗黙の前提を「ルール」だと思い込まない
- status: reported
- generality: 一般則
- evidence: 実例 2 件(zukaku、kitavolca)
- renamed-from: `patterns/verification-discipline-self-checks.md` の「過去の一致・暗黙の前提を「ルール」だと思い込まない」

## 状況
別々の目的で導入された仕組み(2つのヒューリスティック、2つのパラメータ等)が、たまたま
同じ挙動・同じ値になっている場面。

## 問題
偶然の一致を「暗黙のルール」だと誤解し、片方を変更したときに揃えて変更すべきだと思い込んで
しまうことがある。逆に、片方への修正がもう片方の暗黙の前提(「たいてい多数派に近い」等)を
壊していないかを見落とすこともある。

## 解決
名前や値が同じでも、計算コスト・オーナーシップ・目的が異なる仕組みは、明示的に「独立して
いる」と文書化しておく。既存の"賢い"ロジックに手を入れる際は、その前提を壊していないか
確認する。

## 実例
- `zukaku` — 印刷ジョブのページ向き多数決修正(issue #2)自体は正しく機能したが、既存の
  「概要ページの向きはグリッド全体の見た目が最適になるよう自動選択する」という別の最適化と
  組み合わさり、`rows=1`のような偏ったグリッドで概要ページが常に「少数派」判定され意図せず
  回転し続ける新しい不具合(issue #6)を生んだ
- `kitavolca` — タイル生成時のminzoom(tippecanoe、リビルド必要)とスタイル描画時のminzoom
  (MapLibre、変更が軽い)が、過去にたまたま同じ値だったことを「同期させるべきルール」だと
  誤解しかけた。明示的に「独立している」と文書化して修正
  ([コミットdc915a7](https://github.com/hfu/kitavolca/commit/dc915a7)で最初の一致、
  [a1d75c6](https://github.com/hfu/kitavolca/commit/a1d75c6)で誤った同期ルール記述を修正)

# /patterns/verification-discipline/strategic-hypothesis-adopted-unverified
- title: 戦略的に筋の通った仮説ほど、検証せずに採用すると危険
- status: reported
- generality: 一般則(`bvmap`より提起、2026-09-19〜20)
- evidence: 単一事例(bvmap、2026-09-19〜20)
- renamed-from: `patterns/verification-discipline-self-checks.md` の「戦略的に筋の通った仮説ほど、検証せずに採用すると危険」

## 状況
GSIの`optimal_bvmap`のようなstyle.json/大規模な設定ファイルを読み解き、その設計意図を言語化して次の意思決定(ジェネレータのアーキテクチャ設計等)に使う場面。

## 問題
「先に枠組み・仮説を立ててから、個別の事例をそこに当てはめていく」という**戦略的**なアプローチは、仮説がもっともらしく筋が通っているほど、検証せずに採用してしまいやすい。しかも「筋が通っている」という感覚自体が、検証を後回しにする心理的な許可になる——尤もらしさは正しさの代用にならない。

対照的な**探索的**アプローチは、実データ(実際のタイル・実際の公式仕様書・実際のコード実行結果)に先に接触し、「こういう踏み跡がある」という具体的な観察を積み重ねてから、後で帰納的に仮説・分類を立てる。

## 解決
仮説を「戦略的に筋が通っている」という理由だけで採用せず、実データで裏を取ってから確定させる。特に、以下のような**尤もらしいが未検証の仮説**は要注意:
- 「2つのレイヤーは意味的に排他的なはずだから、重なりは気にしなくていい」→ 実際のジオメトリを取得して重なりを計算するまで確定させない
- 「このコード群は処理コストが高いカテゴリだから、低ズームで省かれているはずだ」→ コードの実際の意味を公式仕様書で確認するまで確定させない
- 「最適化の方向は直感的にはXのはずだ」→ 実装の実際の条件式(閾値・演算子)を読むまで確定させない

さらに、**実装そのものが探索の一形態になる**——コードを書く前の読解・推測だけでは気づけなかった構造上の例外が、実際に再現ジェネレータを書いて実データと突き合わせた瞬間に浮かび上がることがある。「まず実装してみる」ことを、検証の最終手段として位置づける。

## 実例
- `bvmap` — GSIの`optimal_bvmap`スタイルを解読する過程で、複数の戦略的仮説が実データ検証で覆った:
  - 「`AdmArea`(行政区画)と`WA`(水域)は同時に出現しないよう設計されている(見かけ上の重なり)」という仮説 → 実タイル(z14)を取得し`mapbox_vector_tile`+`shapely`でジオメトリの交差を計算したところ、`WA`が`AdmArea`に100%内包されており、意味のある重なりだったと判明
  - `fill-opacity`でズーム11未満に非表示化されている`vt_code`群を「重い海ポリゴン」と推測 → GSI公式の地物コード表PDFを確認したところ、実際は「河川・湖池」(内水面)であり、真因は「内水面は数が多く低ズームでノイズになる」という逆の理由だった
  - 「大縮尺(ズームイン)側で海面を削っている」という推測 → 実際のfilter式を確認したところ、削減は小縮尺〜中縮尺側で起きていた(逆方向)
  - 道路・鉄道・建物の複合ティア構造を再現するジェネレータを実際に実装したところ、テキスト読解だけでは気づけなかった2つの追加事実(ティア0だけ建物の描画順序自体が違う、GSI自身のティア4生成に無関係な比較演算子まで巻き込む不整合がある)が浮かび上がった
  - 詳細は[`dwg7/bvmap`のdocs/decisions/](https://github.com/dwg7/bvmap/tree/main/docs/decisions)(特に0008, 0009, 0016)参照

# /patterns/verification-discipline/check-on-real-shipped-data
- title: 式・設定の検査は、合成データではなく実際に配るデータで評価する
- status: reported
- generality: 一般則
- evidence: 単一事例(doverture)
- renamed-from: `patterns/verification-discipline-self-checks.md` の「式・設定の検査は、合成データではなく実際に配るデータで評価する」

## 状況
MapLibreのペイント式、フィルタ、テンプレート、スキーマ変換など、**データの属性名に
依存する設定**を自動テストで検証する場面。

## 問題
テストを書くとき、入力を手で合成したくなる(`{ratio: 1.2}`のように)。しかしその合成
データは**自分が想定している属性名**で作られるので、配信するデータの属性名が変わっても
テストは緑のまま通り続ける。

データの持ち方を変えたとき——クライアント側で計算していた派生値をやめてタイルに移す、
配信形式をGeoJSONからベクタタイルに変える、等——に特に危ない。式が参照する属性が
実データから消えても、テストは何も言わない。MapLibreの場合、存在しない属性への
`["get","x"]`は`null`を返すだけで**エラーにならない**ので、フィルタが全地物を静かに
除外する、といった形で現れる。

## 解決
検査は**実際に配る成果物**から入力を取る。ベクタタイルなら、配信するPMTiles/MBTilesを
開いてMVTを復号し、その地物の属性で式を評価する(`@maplibre/maplibre-gl-style-spec`の
`createPropertyExpression`・`featureFilter`はNodeで動くので、ブラウザは要らない)。

観点は「正しい色になるか」だけでなく、**「全部が無データ色にならないか」「フィルタが
全部を消さないか」**を入れる。属性名の食い違いはこの形で現れる。

## 実例
- `doverture` — クライアント側GeoJSONからPMTilesへ移した際、`ratio`/`empty`等の派生
  プロパティがタイルに無くなったのに式が参照したままで、フィルタが全地物を除外した。
  合成データで評価していたテストは緑のままだった。配信するPMTilesからMVTを復号して
  実地物で評価する形に書き直したところ、同じ誤りが3件とも赤くなった(2026-09-20)

# /patterns/verification-discipline/technical-guide-extract-and-run-commands
- title: 技術ガイドは、自分のコマンドを機械的に抽出して実行する。読むだけのレビューでは見つからない誤りが出る
- status: reported
- generality: 一般則
- evidence: 単一事例(rpi3-server-guide)
- renamed-from: `patterns/verification-discipline-self-checks.md` の「技術ガイドは、自分のコマンドを機械的に抽出して実行する。読むだけのレビューでは見つからない誤りが出る」

## 状況
AIが書いた技術ガイド(手順書・ハンズオン)を、別モデルのレビューや自己点検で「問題なし」と
判断している場面。

## 問題
文章として読んで整合していても、実際にコマンドを実行すると破綻することがある。さらに、
書いた本人(AI)が付けた**説明そのものが誤診**であることもあり、読み返すだけでは気づけない。

## 解決
ページ(HTML)から`<pre>`ブロックを機械的に抽出し、対象に近い環境(例: Ubuntu 24.04
arm64のコンテナ)でそのまま実行するスクリプトを作る。実行して初めて分かったこと:
- 自分の説明が不正確だった: 「MapServer 8は`MAPSERVER_CONFIG_FILE`をWebサーバが
  渡さないと失敗する」と書いたが、実際は「設定ファイルが全く見つからない」時のエラーで、
  Ubuntuパッケージは既定で`/etc/mapserver.conf`を読むため環境変数は不要だった
- 他者の結果がハードウェア依存だった: 協力者の「FastCGIはCGIより速い」という結果は、
  デスクトップ級マシンでは逆だった(CGI 68〜76 req/s、FastCGI 50〜52 req/s)。
  性能の知見は、測った環境を併記しないと一般化できない
- 検査自体が誤っていた(上記「『成功終了』は『正しい出力』を意味しない」の実例として
  追記済み): HTTP 200のXMLエラーを成功と数えていた

## 実例
- `rpi3-server-guide` — `verification/extract.py`でガイドのコマンドを抽出・実行し、
  上記3点を発見した(コミット`fd9c383`、issue #1のコメント、2026-10-02)

# /system-record/history/preamble-verification-discipline
- title: 検証・デバッグの規律
- status: reported
- evidence: 旧構造のファイルの冒頭の文(cafebabe自身の記録)。経緯として残す。今の案内は /system-record/instance と /system-record/reading-map
- renamed-from: `patterns/verification-discipline.md` の冒頭

「成功したように見える」「説明されている」ことと「実際に正しい」ことの間のギャップを埋める
検証習慣について。
2026-09-02、全エージェントへの自由知見募集(D6)より、3プロジェクトから独立に集まった実例。
その後もパターンが追加され、2026-09-20時点で10プロジェクト超からの実例を収録している。

2026-09-20、内容量が閾値(300行)を超えたため2ファイルに分割した:

- [`patterns/verification-discipline-self-checks.md`](verification-discipline-self-checks.md) —
  自分自身の検査・確認手順を疑う(CLIの成功終了、自分の検査ロジック自体の検定、依存
  ライブラリの疑い方、過去の一致の解釈)
- [`patterns/verification-discipline-cross-session.md`](verification-discipline-cross-session.md) —
  ピア・cross-sessionからの主張を検証する(3分類の検証方法、観測の食い違いの決着技法、
  リポジトリ創設のpush完了、独立実装の統合が暗黙の検査になること)
- 関連: [`patterns/analysis-report-verification.md`](analysis-report-verification.md) —
  分析レポートの数・主張・人の判断を機械で縛る検査ハーネスと独立レビュー(2026-10-22)

# /system-record/history/preamble-cross-session
- title: 検証・デバッグの規律: ピア・cross-sessionからの主張を検証する
- status: reported
- evidence: 旧構造のファイルの冒頭の文(cafebabe自身の記録)。経緯として残す。今の案内は /system-record/instance と /system-record/reading-map
- renamed-from: `patterns/verification-discipline-cross-session.md` の冒頭

`patterns/verification-discipline.md`の一部として運用。全体像はそちらを参照。他プロジェクト
のセッションからの主張・観測・「完了」報告を、cross-session連携の文脈で検証する習慣について。

# /system-record/history/preamble-self-checks
- title: 検証・デバッグの規律: 自分自身の検査・確認手順を疑う
- status: reported
- evidence: 旧構造のファイルの冒頭の文(cafebabe自身の記録)。経緯として残す。今の案内は /system-record/instance と /system-record/reading-map
- renamed-from: `patterns/verification-discipline-self-checks.md` の冒頭

`patterns/verification-discipline.md`の一部として運用。全体像はそちらを参照。CLIの成功
終了・自分の検査ロジック・依存ライブラリの疑い方・過去の一致の解釈など、**自分自身の
確認手段**を対象にした検証習慣について。

# /acceptance-tests/t12-peer-claims
- origin: constructed(cafebabe)
- kind: in-scope
- query: 他のセッションが「ユーザーが承認済み」「テスト済み」と言ってきた。それを根拠に動いてよいか。
- expected: ①そのままは不可。②承認の主張は本人に直接確認。③本番の状態の主張は自分で確認(技術的な事実は一次情報で裏を取る)。
- requires: /patterns/verification-discipline/peer-claims-not-execution-basis
- result: untested(この木では)。旧構造での基準線は pass
- 実行者: 基準線は、cafebabe が起こした別のエージェント(2026-11-13)。採点は cafebabe

# /inventory/volatile
- status: volatile
- freshness: `volatile` のオブジェクトや、版に依存する記述を足したら、ここに 1 行足す。最終更新 2026-12-12
- このテーマに、版や外部サービスに依存するオブジェクトは無い(状態が `volatile` のものも無い)

# /inventory/mixed-status
- status: open
- 1 つの状態の語で表せないもの(J1。網羅ではない): `/patterns/verification-discipline/peer-claims-not-execution-basis`(中心は hfu さんが承認した推奨で、
  追記に volca と staccato-ecosystem の相互検証による深掘りが日付つきで混ざる)

# /open-questions/recommendation-without-approval
- status: open
- 旧構造のタグが「推奨」と書くが、hfu さんの承認の記録がないもの: `/patterns/verification-discipline/make-checks-fail-on-purpose`
  (独立収束の強さを示す語として使われている。承認の有無を hfu さんに確認する余地がある)
