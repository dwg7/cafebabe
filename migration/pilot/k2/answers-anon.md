=== A01 (question T02)
  - **バンドラは必須ではない(ただし推奨は割れて見える)**: 承認済み推奨(normative、hfu 2026-09-03)は「バンドラなし→v5/v4、バンドラ使用→v6」。理由は v6 が UMD を廃止して ESM 専用になったから(cafebabe が unpkg で確認、6.18.0 で `.js` が404)[出典]。一方、後から寄せられた報告(reported)では、v6 をバンドラなしで動かす形が出ている。`<script type="module">` で `dist/maplibre-gl.mjs` を読む形(plateau-juice)と、`maplibre-gl.mjs`・worker・css を vendor ディレクトリに並べ、import map を相対パスで向ける形(dorayaki、6.16.0、ローカル配信のみ)。後者は `setWorkerUrl` が要らない[出典]。
  - **ワーカーURLの解決**: v6 はワーカーの場所を `import.meta.url` から組み立てる。このため、バンドルすると URL がずれる。対処は、`?url`(または `?worker&url`)で取り込んだURLを `maplibregl.setWorkerUrl()` に渡すこと。cafebabe が Vite 8 で確かめたのは、ビルド成果物までで、ブラウザでの実行は未確認。6.13.0以降はワーカーが自己完結しているので、この1行で足りる。6.12.x以前は、shared の閉包も運ぶ必要がある。版に依存し、最終確認は 2026-11-21(6.19.0)(同上)。1ファイルの `index.html` にまとめる形は hfu の推奨(2026-11-13)。この場合、ワーカーを隣に置き、ページ相対で `setWorkerUrl` に渡す[出典]。ワーカーを `?raw`→Blob でインラインする形は、cvalda の報告で未検証(v6-worker-url)。
  - **失敗の見え方**: doverture の報告(reported)による。ラスタは出るが、GeoJSON とベクタは何も描かれない。`map.on('error')` は何も出さず、`idle` も来ない。ビルド時の警告も無い。確定させたのは、開発サーバーのアクセスログに出た `maplibre-gl-worker.mjs 404` だった[出典]。

=== A02 (question T02)
  - バンドラ: hfu さん承認の推奨(2026-09-03)は「バンドラなしなら v5(5.24.0)か v4、バンドラありなら v6」。v6 は UMD を廃止して ESM のみになっており、`.js` は 404 になる(cafebabe が 2026-11-13 に unpkg で確認)([出典]、normative)。
  - バンドラなしで v6 を使う方法: `<script type="module">` で `.mjs` を読む([出典])。または `.mjs` とワーカーを並べて置き、import map で向ける。こうすると `setWorkerUrl` は要らない(dorayaki の報告。ローカル配信のみ、同節)。静的サイトは JS と CSS をインラインにした 1 ファイルの `index.html` にまとめ、ワーカーだけ隣に置く、というのが hfu さんの推奨(2026-11-13)[出典]。
  - ワーカーの URL: ワーカーの場所は `import.meta.url` から組み立てられるので、バンドルすると URL がずれる。`?url` か `?worker&url` でワーカーを取り出し、`setWorkerUrl` で指定する。6.13.0 以降はワーカーが自己完結しており、この 1 行で足りる(cafebabe が確認、最終確認 6.19.0、2026-11-21)。6.12.x 以前は shared の import まで含めて閉包を運ぶ必要がある。1 ファイルにまとめる場合は `new URL("maplibre-gl-worker.mjs", document.baseURI)` で指す。ワーカーまでインラインにする方法(`?raw`→Blob)もあるが、これは cvalda の報告で未確認。
  - 失敗の見え方: ラスタは表示されるのに、GeoJSON とベクタは何も言わずに描かれない。`map.on('error')` に何も出ず、`idle` も来ない。原因はアクセスログの 404 で確定した(doverture の報告。[出典])。非表示のペインでも似た症状が出る。

