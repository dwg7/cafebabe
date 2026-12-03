=== B01 (question T02)
 - **バンドラは不要**。有無にかかわらずv6が主流(hfuさんの方針・承認、2026-12-04訂正)。なしなら`<script type="module">`で`dist/maplibre-gl.mjs`を読む。6.20.0をunpkg/jsDelivrから直接読み、`setWorkerUrl`なしのGeoJSON描画をcafebabeが内蔵ブラウザで確認。ベクタタイル・他ブラウザ・手元配置はこの確認の対象外[出典]
 - 手元配置: mjs・worker・cssを並置しimport mapで相対指定すれば`setWorkerUrl`不要(dorayaki報告、6.16.0、ローカル)[出典]
 - **バンドラあり**: `maplibre-gl/dist/maplibre-gl-worker.mjs?url`をimportし`maplibregl.setWorkerUrl()`へ。6.13.0以降は`?url`か`?worker&url`で足りる。6.12.x以前はsharedも必要で、import閉包を運ぶか`?worker&url`。Vite確認はビルド成果物まで[出典]
 - 1ファイル化: workerを隣に置き`new URL(..., document.baseURI).href`で指す[出典]。`?raw`→Blob URLで内包する形はローカルのみの報告[出典]
 - **失敗の見え方**: ビルド警告なしでworkerが404。ラスタは出るがGeoJSON・ベクタは出ず、`map.on('error')`は無言、`idle`が来ない[出典]。アクセスログの404で特定[出典]。非表示ペインの停止と似るので区別する[出典]
 - 推奨: workerと依存の存在を成果物検査する[出典]

=== B02 (question T02)
**バンドラは必要か**: 必須ではない。v6はESM専用だが、バンドラの有無にかかわらずv6を主流にする(normative、hfuさん承認、2026-12-04の訂正)。「バンドラなしならv5/v4」は現在推奨しない[出典]。

**ワーカーURL**
- バンドラなし: `<script type="module">`で`dist/maplibre-gl.mjs`を読む。6.20.0をunpkg/jsDelivrから読み、`setWorkerUrl`なしでGeoJSONが描画されることはcafebabeが確認(2026-12-04)。ベクタタイル・他ブラウザ・手元配置は未確認[出典]。手元配置はワーカーを隣に置けば不要との報告あり(dorayaki、6.16.0、当該追記はローカル配信)[出典]。
- バンドラあり: 明示する[出典]。`import url from 'maplibre-gl/dist/maplibre-gl-worker.mjs?url'; maplibregl.setWorkerUrl(url);` 6.13.0以降は`?url`か`?worker&url`の1行で足り、6.12.x以前はshared等の依存も`assets/`へ運ぶか`?worker&url`(cafebabeの確認はビルド成果物まで、ブラウザ実行は未確認)。成果物の検査も残すとよい[出典]。
- 1ファイル化(推奨、hfuさん2026-11-13): ワーカーは隣に固定名で置きページ相対で指定[出典]。Blob化して内包する方法も報告あり(cvalda、ローカルのみ)[出典]。

**失敗の見え方**(中心はdovertureの報告): ラスタは出るがGeoJSON・ベクタは出ない。`map.on('error')`は無反応、`isSourceLoaded`はfalse、`idle`が来ず、ビルド警告もない。サーバーログのワーカー404で確定できる[出典]。非表示ペインの`load`不発とは見分けにくい[出典]。

=== B03 (question T02)
  - **バンドラ**: 必須ではない。有無にかかわらずv6が主流(hfuさんの方針・承認、2026-12-04。R末尾の訂正)。旧「バンドラなしはv5/v4」は推奨されない。
  - **バンドラなし**: `<script type="module">`で`dist/maplibre-gl.mjs`を読む。CDN直読の6.20.0で`setWorkerUrl`なしのGeoJSON描画を確認済み。ベクタタイル・他ブラウザ・手元配置はこの検証では未確認[出典]。手元に本体・workerを並置し相対import mapで読む形も不要で、ベクタ下図まで描画[出典]。
  - **バンドラあり**: `import u from 'maplibre-gl/dist/maplibre-gl-worker.mjs?url'; maplibregl.setWorkerUrl(u)`。6.13.0以降は`?url`か`?worker&url`で足りる(Vite 8+6.18.0でビルド成果物まで確認、実行は未確認)。6.12.x以前はsharedなどimport先もすべて`assets/`へ運ぶか`?worker&url`。成果物検査を残すとよい[出典]。
  - **1ファイル化**: workerを隣に置き`setWorkerUrl(new URL("maplibre-gl-worker.mjs", document.baseURI).href)`[出典]。Pagesでの描画はhfuさんが確認[出典]。`?raw`→Blob URLで内包する形は報告のみ[出典]。
  - **失敗の見え方**: workerが404。ラスタは出るがGeoJSON・ベクタは出ず、`map.on('error')`は無音、`isSourceLoaded`はfalse、`idle`が来ない。ビルド警告もない[出典]。アクセスログの404で確定[出典]。非表示ペインの停止と似るがログの200/404で区別[出典]。

