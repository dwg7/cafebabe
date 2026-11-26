# 段階 1 の盲検(2 回目のパケット)の回答の全文

パケット `packet2`(テストと基準線の記録を除き、漏れを検査済み)だけを読ませた、別の文脈のエージェントの出力そのまま(2026-11-27)。採点は `RESULTS-2.md`。

### Q01
- answer:
  - 入口の案内: Open MCT の下に何かを並べる・1画面にまとめるときは、先に plot-telemetry-unresolved を読むこと。MapLibre は旧構造の embedding、tabular map は interoperability を見ること(いずれも未移行)(miso/cafebabe.md › /themes/open-mct)。
  - 構成の実績(status: open の節の中の記述): Display Layout は使わず、「単一の非永続 object provider と単一の view provider」を使い、その中に DOM/SVG を直接組む構成です。m3xx-fleet と sas0 がこう実装していることを kikimimi が確認し、kikimimi 自身もこれに倣いました(miso/open-mct.md › /patterns/open-mct/plot-telemetry-unresolved)。拡張点は objects/composition/objectViews の addProvider です。tabularmaps/do が 4.3.1 で追試しています(reported)(miso/open-mct.md › /patterns/open-mct/extension-points)。
  - MapLibre の計器:
    - view を破棄するときに `map.remove()` を確実に呼びます。実例は sas0 で、タグは一般則です(patterns/maplibre-gl-js-embedding.md › map.remove()を確実に呼ぶ)。
    - iframe よりネイティブ埋め込みを検討します。sas0 は iframe をやめて移行しました。タグは個別事情です(同 › iframe埋め込みよりネイティブ埋め込みを検討する)。
  - tabular map の先行例:
    - tabularmaps/do の部品を sas0 が採択しました。取得(`fetchJson`)、配色(`scale.colors`)、置き場所(`codesUrl`)を外から差し替え可能にし、コミット `1042202` を vendoring しています。
    - 変種として、do-survey は描画コアだけを vendoring し、ツリーは自分で組みました(patterns/interoperability.md › 部品を他のダッシュボードに採択してもらう時は…)。
  - 記録なし: MapLibre と tabular map を同じ Open MCT 画面に並べ終えた完成例。snow-hokkaido が照会したことは記録されていますが、実装の結果は記録されていません(CLAUDE.md › 既知のピア)。
- files: miso/cafebabe.md, miso/open-mct.md, patterns/maplibre-gl-js-embedding.md, patterns/interoperability.md, CLAUDE.md
- how-found: cafebabe.md の /themes/open-mct の「あわせて読む」から辿りました。grep で見出しを出し、該当の節だけを sed で読みました。
- confidence: medium
- gaps: 両方の計器を並べた先行例は記録がありません。

### Q03
- answer:
  - 原因: Open MCT 4.3.1 の `setUrlFromTimeApi` が `getTimeSystem().key` を読みます。`UTCTimeSystem()` を install しただけでは時刻系が選ばれず、undefined のままになります。本体の不具合ではなく、利用側の設定漏れです。
  - 対処: `start()` の前に `openmct.time.setTimeSystem('utc')` と `setMode('fixed', {...})` を呼びます。副作用として URL に `tc.*` が付きます。
  - 確かさ:
    - status: verified です。ただし cafebabe が確かめたのは、4.3.1 の最小ページでの再現だけです。スタックの特定は do-survey の報告です(miso/open-mct.md › /patterns/open-mct/time-system-required)。
    - 「無害なエラー」とする旧記述は訂正されています。`'start'` 内で `router.setPath()` を呼ぶと実害が出ます(kikimimi)(miso/open-mct.md › /patterns/open-mct/bootstrap-pitfalls)。
  - 未解決(open):
    - mapterhorn-monitor と kikimimi への含意は推論で、未検証です(/inventory/unverified-implications)。
    - sas0 の D74 では、エラーが出たまま `'start'` が発火しました。この食い違いの理由は分かっていません(/open-questions/start-event-and-sas0)。