=== A03 (question T01)
  - 先行例: snow-hokkaido は、Open MCT 4.3.1 の下に MapLibre 計器と tabularmaps 計器を別々のリーフとして並べている。tabularmaps 計器は `tabularmaps/do` の描画コアを vendoring(複製)したもの[出典]。[出典] では「実装中」とされている。ほかに tabular map を組み込んだ例として、sas0(do の部品全体を採用)と do-survey(描画コアだけ)がある[出典]。
  - 部品の取り込み方(タグは一般則): 取得(`fetchJson`)、配色(`scale.colors`)、置き場所(`codesUrl`)の3点を外から差し替えられるようにし、データの解釈だけを部品側に残す。配布は vendoring にして、複製元のコミットハッシュを記録する。変種として、組み込み先の次元数が部品の既定の構造と合わないときは、描画コアだけを借りてツリーと provider を自分で書く(do-survey の例)[出典]。
  - MapLibre の埋め込み方: ビューを破棄するときに `map.remove()` を必ず呼ぶ(一般則)。iframe ではなく、計器として直接埋め込む(個別事情。どちらも sas0 の例)[出典]。
  - Open MCT 側の作り方: objects/composition/objectViews の provider を組み合わせる(status: reported。tabularmaps/do が 4.3.1 で追試)[出典]。Plot と Display Layout は避け、1つのカスタムビューの中で DOM を直接組み立てる(status: open。結論は出ていない)[出典]。
  - 記録なし: snow-hokkaido の実装から得た知見(MapLibre 計器と tabular 計器を並べたときの不具合や設計判断)。cafebabe が自分で確かめた記録(verified)もない[出典]。

=== A04 (question T02)
  - **バンドラは必須ではない。** v6 は UMD を廃止して ESM 専用になったため、`<script type="module">` で `dist/maplibre-gl.mjs` を読む(`.js` は 404)。この点は cafebabe が unpkg で確認済み[出典]。
    - 注意: version-by-bundler(normative、hfu承認 2026-09-03)の解決欄は、今も「バンドラなし → v5/v4に留める」のまま。v6 を ESM でバンドラなしに使う実例(zukaku など)と食い違う(同節)。
    - 静的サイトについては「JS・CSSをインラインした1ファイルの index.html」が hfu 推奨(2026-11-13)。ただしワーカーは例外とされている[出典]。
  - **ワーカーの解決方法**(status: reported、freshness 6.19.0・2026-11-21)。v6 はワーカーの場所を `import.meta.url` から組み立てる。
    - バンドラを使う場合: `?url`(または `?worker&url`)で取り込み、`setWorkerUrl` を明示する。6.13.0 以降はこの1行で足りる。これは cafebabe の再検証による訂正だが、確認はビルド成果物までで、ブラウザでの実行は未確認[出典]。
    - 並置(dorayaki の報告、ローカル配信のみ): vendor に .mjs を並べると `setWorkerUrl` は不要。
    - 1ファイルにまとめる場合: ワーカーを隣に置き、`document.baseURI` を基準にページ相対で指す。Pages 上で MIME が正しいことは cafebabe が curl で確認済み(同節)。
    - `?raw`→Blob で単一ファイルに含める方法もある(cvalda の報告、未確認)(同節)。
  - **失敗したときの見え方**(doverture の報告): ラスタは出るが、GeoJSON とベクタは何も言わずに出ない。`error` イベントも出ず、`idle` は永久に来ない。ビルドも警告を出さない。原因は開発サーバーのアクセスログの 404 で確定した(同節)。

=== A05 (question T02)
  - バンドラは必須ではない。dorayaki は`maplibre-gl.mjs`・ワーカー・CSS を`docs/vendor/`に並べ、相対パスの import map で読む形にした。`import.meta.url`がそのファイル自身になるので、ワーカーは隣から解決され、`setWorkerUrl`は要らない。これは報告で、確認はローカル配信のみ[出典]。v6 は ESM だけなので、CDN からは`.mjs`を`<script type="module">`で読む(同節)。hfu さんの推奨は、JS と CSS をインラインにした1ファイルの`index.html`にまとめ、ワーカーだけを隣に固定名で置いてページ相対で指す形[出典]。
  - バンドラで取り込む場合は`?url`で読み込み、`setWorkerUrl`で場所を明示する。1ファイルにまとめた場合は`setWorkerUrl(new URL("maplibre-gl-worker.mjs", document.baseURI).href)`で指す。6.12.x以前はワーカーが shared を import するので、依存の閉包ごと`assets/`へ運ぶ必要がある。6.13.0以降はワーカーが自己完結している(cafebabe がビルド成果物で確認。ブラウザでの実行は未確認)(embedding 同節、2026-11-13訂正)。cvalda からは、`?raw`→Blob→`setWorkerUrl`でワーカーまで1ファイルに収められたという報告がある(未確認、同節 2026-11-21追記)。
  - 失敗の見え方: ラスタは表示されるのに、GeoJSON とベクタは何も出ない。`error`イベントは出ず、`idle`も来ない。ビルドも警告を出さない。開発サーバーのアクセスログに出る404で確定できる[出典]。