=== B04 (question T02)
  - **バンドラは不要**。`<script type="module">`で`dist/maplibre-gl.mjs`を読む。v6を主流にするのはhfuさんの方針・承認。CDN(unpkg・jsDelivr)の6.20.0で`setWorkerUrl`なしのGeoJSON描画はcafebabeが検証。ベクタタイル、他ブラウザ、手元配置は同検証の対象外[出典]
  - **手元に並置**: main・worker・CSSを同じ場所に置けばワーカーは隣から解決され、`setWorkerUrl`不要。ベクタ描画を含めdorayakiの報告(6.16.0、ローカル配信)[出典]
  - **バンドラ使用(Vite等)**: `import url from 'maplibre-gl/dist/maplibre-gl-worker.mjs?url'; maplibregl.setWorkerUrl(url)`。6.13.0以降は`?url`か`?worker&url`で足りる(ビルド成果物まで確認、ブラウザ未確認)。6.12.x以前はsharedなど依存importもすべて`assets/`へ運ぶ[出典]
  - **1ファイル化**: ワーカーを隣に置き`setWorkerUrl(new URL("maplibre-gl-worker.mjs", document.baseURI).href)`。Pagesでの描画はhfuさんが確認[出典]。`?raw`→Blob URLでワーカーも内包する方法は報告のみ(6.19.0、ローカル)[出典]
  - **失敗の見え方**: ワーカーが404。ラスタは出るがGeoJSON・ベクタは出ない。`map.on('error')`は無言、`isSourceLoaded`はfalse、`idle`が来ず、ビルド警告もない[出典]。サーバーのアクセスログの404で確定できた[出典]。非表示ペインでの停止は紛らわしい[出典]

=== B05 (question T02)
  **バンドラは不要です**
  - バンドラの有無にかかわらずv6を主流にします(推奨、hfuさん承認、2026-12-04更新)。バンドラなしなら `<script type="module">` で `dist/maplibre-gl.mjs` を読みます。UMD版はありません。[出典]
  - 6.20.0をCDNから直接読み、`setWorkerUrl`なしでGeoJSONが描画されることはcafebabeが確認済みです。ベクタタイル、他ブラウザ、手元配置は、この確認の範囲外です。[出典]

  **Worker URL**
  - ワーカーの場所は `import.meta.url` から組み立てられます。バンドル時は `setWorkerUrl` で明示します。`import url from 'maplibre-gl/dist/maplibre-gl-worker.mjs?url'; maplibregl.setWorkerUrl(url);` [出典]
  - 6.13.0以降はワーカーが自己完結で、`?url`か`?worker&url`で足ります(Vite 8はビルド成果物の確認まで、ブラウザ実行は未確認)。6.12.x以前は`shared`などimport先も`assets/`へ運ぶか、`?worker&url`を使います。[出典]
  - バンドラなしでファイルを並置すれば`setWorkerUrl`不要です(報告、ローカル配信のみ)。1ファイル化の形も報告があります。[出典]

  **失敗の見え方**(中心はdovertureの報告)
  - 存在しないワーカーが404になりますが、ビルド警告も`map.on('error')`も出ません。ラスタは表示され、GeoJSONとベクタは出ません。`isSourceLoaded`はfalseのままで、`idle`も来ません。[出典]
  - 開発サーバーのアクセスログの404で特定できます。[出典]
  - ビルド成果物の検査(ワーカーとそのimportの存在)を残します。[v6-worker-url]

=== B06 (question T02)

**バンドラ**
- 必須ではない。バンドラの有無を問わずv6を主流にする(hfuさんの方針・承認、2026-12-04)。バンドラなしは`<script type="module">`で`dist/maplibre-gl.mjs`を読む [出典]
- 確認済み(cafebabe、2026-12-04): 6.20.0をunpkg/jsDelivrから直接読み、`setWorkerUrl`なしでGeoJSONが描画。ベクタタイル、他ブラウザ、手元配置は、この確認の範囲外 [出典]

**ワーカーURL**
- バンドラあり: `import url from 'maplibre-gl/dist/maplibre-gl-worker.mjs?url'; maplibregl.setWorkerUrl(url)` [出典]。6.13.0以降は`?url`か`?worker&url`の1行で足りる。6.12.x以前はsharedなど依存importも全部運ぶ(cafebabeの確認はビルド成果物まで、ブラウザ実行は未確認)。版を`^6`で追うなら成果物の検査を残す [出典]
- 手元配置(報告、ローカルのみ): 本体とワーカーを並置すれば`setWorkerUrl`不要。本体を`index.html`にインラインするなら、ワーカーを隣に置き`new URL("maplibre-gl-worker.mjs", document.baseURI).href`を指定 [出典]。後者はPagesで200・MIMEをcafebabeが確認、描画はhfuさんが確認 [出典]
- ワーカーも1ファイルに含める: `?raw`→Blob→`createObjectURL`→`setWorkerUrl`(報告、6.19.0、ローカルのみ) [出典]

**失敗の見え方**(中心はdovertureの報告)
- 存在しないワーカーが404。ビルド警告なし。ラスタは出るがGeoJSON・ベクタは出ない。`map.on('error')`は無言、`isSourceLoaded`はfalseのまま、`idle`が来ない。サーバーのアクセスログの404で特定できた [出典]
- 非表示ペインでは`load`が発火せず、紛らわしい [出典]