- files: miso/cafebabe.md, miso/open-mct.md
- how-found: reading-map の「うまく動かないとき」から入り、time-system-required の summary と verified 行を読みました。旧記述との関係は bootstrap-pitfalls で確かめました。
- confidence: high
- gaps: なし

### Q04
- answer:
  - 結論として、避けることが推奨されています。
  - 状況(status: open): Plot は証拠が対立しています。
    - sas0 では描画されず、自前の SVG に切り替えました。
    - claude-mct は本体アプリ(4.2.0)では描画できていますが、最小構成では描画されません。
    - 確かなのは、`telemetry.values` に domain を先、range を後に書くことだけです。
    - Display Layout は m3xx-fleet と sas0 が採用しておらず、単一カスタムビューに DOM を直接組んで統合画面を作っています(miso/open-mct.md › /patterns/open-mct/plot-telemetry-unresolved)。
  - 解釈(derived、hfu さんの推奨ではありません): 「Plot、PlanLayout、Display Layout を前提にした設計は避ける」(miso/open-mct.md › /interpretations/open-mct/limits-and-criteria)。
  - 更新方式: Telemetry API を使うのは claude-mct だけです(5秒間隔のポーリング)。ほかは view 内で fetch し、setInterval で再描画しています(reported)(miso/open-mct.md › /patterns/open-mct/request-subscribe-mostly-unused)。
  - 未解決: Plot が描画されない原因(miso/open-mct.md › /open-questions/plot-rendering)。
- files: miso/cafebabe.md, miso/open-mct.md
- how-found: /themes/open-mct の太字の案内と reading-map から、該当の節に直接飛びました。
- confidence: high
- gaps: Plot の原因は未解決です。

### Q10
- answer:
  - 選ぶ基準(cafebabe の解釈で、derived の「案」です。hfu さんの推奨ではありません):
    - ライブ・時系列・多数のストリームを扱うなら有力です。
    - 静的スナップショットを少数の計器で見せるなら必須ではありません。その場合も選ぶなら、理由は「殻(ツリーとビュー切り替え)」だと自覚して選び、Provider の薄い層に閉じ込めます。
    - Plot、PlanLayout、Display Layout を前提にした設計は避けます。
  - 評価の記録(同じ節、derived):
    - 出口が安い、という評価です。
    - 反実仮想が無く、「良かったか」は直接検証できません。
    - cafebabe は claude-mct の主導で創設されたので、評価に利害を持ちます。
    - Plot については 2026-11-13 に「Plot を使えているのは claude-mct だけ」と訂正されています(miso/open-mct.md › /interpretations/open-mct/limits-and-criteria)。
  - 強み(derived): 採用側の声(sas0 が中心)をまとめたものです。三層分離、標準 UI、Provider 拡張点の安定が挙がっています(miso/open-mct.md › /interpretations/open-mct/strengths)。
  - Telemetry API を使わない構成も実用的な標準構成になっています。これは3件の独立収束と、stars への助言からの実装による報告です(miso/open-mct.md › /patterns/open-mct/request-subscribe-mostly-unused)。
- files: miso/open-mct.md
- how-found: reading-map の「Open MCT を選ぶかどうか」から、2つの interpretations の節を読みました。
- confidence: high
- gaps: 未検証の仮説として、自前の殻を作る費用と、事前知識の薄さが試行錯誤を増やすかどうかが残っています(同節)。