=== A06 (question T01)
  - 読む順番: 案内は、Open MCT の下に何かを並べるときは先に [出典] を読むよう指示しています[出典]。
  - 1画面にまとめる方法: m3xx-fleet と sas0 は Display Layout を採用していません。「単一の非永続 object provider + 単一の view provider」を使い、`view().show(element)` の中で直接 DOM を組み立てています。kikimimi もこれに倣いました。Plot は状態が `open`(未解決)で、sas0 では描画されず自前 SVG に切り替えました[出典]。
  - 拡張ポイント: `objects.addProvider` + `composition.addProvider`、必要に応じて `objectViews.addProvider` を使います。3件が独立に同じ結論に達し、tabularmaps/do が 4.3.1 で追試しています[出典]。
  - MapLibre 計器:
    - view を破棄するときに `map.remove()` を呼びます。呼ばないと WebGL コンテキストがリークします[出典]。
    - iframe より、ネイティブに埋め込む形が推奨されています[出典]。
    - Open MCT 計器の中で `raster-resampling:'nearest'` が真っ黒に描かれたという報告があります。再現はされていません[出典]。
  - tabular map 計器: tabularmaps/do が部品を作り、sas0 が採り入れた先行例があります。部品側に `create({fetchJson, codesUrl, colors})` という注入口を設け、sas0 はコミットハッシュを記録したうえで vendoring しました。変種として、do-survey は描画コア `TabularMap.create` だけを vendoring し、ツリーは自前で組みました[出典]。
  - 記録なし: MapLibre 計器と tabular map 計器を同じ画面に並べた完成例はありません。snow-hokkaido は「実装中」とだけ記されています[出典]。

=== A07 (question T01)
  - **先行例**: `snow-hokkaido` が、Open MCT 4.3.1 の下に MapLibre 計器と tabularmaps 計器を別々のリーフとして並べる構成を取っている。tabularmaps 計器のほうは `tabularmaps/do` の描画コアを vendoring したもの[出典]。ただしこれは「実装中」の段階で、知見はまだ戻ってきていない[出典]。記録なし: その完成形や結果。
  - **tabular map の組み込み**: 次の 2 つの型が記録されている。
    - 部品をまるごと採択する型: do→sas0。`create({fetchJson, codesUrl, colors})` で取得・配色・置き場所を外から差し替えられるようにし、コミットハッシュを記録して vendoring する。
    - 描画コアの `TabularMap.create` だけを借りる型: do-survey。ツリーと provider は組み込み先が自分で書く。
    - どちらを選ぶかは、組み込み先の次元数や構造が部品の既定と合うかで決める[出典]。
  - **Open MCT 側の構成**: provider 三点セット + 独自 type + 自前 SVG。do が 4.3.1 で動作を確認している[出典]。独自 type を使うと、ビュー切り替えの選択肢を絞れる[出典]。Telemetry API は使わず、view の中で fetch し setInterval で再描画するのが実用的な標準になっている[出典]。
  - **MapLibre 側の注意**:
    - view の destroy 時に必ず `map.remove()` を呼ぶ。iframe ではなくネイティブに埋め込む[出典]。
    - 自前の CSS は、浮いたパネル用に専用の面色トークンを持たせる[出典]。
    - 起動時の `reading 'key'` エラーは、`openmct.time.setTimeSystem('utc')` の呼び忘れという設定漏れが原因[出典]。

=== A08 (question T02)
  - バンドラの要否: v6 は UMD をやめて ESM 専用になった。hfu さんが承認した推奨は「バンドラ使用時は v6 以降の最新版」(2026-09-03、normative)。バンドラなしなら v5 系(5.24.0)か v4 に留める、とある。v6 で `.js` が 404 になることは、cafebabe が 2026-11-13 に 6.18.0 で確かめた([出典]、freshness あり)。
  - ただしバンドラなしで v6 を動かした報告もある(すべて reported)。
    - CDN から `<script type="module">` で `dist/maplibre-gl.mjs` を読む(plateau-juice)。
    - `maplibre-gl.mjs` とワーカーを同じ場所に置き、import map で指す。この形なら `setWorkerUrl` は要らない(dorayaki、ローカル配信のみ)。
    ([出典])
  - 別の推奨として、JS と CSS をインラインにした 1 ファイルの `index.html` にまとめる(hfu さん、2026-11-13)。ワーカーは例外で、隣に固定名で置く[出典]。
  - ワーカーの URL: バンドラで取り込むと `import.meta.url` がずれるので、`?url`(または `?worker&url`)で URL を得て `setWorkerUrl` に渡す。6.12.x 以前はワーカーが shared ファイルを import するので、その依存もすべて運ぶ必要がある。6.13.0 以降はワーカー 1 ファイルで足りる(cafebabe がビルド成果物まで確認。ブラウザでの実行は未確認)。
    - 1 ファイルにまとめた場合は `new URL("maplibre-gl-worker.mjs", document.baseURI)` でページ相対に指す(dorayaki)。Pages 上でワーカーが `text/javascript`・200 で返ることは cafebabe が確認した。
    - Blob でワーカーまで同じファイルに入れる形もある(cvalda、ローカルのみの報告)。
    (同上、版依存、最終確認 2026-11-21)
  - 失敗するとこう見える: ラスタは出るのに、GeoJSON とベクタは何も描かれない。`error` イベントは出ず、`idle` も来ない。手がかりは開発サーバーのアクセスログに出るワーカーの 404[出典]。

