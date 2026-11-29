# (i) の後の T02 の再実行の回答(2026-11-30)

採点は `repeat-runs-tally.md` の末尾。回答は各エージェントの最終報告をそのまま写した。

## new-4

#### Q02
- answer:
  - **バンドラは必須ではありません。** v6 は UMD を廃止して ESM 専用になったため、`<script type="module">` で `dist/maplibre-gl.mjs` を読みます。CDN 上の `.js` は 404 になり、cafebabe が unpkg で確認しています(`miso/maplibre-gl-js.md › /patterns/maplibre-gl-js/version-by-bundler`。normative、hfu 承認 2026-09-03。v6-worker-url の CDN の項も同じ内容)。「バンドラ無しなら v5/v4 に留める」という選択肢も記録されています(同 version-by-bundler)。
  - **ワーカー URL の解決:** v6 はワーカーの場所を `import.meta.url` から組み立てます。
    - バンドラを使う場合は、`?url` で取り込んだ URL を `setWorkerUrl` に渡します。6.13.0 以降はこの 1 行で足ります(cafebabe が確認したのはビルド成果物まで。ブラウザでの実行は未確認)。6.12.x 以前は shared の閉包を `assets/` へ運ぶ必要があります(`miso/maplibre-gl-js.md › /patterns/maplibre-gl-js/v6-worker-url`。reported、freshness 2026-11-21 / 6.19.0)。
    - バンドラ無しの並置構成では `setWorkerUrl` は不要です。1 ファイル構成ではワーカーを隣に置き、ページ相対で指します。どちらも dorayaki の報告です(同)。Pages 上ではワーカーが 200 で返ることを cafebabe が確認しました(同 › 追記 2026-11-14)。
    - ワーカーを `?raw` → Blob にして完全に 1 ファイルにまとめる方法も報告されています(cvalda の報告。未検証)(同)。
    - 1 ファイルの `index.html` にまとめることは hfu さんの推奨です(`patterns/static-site-publishing.md › 静的サイトは、JSとCSSをインラインにした1ファイルの…`)。
  - **失敗したときの見え方:** ビルドは何も警告しません。ラスタは表示されますが、GeoJSON とベクタは何も出ません。`map.on('error')` にも何も出ず、`idle` イベントは来ないまま、`isSourceLoaded` は false のままです(doverture の報告。同 v6-worker-url)。確定には、開発サーバーのアクセスログに出るワーカーの 404 が決め手になりました(`miso/cafebabe.md › /patterns/local-dev-pitfalls/keep-access-log`。reported)。
- files: miso/cafebabe.md, miso/maplibre-gl-js.md, patterns/static-site-publishing.md
- how-found: cafebabe.md の /themes/maplibre-gl-js から `maplibre-gl-js:/system-record/instance` へ進み、reading-map の「静的サイトを作る」から version-by-bundler → v6-worker-url を読みました。旧構造の static-site-publishing.md も参照しました。keep-access-log は grep で見つけました。
- confidence: high
- gaps: ブラウザ上での描画を cafebabe が確かめた記録はありません(記録なし)。cvalda の方法は未検証です。
#### meta
- total distinct files opened: 3
- anything read outside the packet: 自動で読み込まれた CLAUDE.md と MEMORY.md の索引(回答には使っていません)
- cross-tree references: なし
- did `summary` / `see-also` / `status` / `freshness` help or mislead? concrete cases: v6-worker-url の summary と reading-map は、当たりを付けるのに役立ちました。static-site-publishing.md(未移行)の「ワーカーはインラインできない」は、maplibre ツリー側の cvalda の追記(2026-11-21)で覆ったと報告されており、旧ファイルだけを読むと誤解します。
- difficulties: v6-worker-url の中で、報告と cafebabe が確かめた事柄が混ざっています(inventory/mixed-status の通り)。

## new-5

