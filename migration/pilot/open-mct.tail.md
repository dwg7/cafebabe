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