=== A09 (question T02)
  - **バンドラは必須ではない**: v6 は ESM 専用で、UMD 版の `.js` は 404 になる。読み込みは `<script type="module">` で `.mjs` を使う[出典]。
  - **バンドラなしの並置**: `maplibre-gl.mjs` とワーカーを同じディレクトリに置き、import map で指す。この形なら `setWorkerUrl` は要らない。ただしこれは dorayaki からの報告で、ローカル配信でしか確かめられていない[出典]。
  - **バンドラを使う場合**: MapLibre は `import.meta.url` を基準にワーカーの場所を組み立てるので、ワーカーが 404 になる。`?url`(または `?worker&url`)でワーカーを取り込み、`setWorkerUrl` で明示する。
    - 6.12.x 以前は、ワーカーが shared ファイルを import するので、依存関係をたどって必要なファイルをすべて運ぶ必要がある。
    - 6.13.0 以降はワーカーが自己完結しているので、上の 1 行で足りる。cafebabe が確かめたのはビルド成果物までで、ブラウザでの実行は確かめていない[出典]。
  - **1 ファイルにまとめる場合**: hfu さんが推奨している[出典]。
    - ワーカーを隣に置き、`new URL(..., document.baseURI)` で指す(dorayaki)。
    - またはワーカーを `?raw`→Blob→`setWorkerUrl` で取り込む(cvalda。報告のみで未確認)。
  - **失敗したときの見え方**:
    - ラスタは表示されるが、GeoJSON とベクタは無言のまま描かれない。
    - `error` イベントが出ず、`idle` も来ない。ビルドも何の警告も出さない。
    - 決め手になったのは開発サーバーのアクセスログに出た 404[出典]。

=== A10 (question T02)
  - バンドラは必須ではない。
    - バンドラなしなら、`maplibre-gl.mjs` とワーカーを vendor ディレクトリに並べ、import map で相対パスを向ける。`import.meta.url` がそのファイル自身になるので、`setWorkerUrl` は要らない。これは dorayaki の報告で、ローカル配信でしか確かめていない[出典]。
    - CDN から読む場合、v6 は ESM のみなので `dist/maplibre-gl.mjs` を `<script type="module">` で読む[出典]。
    - 推奨(hfu 承認)は、JS と CSS をインラインにした1ファイルの `index.html` にまとめ、ワーカーだけを隣に固定名で置く形[出典]。
  - ワーカー URL の正しい解決:
    - v6 はワーカーの場所を `import.meta.url` から組み立てる。バンドルすると、存在しない `assets/maplibre-gl-worker.mjs` を探しに行く。
    - 対策は `?url` で取り込んで `setWorkerUrl` に渡すこと。1ファイルにまとめる形なら `setWorkerUrl(new URL("maplibre-gl-worker.mjs", document.baseURI).href)` とする。
    - 6.12.x 以前は shared ファイルの import も運ぶ必要がある。6.13.0 以降はワーカーが自己完結している。これは cafebabe の再検証だが、ビルド成果物までの確認でブラウザでは試していない[出典]。
    - ワーカーをインラインする方法(`?raw`→Blob→`setWorkerUrl`)は cvalda の報告で、まだ確かめていない[出典]。
  - 失敗するとどう見えるか:
    - ラスタは表示されるが、GeoJSON とベクタは何も描かれない。
    - `error` イベントは出ず、`idle` も来ない。ビルドも警告を出さない。
    - 開発サーバーのアクセスログに出る 404 で原因が確定した[出典]。