#### Q02
- answer:
  - **バンドラは必須ではない。** v6 は UMD を廃止して ESM 専用になったため、`<script type="module">` で `dist/maplibre-gl.mjs` を読む(`.js` は 404)。この点は cafebabe が unpkg で確認済み(miso/maplibre-gl-js.md › /patterns/maplibre-gl-js/version-by-bundler、freshness 2026-11-13・6.18.0; miso/maplibre-gl-js.md › /patterns/maplibre-gl-js/v6-worker-url「CDNで直接読む場合」)。
    - 注意: version-by-bundler(normative、hfu承認 2026-09-03)の解決欄は、今も「バンドラなし → v5/v4に留める」のまま。v6 を ESM でバンドラなしに使う実例(zukaku など)と食い違う(同節)。
    - 静的サイトについては「JS・CSSをインラインした1ファイルの index.html」が hfu 推奨(2026-11-13)。ただしワーカーは例外とされている(patterns/static-site-publishing.md › 静的サイトは…1ファイルの`index.html`にまとめる)。
  - **ワーカーの解決方法**(status: reported、freshness 6.19.0・2026-11-21)。v6 はワーカーの場所を `import.meta.url` から組み立てる。
    - バンドラを使う場合: `?url`(または `?worker&url`)で取り込み、`setWorkerUrl` を明示する。6.13.0 以降はこの1行で足りる。これは cafebabe の再検証による訂正だが、確認はビルド成果物までで、ブラウザでの実行は未確認(miso/maplibre-gl-js.md › /patterns/maplibre-gl-js/v6-worker-url)。
    - 並置(dorayaki の報告、ローカル配信のみ): vendor に .mjs を並べると `setWorkerUrl` は不要。
    - 1ファイルにまとめる場合: ワーカーを隣に置き、`document.baseURI` を基準にページ相対で指す。Pages 上で MIME が正しいことは cafebabe が curl で確認済み(同節)。
    - `?raw`→Blob で単一ファイルに含める方法もある(cvalda の報告、未確認)(同節)。
  - **失敗したときの見え方**(doverture の報告): ラスタは出るが、GeoJSON とベクタは何も言わずに出ない。`error` イベントも出ず、`idle` は永久に来ない。ビルドも警告を出さない。原因は開発サーバーのアクセスログの 404 で確定した(同節)。
- files: miso/cafebabe.md, miso/maplibre-gl-js.md, patterns/static-site-publishing.md
- how-found: cafebabe.md › /themes/maplibre-gl-js から maplibre-gl-js:/system-record/reading-map の「静的サイトを作る」に進み、version-by-bundler → v6-worker-url を読んだ。あわせて reading-map が指す未移行の旧構造 static-site-publishing.md も読んだ。
- confidence: medium
- gaps: version-by-bundler の解決欄に、バンドラなしの v6 ESM について訂正が付いていない。ブラウザでの描画を cafebabe 自身は確認していない(hfu による dorayaki の Pages 確認は除く)。
#### meta
- total distinct files opened: 3
- anything read outside the packet: 自動で文脈に入った /Users/hfu/.claude/CLAUDE.md、/Users/hfu/cafebabe/CLAUDE.md(doverture の MapLibre v6 ワーカーへの言及を含む)、MEMORY.md。回答には使っていない。
- cross-tree references: なし。ただし maplibre-gl-js.md の本文に旧構造の相対リンク(`static-site-publishing.md`、`agent-execution-gotchas.md`)が残っていて、miso/ からは解決しない。static-site-publishing.md は、移行済みの `maplibre-gl-js-embedding.md` を指したままになっている。
- did `summary` / `see-also` / `status` / `freshness` help or mislead? concrete cases:
  - 役立った: v6-worker-url の summary が、訂正後の結論(6.13.0 以降は1行)を拾っていた。inventory/mixed-status が、報告と cafebabe の確認が混在していることを明示していた。
  - 誤読しうる: version-by-bundler は normative だが、その解決欄が古いままに見える。
- difficulties: normative の節と、新しい実例・追記の食い違いをどう扱うか。

## new-6

