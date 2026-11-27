# B1 の盲検(packet4、T01・T02)の回答(別の文脈のエージェントの出力そのまま、2026-11-27)

### Q01
- answer:
  - **先行例(いずれも報告)**
    - snow-hokkaido: Open MCT 4.3.1 の下に、MapLibre の計器と tabularmaps の計器を別々のリーフとして並べています。tabularmaps 側は `tabularmaps/do` の描画コアを vendoring しています(`PROJECTS.md › 一覧表の snow-hokkaido 行`)。この構成はまだ実装中です(`miso/open-mct.md › /interpretations/open-mct/limits-and-criteria`、status: derived)。得た知見は後で戻す予定とされています(`CLAUDE.md › 既知のピア`)。
    - sas0: MapLibre を Open MCT の計器としてネイティブに埋め込んでいます(`miso/maplibre-gl-js.md › /patterns/maplibre-gl-js/map-remove-on-destroy`)。iframe 方式は試したうえで放棄しました(`… › /patterns/maplibre-gl-js/native-over-iframe`)。さらに do の tabular map を、既存の計器の表示切替として採択しています(`patterns/interoperability.md › 部品を他のダッシュボードに採択してもらう時は…`)。
    - do-survey: tabular map の描画コアだけを vendoring し、ツリーは自分で組みました(同じ節の「変種」)。
  - **ノウハウ**
    - ビューを破棄するときに `map.remove()` を必ず呼びます。呼ばないと WebGL のコンテキストがリークします(map-remove-on-destroy、reported、単一事例)。
    - 部品側に「取得(fetchJson)・配色(scale.colors)・置き場所(codesUrl)」を外から差し替える口を用意し、コミットハッシュを記録して vendoring します(interoperability、一般則タグ)。
    - Display Layout は使わず、単一のカスタムビューの中で DOM を直接組みます(`miso/open-mct.md › /patterns/open-mct/plot-telemetry-unresolved`、**status: open**)。
    - provider の三点セットと、カスタム type でビュー切替の選択肢を絞る方法(`… › /patterns/open-mct/extension-points`、`… › /patterns/open-mct/custom-types`、いずれも reported)。
    - `start()` の前に `setTimeSystem('utc')` と `setMode('fixed',…)` を呼びます(`… › /patterns/open-mct/time-system-required`、**verified**:4.3.1 の最小ページで 2026-10-22 に確認)。
    - Espresso の暗色テーマでは、浮いたパネルに専用の面色トークンを用意します(`… › /patterns/open-mct/kiosk-mode`、reported、2026-09-20 の訂正)。
  - 記録なし: snow-hokkaido の実装から得た教訓。MapLibre と tabular map を同じ画面で連動させる方法。
- files: miso/cafebabe.md, miso/open-mct.md, miso/maplibre-gl-js.md, patterns/interoperability.md, PROJECTS.md, CLAUDE.md
- how-found:
  - 起点は `cafebabe.md › /themes/open-mct` の「あわせて読む」です。
  - そこから `open-mct:/patterns/open-mct/plot-telemetry-unresolved`、`maplibre-gl-js:/patterns/maplibre-gl-js/map-remove-on-destroy`、同じく `native-over-iframe`、旧構造の interoperability.md を辿りました。
  - snow-hokkaido は、パケット内を grep して PROJECTS.md と CLAUDE.md で見つけました。
- confidence: medium
- gaps: snow-hokkaido の知見がまだ戻っていません。並べる構成そのものの検証もありません。