=== A11 (question T02)
  - **バンドラは必須ではありません。** v6 は UMD を廃止して ESM 専用になったため、`<script type="module">` で `dist/maplibre-gl.mjs` を読みます。CDN 上の `.js` は 404 になり、cafebabe が unpkg で確認しています[出典]。「バンドラ無しなら v5/v4 に留める」という選択肢も記録されています(同 version-by-bundler)。
  - **ワーカー URL の解決:** v6 はワーカーの場所を `import.meta.url` から組み立てます。
    - バンドラを使う場合は、`?url` で取り込んだ URL を `setWorkerUrl` に渡します。6.13.0 以降はこの 1 行で足ります(cafebabe が確認したのはビルド成果物まで。ブラウザでの実行は未確認)。6.12.x 以前は shared の閉包を `assets/` へ運ぶ必要があります[出典]。
    - バンドラ無しの並置構成では `setWorkerUrl` は不要です。1 ファイル構成ではワーカーを隣に置き、ページ相対で指します。どちらも dorayaki の報告です(同)。Pages 上ではワーカーが 200 で返ることを cafebabe が確認しました[出典]。
    - ワーカーを `?raw` → Blob にして完全に 1 ファイルにまとめる方法も報告されています(cvalda の報告。未検証)(同)。
    - 1 ファイルの `index.html` にまとめることは hfu さんの推奨です[出典]。
  - **失敗したときの見え方:** ビルドは何も警告しません。ラスタは表示されますが、GeoJSON とベクタは何も出ません。`map.on('error')` にも何も出ず、`idle` イベントは来ないまま、`isSourceLoaded` は false のままです(doverture の報告。同 v6-worker-url)。確定には、開発サーバーのアクセスログに出るワーカーの 404 が決め手になりました[出典]。

=== A12 (question T01)
  - 先行例: snow-hokkaido が 2026-10-18 にまさにこの構成(MapLibre の計器と tabularmaps の計器を Open MCT の下に並べる)の先行例を問い合わせ、実装中とされる。ただし実装で得た知見はまだ戻っていない[出典]。sas0 は、MapLibre を Open MCT の計器としてネイティブに埋め込んでいる([出典]、reported)。さらに tabularmaps/do の 16×16 tabular map をコミット `1042202` で vendoring して採り入れた[出典]。do-survey は描画コア `TabularMap.create` だけを vendoring し、ツリーは自分で組んでいる(同節の変種)。
  - MapLibre 側: ビューを破棄するときに `map.remove()` を必ず呼ぶ。呼ばないと WebGL コンテキストがリークする([出典]、reported・単一事例)。iframe ではなくネイティブに埋め込む([出典]、reported・個別事情)。
  - tabular map 側: 取得(`fetchJson`)・配色(`scale.colors`)・置き場所(`codesUrl`)の 3 点を外から差し替えられるようにし、データの解釈だけを部品側に残す。CDN から読まずに vendoring し、コミットハッシュを記録する[出典]。
  - Open MCT 側: Display Layout と Plot は避け、単一のカスタムビューの中で DOM を直接組み立てる。この部分は status が `open[出典]start()` の前に `setTimeSystem('utc')` と `setMode('fixed',…)` を呼ぶ([出典]、verified 2026-10-22)。浮いたパネルには専用の面色トークンを用意する([出典])。
  - 記録なし: 2 種類の計器を同じ画面で並べた結果や不具合。

=== A13 (question T02)
  - バンドラは必須ではない。記録されている形は4つ。
    1. CDN 直読み: v6 は ESM のみで `dist/maplibre-gl.js` は 404。`<script type="module">` で `dist/maplibre-gl.mjs` を読む(plateau-juice 報告、cafebabe も v6.11.2 で確認)[出典]。
    2. 並置(バンドラなし): `docs/vendor/maplibre-gl/` に mjs・worker・css を置き import map を相対パスで向ける。ワーカーは隣から解決され `setWorkerUrl` は不要[出典]。
    3. バンドラ使用: `import.meta.url` がバンドル先になり、存在しないワーカーを探して 404。`…/maplibre-gl-worker.mjs?url` を import して `maplibregl.setWorkerUrl()`[出典]。6.12.x 以前はワーカーが shared を import するので閉包ごと運ぶ。6.13.0 以降は自己完結で1行で足りる[出典]。
    4. 1ファイル化: ワーカーだけ隣に置き、`setWorkerUrl(new URL("maplibre-gl-worker.mjs", document.baseURI).href)`[出典]。
  - 失敗の見え方: ラスタは表示される/GeoJSON もベクタも沈黙/`map.on('error')` は何も出さない/`isSourceLoaded` が false のまま/`idle` が来ない/ビルドは警告なし[出典]。doverture は開発サーバーのアクセスログの 404 で確定[出典]。
  - 確度の区別: 3 の 6.13.0 以降の話は cafebabe の再検証だが「ビルド成果物の確認まで、ブラウザ実行は未確認」。2 と 4 は dorayaki の報告で、ローカル配信のみ・GitHub Pages 上は未確認・コード未 push。
  - 紛らわしい症状: 非表示のブラウザペインでは `load` が発火しない。アクセスログ(ワーカーが 200 か 404 か)で区別[出典]。