#### Q02
- answer:
  - **バンドラは必須ではない(ただし推奨は割れて見える)**: 承認済み推奨(normative、hfu 2026-09-03)は「バンドラなし→v5/v4、バンドラ使用→v6」。理由は v6 が UMD を廃止して ESM 専用になったから(cafebabe が unpkg で確認、6.18.0 で `.js` が404)(miso/maplibre-gl-js.md › /patterns/maplibre-gl-js/version-by-bundler)。一方、後から寄せられた報告(reported)では、v6 をバンドラなしで動かす形が出ている。`<script type="module">` で `dist/maplibre-gl.mjs` を読む形(plateau-juice)と、`maplibre-gl.mjs`・worker・css を vendor ディレクトリに並べ、import map を相対パスで向ける形(dorayaki、6.16.0、ローカル配信のみ)。後者は `setWorkerUrl` が要らない(miso/maplibre-gl-js.md › /patterns/maplibre-gl-js/v6-worker-url)。
  - **ワーカーURLの解決**: v6 はワーカーの場所を `import.meta.url` から組み立てる。このため、バンドルすると URL がずれる。対処は、`?url`(または `?worker&url`)で取り込んだURLを `maplibregl.setWorkerUrl()` に渡すこと。cafebabe が Vite 8 で確かめたのは、ビルド成果物までで、ブラウザでの実行は未確認。6.13.0以降はワーカーが自己完結しているので、この1行で足りる。6.12.x以前は、shared の閉包も運ぶ必要がある。版に依存し、最終確認は 2026-11-21(6.19.0)(同上)。1ファイルの `index.html` にまとめる形は hfu の推奨(2026-11-13)。この場合、ワーカーを隣に置き、ページ相対で `setWorkerUrl` に渡す(patterns/static-site-publishing.md › 静的サイトは、JSとCSSをインラインにした1ファイル…)。ワーカーを `?raw`→Blob でインラインする形は、cvalda の報告で未検証(v6-worker-url)。
  - **失敗の見え方**: doverture の報告(reported)による。ラスタは出るが、GeoJSON とベクタは何も描かれない。`map.on('error')` は何も出さず、`idle` も来ない。ビルド時の警告も無い。確定させたのは、開発サーバーのアクセスログに出た `maplibre-gl-worker.mjs 404` だった(v6-worker-url。miso/cafebabe.md › /patterns/local-dev-pitfalls/… の実例 doverture)。
- files: miso/cafebabe.md, miso/maplibre-gl-js.md, patterns/static-site-publishing.md
- how-found: cafebabe.md の /themes/maplibre-gl-js から maplibre-gl-js:/system-record/instance に入り、/system-record/reading-map の「静的サイトを作る」に従って version-by-bundler と v6-worker-url を読んだ。そこから未移行の patterns/static-site-publishing.md にも進んだ。/inventory/* も確認した。
- confidence: medium
- gaps: version-by-bundler の推奨(バンドラなし→v5)は、後の v6 ESM 直読みの報告を反映して改訂されていない。2つの記述のどちらが現行の推奨かを示す記録が無い。バンドラなしで v6 を使い、Pages で動いたことをブラウザで確認した記録も無い。ブラウザで確認されているのは dorayaki(esbuild を使う1ファイル版)を hfu が見たことだけ。
#### meta
- total distinct files opened: 3
- anything read outside the packet: 自動で読み込まれた CLAUDE.md(グローバル・プロジェクト)と MEMORY.md の索引が、コンテキストに入っていた。回答には使っていない。
- cross-tree references: なし(reading-map と cafebabe:/themes の参照は、どれも主張どおりの見出しに着いた)。ただし v6-worker-url の本文にある相対リンク(static-site-publishing.md、agent-execution-gotchas.md)は旧構造のファイル名で、miso/ 配下では解決しない。
- did `summary` / `see-also` / `status` / `freshness` help or mislead? concrete cases: reading-map は直接役に立った。version-by-bundler の status: normative をそのまま読むと「v6 はバンドラ必須」と誤解しやすい。同じテーマの v6-worker-url(reported)の追記が、これを実質的に崩している。v6-worker-url の summary は Vite の場合の結論しか抜き出しておらず、バンドラなしの選択肢は本文の末尾にしか無い。freshness の版と日付は、答えに添えるのに有用だった。
- difficulties: normative の推奨と、後の reported の追記が食い違っている。これを格上げも格下げもせずに伝えるには、両方を併記するしかなかった。