### Q02
- answer:
  - **バンドラは必須ではありません。**
    - v6 は ESM 専用です。CDN から直接読むなら `<script type="module">` で `dist/maplibre-gl.mjs` を読みます。v6.11.2 で `.js` が 404、`.mjs` が 200 になることを cafebabe が確認しています(`miso/maplibre-gl-js.md › /patterns/maplibre-gl-js/v6-worker-url`、freshness 2026-11-21、6.19.0)。
    - 一方、**normative**(hfu、2026-09-03)の推奨は「バンドラが無ければ v5 か v4、あれば v6」です(`… › /patterns/maplibre-gl-js/version-by-bundler`)。
    - 静的サイトは、JS と CSS をインラインにした 1 ファイルの `index.html` にまとめるのが推奨です(`patterns/static-site-publishing.md › 静的サイトは…1ファイル`、推奨:hfu、2026-11-13)。
  - **ワーカーの URL**(すべて v6-worker-url の本文と追記)
    - バンドラを使う場合は `setWorkerUrl` を明示します。6.13.0 以降は `?url` か `?worker&url` の 1 行で足ります。cafebabe が確認したのは Vite 8 のビルド成果物までで、ブラウザでの実行は未確認です。
    - 6.12.x 以前は、ワーカーが import する shared ファイルまで含めて、必要なファイルを全部運ぶ必要があります。
    - バンドラを使わない並置の形(dorayaki の報告、ローカル配信のみ): ファイルを隣に置けば `setWorkerUrl` は要りません。
    - 1 ファイルの形(dorayaki の報告): `setWorkerUrl(new URL("maplibre-gl-worker.mjs", document.baseURI).href)` でページ相対に指します。Pages 上でワーカーが `text/javascript` で返ることは cafebabe が curl で確認しました。ブラウザでの描画は hfu さんが確認しています(static-site-publishing の実例)。
    - cvalda の報告では、`?raw`→Blob の形でワーカーまで 1 ファイルにインラインできました。
  - **失敗したときの見え方**(doverture の報告)
    - ラスタは表示されますが、GeoJSON とベクタは黙って描かれません。
    - `map.on('error')` には何も出ず、`idle` も来ません。
    - 原因は開発サーバーのアクセスログの 404 で確定しました(`miso/cafebabe.md › /patterns/local-dev-pitfalls/keep-access-log`)。
- files: miso/cafebabe.md, miso/maplibre-gl-js.md, patterns/static-site-publishing.md
- how-found: `cafebabe.md › /themes/maplibre-gl-js` から入り、`maplibre-gl-js:/system-record/reading-map` の「静的サイトを作る」の順に version-by-bundler、v6-worker-url を読み、最後に旧構造の static-site-publishing.md を読みました。
- confidence: high
- gaps:
  - normative の「バンドラなしなら v5」は、その後の報告(v6 をバンドラなしで使えた例)で更新されていません。
  - static-site-publishing の「ワーカーはインラインできない」は、cvalda の報告の後も直されていません。

### meta
- total distinct files opened: 7(miso の 3 ファイル、interoperability.md、static-site-publishing.md、PROJECTS.md、CLAUDE.md。CLAUDE.md と PROJECTS.md は部分的に読みました)。ほかに、patterns/*.md とルート直下の *.md を grep しました。
- anything read outside the packet:
  - 自動で文脈に入ったもの: /Users/hfu/.claude/CLAUDE.md、/Users/hfu/cafebabe/CLAUDE.md、MEMORY.md の索引。本番の CLAUDE.md には snow-hokkaido の記述がありましたが使っていません。答えではパケット内の CLAUDE.md を引用しました。
  - ツールが大きな出力を自動保存した ~/.claude/projects/…/tool-results/b53ecviw7.txt を読みました。中身はパケットの open-mct.md の抜粋だけです。
- cross-tree references: `tree:/path` 形式の参照はすべて正しく辿れました(なし)。ただ、miso の中の相対リンク(`static-site-publishing.md`、`agent-execution-gotchas.md`)と、static-site-publishing.md から `maplibre-gl-js-embedding.md` へのリンクは、パケット内のファイルに解決できません。
- did `summary` / `see-also` / `status` / `freshness` help or mislead?:
  - 役立った例: v6-worker-url の summary(「6.13.0以降なら1行」)は、本文末尾の訂正と一致していて有用でした。
  - 役立った例: plot-telemetry-unresolved の status: open が、Display Layout を避けるという助言の確度を正しく示していました。
  - 規約違反: version-by-bundler は normative なのに `- approved:` 行がありません。承認の記述が generality の行に入り、しかも renamed-from の後ろで行が途中で切れています。
  - 見落としやすさ: /themes/open-mct の「先行例の探し方」は snow-hokkaido に触れていません。最も直接的な先行例は grep でしか見つかりませんでした。
- difficulties: Q01 の最も直接的な先行例が、PROJECTS.md と CLAUDE.md の登録情報にしかありませんでした。旧構造の推奨文と、新しい追記の報告との食い違いを、どちらも格上げせずに併記する必要がありました。