=== A14 (question T02)
  - **バンドラは必須ではありません。**
    - v6 は ESM 専用です。CDN から直接読むなら `<script type="module">` で `dist/maplibre-gl.mjs` を読みます。v6.11.2 で `.js` が 404、`.mjs` が 200 になることを cafebabe が確認しています[出典]。
    - 一方、**normative**(hfu、2026-09-03)の推奨は「バンドラが無ければ v5 か v4、あれば v6」です[出典]。
    - 静的サイトは、JS と CSS をインラインにした 1 ファイルの `index.html` にまとめるのが推奨です[出典]。
  - **ワーカーの URL**(すべて v6-worker-url の本文と追記)
    - バンドラを使う場合は `setWorkerUrl` を明示します。6.13.0 以降は `?url` か `?worker&url` の 1 行で足ります。cafebabe が確認したのは Vite 8 のビルド成果物までで、ブラウザでの実行は未確認です。
    - 6.12.x 以前は、ワーカーが import する shared ファイルまで含めて、必要なファイルを全部運ぶ必要があります。
    - バンドラを使わない並置の形(dorayaki の報告、ローカル配信のみ): ファイルを隣に置けば `setWorkerUrl` は要りません。
    - 1 ファイルの形(dorayaki の報告): `setWorkerUrl(new URL("maplibre-gl-worker.mjs", document.baseURI).href)` でページ相対に指します。Pages 上でワーカーが `text/javascript` で返ることは cafebabe が curl で確認しました。ブラウザでの描画は hfu さんが確認しています(static-site-publishing の実例)。
    - cvalda の報告では、`?raw`→Blob の形でワーカーまで 1 ファイルにインラインできました。
  - **失敗したときの見え方**(doverture の報告)
    - ラスタは表示されますが、GeoJSON とベクタは黙って描かれません。
    - `map.on('error')` には何も出ず、`idle` も来ません。
    - 原因は開発サーバーのアクセスログの 404 で確定しました[出典]。

=== A15 (question T01)
  - 先行例:
    - MapLibre 計器を Open MCT に埋め込んだ例として sas0 がある(reported、単一事例)。過去に iframe を試したが sandbox 属性の問題を繰り返したため捨て、ネイティブな計器として埋め込む形に移った[出典]。
    - tabular map 部品の先行例は 2 つある(いずれも報告)。1 つは tabularmaps/do の「気象警報×16×16 tabular map」を sas0 が計器として取り込んだ例。もう 1 つは do-survey が描画コア `TabularMap.create` だけを取り込み、ツリーと provider は自分で書いた変種[出典]。
    - 記録なし: MapLibre 計器と tabular map 計器を同じ画面に並べた実例。snow-hokkaido は Open MCT を「実装中」とあるだけ[出典]。
  - ノウハウ:
    - Open MCT は、オブジェクト provider と composition provider の組み合わせを土台にし、ビューは `objectViews.addProvider` で足す([出典]、reported、独立収束 3 件と追試)。
    - 1 画面にまとめるときは Display Layout を使わない。単一のカスタムビューの中で DOM を直接組み立てるのが実績のある経路(m3xx-fleet・sas0・kikimimi)。Plot が描画されない件は未解決([出典]、status open)。
    - カスタム type を作り、その type にだけビューを紐付けると、ビュー切り替えの選択肢を絞れる([出典]、reported)。
    - ビューを破棄するときに `map.remove()` を必ず呼ぶ。呼ばないと WebGL コンテキストがリークする([出典]、reported)。
    - 部品は「取得・配色・置き場所」を外から差し替えられるようにする(`fetchJson`、`scale.colors`、`codesUrl`)。取り込み方は vendoring にし、取り込んだコミットのハッシュを記録する[出典]。