### Q21
- answer:
  - 推奨(hfu さんの推奨、2026-11-13): JS と CSS をインラインにした1ファイルの `index.html` にまとめ、ハッシュつきのファイル名を使いません。
    - 例外として、MapLibre 6 のワーカーは隣に固定名で置きます。
    - 実例は dorayaki です。`main:/docs` で `docs/` の中身は `.nojekyll`・`index.html`・ワーカー・`tiles/` だけでした。cafebabe が curl で確かめ、ブラウザでは hfu さんが確かめました(patterns/static-site-publishing.md › 静的サイトは…1ファイルの`index.html`にまとめる…)。
  - `.nojekyll`:
    - 無いと、フロントマターの無い md が生の `.md` としても、変換された `.html` としても配信されます。cafebabe が 2026-11-13 に確認し、sas0 の旧観察を訂正しました(patterns/markdown-file-conventions.md › 横断ドキュメントは自分のDECISIONS.mdに混ぜず、独立させる)。
    - 公開元をリポジトリルートにすると、CLAUDE.md なども公開されます。`docs/` に限定すれば配信対象外になります(同 › GitHub Pagesをリポジトリルートから公開すると…)。
  - Pages の有効化: `gh api` に `source[path]=/docs` を渡して行い、ビルド完了はポーリングで確かめます(同 › GitHub Pagesの有効化は`gh api`で完結できる…)。
  - 成果物のコミットに関わる注意:
    - `.gitignore` に `data/` と書くと `docs/data/` まで無視されます。ルート直下だけなら `/data/` と書きます(reported)(miso/cafebabe.md › /patterns/local-dev-pitfalls/gitignore-data-slash)。
    - Pages は CSS/JS を10分キャッシュします(miso/open-mct.md › /patterns/open-mct/kiosk-mode)。
  - 記録なし: CNAME についての記述はありません。ビルド成果物を `docs/` にコミットするか CI で生成するか、という慣行そのものも記録がありません。
- files: README.md(grep のみ), patterns/static-site-publishing.md, patterns/markdown-file-conventions.md, miso/cafebabe.md, miso/open-mct.md, patterns/ci-cd-pitfalls.md(見出しのみ)
- how-found: /themes/not-yet-migrated から README を grep し、static-site-publishing を全文読みました。その「関連」から各節に飛び、CNAME はパケット全体を grep しました。
- confidence: medium
- gaps: CNAME と、ビルド成果物のコミット方針の記録がありません。

### meta
- total distinct files opened: 10(miso/cafebabe.md, miso/open-mct.md, patterns/interoperability.md, patterns/maplibre-gl-js-embedding.md, patterns/static-site-publishing.md, patterns/markdown-file-conventions.md, patterns/ci-cd-pitfalls.md, README.md, CLAUDE.md, PROJECTS.md。最後の4つは grep の行だけです)
- anything read outside the packet: なし
- did the `summary` / `status` / `verified` lines help or mislead?
  - 役立った点:
    - time-system-required の verified 行は、確かめた範囲(最小ページだけ)と未検証の部分を明示していて、格上げを防げました。
    - limits-and-criteria の evidence 行「案で、hfuさんの推奨ではない」は Q10 で決定的でした。
    - bootstrap-pitfalls の summary が、より新しい節へ誘導していたのも有効でした。
  - 惜しい点: plot-telemetry-unresolved は status: open ですが、Display Layout 回避の部分はほぼ確立した実務指針で、節全体が open だと強さが読み取りにくくなっています。
- anything contradictory, stale, or confusing in the miso files:
  - bootstrap-pitfalls の本文は今も「無害なエラー」「原因は特定できていない」と書いており、summary と time-system-required で上書きされる形です。読み方の規則(miso/open-mct.md › /system-record/instance)を知らないと誤読します。
  - strengths の本文は「3プロジェクト」「`patterns/open-mct-operations.md`既述」と旧構造を参照しています(miso/open-mct.md › /interpretations/open-mct/strengths)。
  - /sources/contributing-projects の表は 2026-09-01 時点で古いことが明記されています。
- difficulties: Q01 と Q21 は未移行の旧ファイルに跨り、Q21 の CNAME や成果物コミットは grep でしか「記録なし」を確かめられませんでした。