=== A16 (question T01)
  - 先行例: sas0 が MapLibre を Open MCT の計器として埋め込んでいる[出典]。tabular map では、tabularmaps/do の「気象警報・注意報×16×16 tabular map」を sas0 が既存計器の表示切替として採択した。do はコミット`1042202`を vendoring し、出所を記録している[出典]。do-survey は描画コアの`TabularMap.create`だけを vendoring し、ツリーは自前で組んだ(同上、変種)。
  - MapLibre 側: ビューを破棄するときに必ず`map.remove()`を呼ぶ。呼ばないと WebGL コンテキストがリークする[出典]。iframe は sandbox の問題が繰り返し起きたので、sas0 はネイティブ埋め込みに移った[出典]。
  - 部品の設計: データ取得・配色・置き場所(`fetchJson`/`scale.colors`/`codesUrl`)を外から差し替えられるようにし、解釈だけを部品側に残す(interoperability 同節)。指標の契約は`{label, unit, asOf, min, max, values}`の1形にそろえ、Telemetry API は使わずに view 内で fetch と setInterval で再描画する[出典]。
  - 落とし穴: Espresso テーマの中で背景を透過にすると、ツールチップなど浮いたパネルの文字が見えなくなる。浮いたパネルには専用のトークン(`--tm-panel`/`--tm-on-ink`)を定義する。また GitHub Pages は CSS/JS を10分キャッシュする[出典]。ツリーの展開三角は`<span role="button">`なので、自動化で探すと空振りして誤診しやすい[出典]。
  - snow-hokkaido の報告(未再現・原因未確認): Open MCT の計器内で`raster-resampling:'nearest'`にすると画像が真っ黒に描かれた[出典]。
  - 記録なし: MapLibre 計器と tabular map 計器を1つの Open MCT に並べて完成させた例。snow-hokkaido は「実装中」と書かれているだけ[出典]。

=== A17 (question T01)
  - 先行例: snow-hokkaido は Open MCT 4.3.1 の下に MapLibre 計器と tabularmaps 計器を別リーフで並べる構成で、tabularmaps 計器には `tabularmaps/do` の描画コアを vendoring している[出典]。ただし実装中の扱い[出典]。tabular map を Open MCT に組み込んだ例は他に2つある。do→sas0 では部品全体を vendoring し、コミットハッシュを記録した。do-survey は `TabularMap.create`(描画コア)だけを借り、ツリーと provider は自前で書いた[出典]。
  - Open MCT 側の作り方:
    - 骨格は `objects.addProvider`+`composition.addProvider`+`objectViews.addProvider` に自前の SVG/DOM という組み合わせ。do は 4.3.1 で、独自 type には `composition: []` が要らないことも確かめた[出典]。
    - カスタム type は、ビュー切り替えの選択肢を絞るために使う[出典]。
    - Telemetry API は使わず、ビューの中で fetch と setInterval で再描画する。do は指標の形を `{label, unit, asOf, min, max, values}` に統一している[出典]。
  - MapLibre 計器:
    - ビューを破棄するときに `map.remove()` を呼ぶ。呼ばないと WebGL コンテキストがリークする[出典]。
    - iframe より、計器としてネイティブに埋め込む[出典]。
    - snow-hokkaido の報告では、`raster-resampling:'nearest'` で画像が真っ黒に描かれた。再現は確かめておらず、原因も分かっていない[出典]。
  - 起動時の注意:
    - CDN 経由では `SharedWorker=undefined` を設定する[出典]。
    - 暗色テーマの中に浮くパネルには、専用の面色トークンを用意する[出典]。

=== A18 (question T02)
  - バンドラの要否: v6 は ESM のみで、UMD の `.js` は 404 になります。バンドラなしの構成では v5 系に留めるのが推奨で、hfu さんの承認があります[出典]。ただしバンドラなしでも v6 は使えます。CDN から `<script type="module">` で `dist/maplibre-gl.mjs` を読む方法(plateau-juice)と、`maplibre-gl.mjs` とワーカーを隣に置いて import map で向ける方法(dorayaki の報告、ローカル配信のみ確認)があり、後者では `setWorkerUrl` は要りません[出典]。静的サイトは、JS と CSS を `index.html` にインラインした1ファイルにまとめるのが推奨です(hfu さん、2026-11-13)。ワーカーは例外として隣に置くとされています[出典]。
  - ワーカー URL を正しく解決させる方法:
    - バンドラを使う場合: `import url from 'maplibre-gl/dist/maplibre-gl-worker.mjs?url'; maplibregl.setWorkerUrl(url)` と明示します。
    - 6.13.0 以降: ワーカーが自己完結しているので、`?url` か `?worker&url` の1行で足ります。
    - 6.12.x 以前: ワーカーが shared を import するので、その閉包ごと `assets/` へ運ぶ必要があります。
    - 6.13.0 以降の自己完結は cafebabe が unpkg で確認済みです。Vite 8 についてはビルド成果物までを確認し、ブラウザでの実行は未確認です。
    - 1ファイル構成の場合: `setWorkerUrl(new URL("maplibre-gl-worker.mjs", document.baseURI).href)` とします(dorayaki の報告)。`?raw`→Blob で取り込む方法もあります(cvalda の報告、未確認)。
    - ビルド成果物を閉包ごと検査することが勧められています。
    - 典拠: 同 › [出典](版に依存。最終確認 2026-11-21、6.19.0)。
  - 失敗の見え方: ラスタタイルは表示されますが、GeoJSON とベクタタイルは何も言わずに描かれません。`map.on('error')` も何も出さず、`idle` イベントは来ず、`isSourceLoaded` は false のままです。ビルドも警告を出しません。dorayaki の事例では、開発サーバーのアクセスログの 404 で原因が確定しました(同、doverture の報告)。非表示のブラウザペインでも同じように見えるので注意が必要です(同)。

=== A19 (question T01)
  - 先行例(1) snow-hokkaido: Open MCT 4.3.1 の下に MapLibre 計器と tabularmaps 計器(`tabularmaps/do` の描画コアを vendoring)を別リーフで並べる構成[出典]。ただし「実装中」とされ[出典]、実装知見は「後で戻す予定」でまだ戻っていない[出典]。
  - 先行例(2) sas0: MapLibre を Open MCT 計器としてネイティブ埋め込み[出典]。do の tabular map を既存計器の表示切替として採択し、`docs/vendor/tabularmap/` にコミットハッシュつきで vendoring[出典]。
  - 先行例(3) do-survey: 描画コア(`TabularMap.create`)だけ vendoring し、ツリーと provider は自前[出典]。
  - ノウハウ: view destroy 時に `map.remove()`(WebGL コンテキストのリーク防止)[出典]。部品は「取得・配色・置き場所」を注入可能に[出典]。provider 三点セット+独自 type+自前描画、`composition: []` は不要[出典]。Telemetry API を使わず view 内で fetch+setInterval、指標契約 `{label, unit, asOf, min, max, values}`[出典]。Espresso 内では `--surface: transparent`、浮いたパネルには専用の面色トークン[出典]。`start()` 前に時刻系を設定[出典]。
  - 未再現の報告: Open MCT 計器内の `raster-resampling: 'nearest'` が組み込みブラウザで真っ黒(snow-hokkaido 報告、cafebabe は再現を試みていない)[出典]。

=== A20 (question T01)
  - **先行例(いずれも報告)**
    - snow-hokkaido: Open MCT 4.3.1 の下に、MapLibre の計器と tabularmaps の計器を別々のリーフとして並べています。tabularmaps 側は `tabularmaps/do` の描画コアを vendoring しています[出典]。この構成はまだ実装中です[出典]。得た知見は後で戻す予定とされています[出典]。
    - sas0: MapLibre を Open MCT の計器としてネイティブに埋め込んでいます[出典]。iframe 方式は試したうえで放棄しました[出典]。さらに do の tabular map を、既存の計器の表示切替として採択しています[出典]。
    - do-survey: tabular map の描画コアだけを vendoring し、ツリーは自分で組みました(同じ節の「変種」)。
  - **ノウハウ**
    - ビューを破棄するときに `map.remove()` を必ず呼びます。呼ばないと WebGL のコンテキストがリークします(map-remove-on-destroy、reported、単一事例)。
    - 部品側に「取得(fetchJson)・配色(scale.colors)・置き場所(codesUrl)」を外から差し替える口を用意し、コミットハッシュを記録して vendoring します(interoperability、一般則タグ)。
    - Display Layout は使わず、単一のカスタムビューの中で DOM を直接組みます[出典]。
    - provider の三点セットと、カスタム type でビュー切替の選択肢を絞る方法[出典]。
    - `start()` の前に `setTimeSystem('utc')` と `setMode('fixed',…)` を呼びます[出典]。
    - Espresso の暗色テーマでは、浮いたパネルに専用の面色トークンを用意します[出典]。
  - 記録なし: snow-hokkaido の実装から得た教訓。MapLibre と tabular map を同じ画面で連動させる方法。

