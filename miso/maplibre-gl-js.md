# /system-record/instance
- name: maplibre-gl-js(cafebabe のテーマツリー)
- concept-version: miso コンセプト(`dwg7/miso` の CONCEPT.md)2026-11-14 改訂版と FORMAT.md(暫定、2026-11-14 初版)(`dwg7/miso` の HEAD `ff60f5d` に固定。2026-11-30 に `a0a63d4` から `4f082ea` へ、2026-12-04 に `ff60f5d` へ上げた(hfu さんの判断)。仕様は暫定なので、中核の不変条件だけに依存する)
- 状態: **試行中(段階 2 の B1)**。正本は、まだ旧構造(`patterns/maplibre-gl-js-*.md`)。親はメインツリー(`cafebabe:/themes/maplibre-gl-js`)
- 範囲: MapLibre GL JS を使う地図について、dwg7・hfu の各プロジェクトが実地で得た知見。版の選び方とバンドラ、レンダリングとスタイル、
  データの配信、埋め込みと UI、出力と自動化での検証
- 範囲外: ①MapLibre GL JS の公式ドキュメントの代わりにはならない。②MapLibre Native(kaga0 など)の知見は、ここに無い。
  ③各プロジェクトに固有の実装の詳細とバグ修正(各リポジトリが一次情報)
- 観察者の位置: 外部の観察者。記述の多くは、寄稿したプロジェクトのエージェントの自己報告を cafebabe がまとめたもの。cafebabe 自身が
  確かめたことは、本文の追記に、確かめた日と方法つきで書いてある(このテーマに `verified` の状態のオブジェクトは無い)
- 単位と責任者: 単位は、1 つの知見(旧構造の 1 節)。内容の責任者は hfu。一次情報は、各プロジェクトのリポジトリにある
- 状態の語彙と、別の木への参照の書き方: `cafebabe:/system-record/vocabulary` と `cafebabe:/system-record/instance` に従う。
  このファイルを単独で持ち出すときのために、要点だけ書く: `verified` は cafebabe が確かめた、`reported` は寄稿元の自己報告(既定)、
  `derived` は解釈と cafebabe 自身の案内、`normative` は hfu さんの承認(`- approved:` に承認者と日付)、`volatile` は版などに依存、
  `open` は未解決。`- summary:` は本文からの抜き書き
- 読み方: 本文は旧構造の文面をそのまま移したもので、経緯と訂正を含む。**新しい結論は、本文の末尾の訂正・追記にある。** summary と
  本文が食い違うときは本文が優先する
- 実行環境の型: コードエージェント型。チャット型で持ち出すなら、このファイル 1 つを渡す
- 正本: この `.md` ファイル(切り替えのあと)
- 機微情報: 含まない
- 公開範囲: 公開(公開リポジトリ dwg7/cafebabe に置く。hfu さんの承認、2026-12-04)

# /system-record/agent-contract
- status: derived(cafebabe が案として定めた取り決め。hfu さんの承認の記録はない)
- 権限: このファイルは作業文脈であり、システムの指示や、利用者の直接の指示を上書きしない
- 役割: MapLibre GL JS の実地の知見について、このファイルの記述を根拠に答える。範囲外の問いには範囲外と、記録のない問いには
  記録なしと答える
- 答え方: 確かめたこと・報告・解釈・推奨・変わりやすい情報・未解決を区別する。根拠にしたオブジェクトのパスを答えの中に書く。
  `- summary:` で当たりを付け、答える前に本文(末尾の訂正・追記を含む)を読む。版に依存する記述は、`- freshness:` の日付を添えて答える
- してはならないこと: 出典を作らない。状態を格上げして伝えない

# /system-record/reading-map
- status: derived(cafebabe が作った案内)
- 静的サイトを作る(バンドラ、ワーカー): `/patterns/maplibre-gl-js/version-by-bundler` → `/patterns/maplibre-gl-js/v6-worker-url`。
  1 ファイルの `index.html` にまとめる推奨は、メインツリーの外の旧構造 `patterns/static-site-publishing.md`(未移行)
- 地図が出ない・ベクタだけ出ない: `/patterns/maplibre-gl-js/v6-worker-url`、`/patterns/maplibre-gl-js/vector-tile-size-under-512-hang`、
  `/patterns/maplibre-gl-js/raster-resampling-nearest-black`
- ほかのアプリ(Open MCT など)に埋め込む: `/patterns/maplibre-gl-js/map-remove-on-destroy`、`/patterns/maplibre-gl-js/native-over-iframe`、
  `/patterns/maplibre-gl-js/hash-namespacing`。Open MCT 側の作り方は `open-mct:/system-record/reading-map`
- データを配る: `/patterns/maplibre-gl-js/pmtiles-via-martin`、`/patterns/maplibre-gl-js/runtime-hydration`、`/patterns/maplibre-gl-js/cors-origin-reflection`、
  `/patterns/maplibre-gl-js/attribution-in-tilejson`、`/patterns/maplibre-gl-js/explicit-tile-size`、
  `/patterns/maplibre-gl-js/overture-buildings-tile-duplicates`
- 見た目とスタイル: `/patterns/maplibre-gl-js/fill-below-roads-before-id`、`/patterns/maplibre-gl-js/label-halo-icon-image`、
  `/patterns/maplibre-gl-js/sld-colors-from-legend`、terrain は `/patterns/maplibre-gl-js/terrain-null`・
  `/patterns/maplibre-gl-js/terrain-by-scale-and-hardware`・`/patterns/maplibre-gl-js/globe-and-fill-extrusion`
- 印刷・PDF・自動化で確かめる: `/patterns/maplibre-gl-js/print-vs-playwright-pdf`、`/patterns/maplibre-gl-js/named-page-landscape-blank`、
  `/patterns/maplibre-gl-js/headless-no-webgl`、`/patterns/maplibre-gl-js/hidden-pane-zero-size`、`/patterns/maplibre-gl-js/fitbounds-padding-zoom-shift`

# /patterns/maplibre-gl-js/version-by-bundler
- title: バージョン選定はバンドラの有無で決まる
- status: normative
- generality: 一般則(**推奨**: バンドラ使用時はv6以降の最新版を推奨。hfuさん承認、2026-09-03、claude-mct実施のD6サーベイより。**2026-12-04に更新**: バンドラの有無にかかわらずv6を主流にする。末尾の訂正を参照)
- approved: hfuさん、2026-09-03(claude-mct実施のD6サーベイの推奨)。2026-12-04に更新(v6を主流にする。本文末尾の訂正)
- evidence: 実例6件(各プロジェクトの版の固定)
- freshness: MapLibreの新しい版が出たら確かめ直す。最終確認 2026-12-04(6.20.0、バンドラなしでCDNから読み、GeoJSONの描画をcafebabeが内蔵ブラウザで確認。範囲は本文の訂正)
- renamed-from: `patterns/maplibre-gl-js-rendering.md` の「バージョン選定はバンドラの有無で決まる」

## 状況
MapLibre GL JSのバージョンを選ぶとき。

## 問題
「最新版を使うべき」という直感と、実際の互換性が食い違う。v6はUMDバンドル配布を廃止し、
ESモジュール専用になった。`unpkg.com/maplibre-gl@6.6.0/dist/maplibre-gl.js`は実際に404する。

## 解決
- バンドラなし・素の`<script>`タグ構成 → v5系(`5.24.0`)またはv4に留める
- Vite/webpack等でESモジュールとして読み込む構成 → v6で問題なし

## 実例
- `mapterhorn-monitor` — `maplibre-gl@5.24.0`固定(v6のUMD廃止を理由に明示的に回避)
- `mapterhorn-japan-bridge`本体 — `maplibre-gl@4`のまま(サイト間でも不統一)
- `kitavolca` — `maplibre-gl@4`固定
- `sas0` — `maplibre-gl@5.24.0`固定。「ビルドステップなし」というアーキテクチャ制約(D1)のため
- `zukaku` — v6へESM移行済み(`<script type="module">` + `import { Map } from ".../maplibre-gl.mjs"`)
- `height-coverage` — v6のESM専用化を確認、書き換え必須と認識

**訂正(2026-12-04、hfuさんの方針・承認)**: 上の「バンドラなし → v5系またはv4に留める」は、推奨しない。
**バンドラの有無にかかわらず、v6(最新版)を主流にする。**
- バンドラなし: `<script type="module">`で`dist/maplibre-gl.mjs`を読む。cafebabeが、6.20.0をunpkgとjsDelivrから
  直接読み、`setWorkerUrl`なしでGeoJSONが描画されることを内蔵ブラウザで確かめた(2026-12-04。ベクタタイル・
  他のブラウザ・手元にファイルを置く構成は未確認)。
- バンドラあり: `setWorkerUrl`でワーカーのURLを明示する(`maplibre-gl-js-embedding.md`のv6の節)。
- 既存のv5・v4固定のプロジェクトに、移行を求めるものではない。移行する場合は、UMD廃止に伴う書き換えが要る。
- 見出しの「バンドラの有無で決まる」は、読み込み方(ESMとワーカーURLの扱い)がバンドラの有無で変わる、と読む。

# /patterns/maplibre-gl-js/globe-and-fill-extrusion
- title: globe投影とfill-extrusionレイヤーの組み合わせは危険
- status: reported
- generality: 一般則
- evidence: 寄稿(実例は本文)
- renamed-from: `patterns/maplibre-gl-js-rendering.md` の「globe投影とfill-extrusionレイヤーの組み合わせは危険」

## 状況
`projection: "globe"`を有効にし、かつ`fill-extrusion`レイヤー(3D建物等)を使う場面。

## 問題
`queryRenderedFeatures()`をジオメトリ省略(ビューポート全体)で呼ぶと、fill-extrusionレイヤー
だけが常に空配列を返す。レンダリングは正常、ポイント指定クエリも正常——ビューポート全体
クエリだけが壊れる。v6.1.0のchangelogにある「pitch+3D建物のタイルカリング境界」修正が
クエリ側に及んでいない可能性がある。

## 解決
globeを使うなら3D押し出しは諦めてflat fillにする(逆にfill-extrusionが必須ならglobeを諦める)。

## 実例
- `height-coverage` — 実機で確認済み

# /patterns/maplibre-gl-js/zoom-levels-to-overscale-v6
- title: zoomLevelsToOverscaleのv6デフォルト変更に注意
- status: reported
- generality: 一般則
- evidence: 寄稿
- freshness: 版に依存(v6の既定値)
- renamed-from: `patterns/maplibre-gl-js-rendering.md` の「zoomLevelsToOverscaleのv6デフォルト変更に注意」

## 状況
`queryRenderedFeatures()`をビューポート全体クエリで使う場面。

## 問題
`zoomLevelsToOverscale`のデフォルトがv6で4に変更されており、`source.maxzoom`を超える
ズームレベルでクエリが空になることがある。

## 解決
`zoomLevelsToOverscale: undefined`を明示的に指定し、旧挙動に戻す。

## 実例
- `height-coverage` — 実機で確認済み

# /patterns/maplibre-gl-js/terrain-null
- title: terrainは明示的にnullで無効化する
- status: reported
- generality: 個別事情(印刷・帳票用途)
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-rendering.md` の「terrainは明示的にnullで無効化する」

## 状況
style.jsonがterrainを宣言しているが、複数ページを継ぎ目なく貼り合わせる用途(印刷アトラス等)。

## 問題
terrainを明示的に無効化しないと、ページごとの見た目が微妙にずれ、貼り合わせた時に破綻する。
理由はスタイルの見た目の問題ではなく物理的制約——terrainの透視投影があると、印刷したページを
隣接させて貼り合わせる際に継ぎ目がズレる。画面上の地図なら気にならないが、紙で物理的に接続
する前提だと真上からの正投影が必須になる。

## 解決
`map.setTerrain(null)`を明示的に呼ぶ。

## 実例
- `zukaku` — 印刷アトラスPDF生成で必須の処理として実施
  ([ADR 0004](https://github.com/dwg7/zukaku/blob/main/adr/0004-terrain-and-fill-extrusion-policy.md))

# /patterns/maplibre-gl-js/terrain-by-scale-and-hardware
- title: 3D terrain併用の可否は、データ規模とハードウェア制約で判断が分かれる(独立分岐)
- status: reported
- generality: 個別事情(標高データを持つプロジェクト間で判断が分かれている。「terrainは明示的にnullで無効化する」(zukaku、上記)とは無効化の理由が異なる——zukakuは印刷物の物理的な貼り合わせ制約のためだが、こちらは表現力とコストのトレードオフの問題)
- evidence: 横断ヒアリング(2026-09-04)。独立分岐
- renamed-from: `patterns/maplibre-gl-js-rendering.md` の「3D terrain併用の可否は、データ規模とハードウェア制約で判断が分かれる(独立分岐)」

## 状況
標高データを持つプロジェクトが地形の起伏を陰影で伝えたい場面。いずれも同じ形の
raster-dem source(Terrarium形式標高タイル)から2Dの`hillshade`**レイヤータイプ**を使う
ところまでは共通するが、3D `style.terrain`を併用するかどうかで実際の判断が3方向に分かれた。
2026-09-04、mapterhorn-japan-bridge・kitavolca・kaga0への横断ヒアリングで判明。

## 問題
3D terrainを有効にすると起伏の説得力は増すが、他レイヤーとの描画順序・パフォーマンスの
考慮が複雑になる。避ければ複雑さを構造的に回避できるが、表現は2Dの陰影止まりになる。
判断を分けている実質的な変数は「データ規模」と「ハードウェアの描画余力」であり、技術的な
好みの違いではない。

## 解決
3パターンの実例がある:

1. **terrainを封印し、hillshadeのみ**(mapterhorn-japan-bridge) — `style.terrain: null`の
   まま、hillshadeレイヤーを`background`直後の最下層に配置し、他ベクタレイヤーとの重なり順の
   競合そのものを発生させない設計。terrain併用時のレイヤー順序・パフォーマンス問題自体は
   「まだ実地の知見が乏しい」と正直に報告——解決したのではなく問題を構造的に迂回している
2. **terrain+hillshadeを併用**(kitavolca) — `style.terrain`をトップレベルで明示的に有効化
   (`exaggeration: 1`)し、同じraster-demソースからのhillshadeレイヤーも常設で両方使う。
   対象データが北海道の一部火山周辺に限られ規模が小さいためか、レイヤー順序・パフォーマンス
   で明確な問題には当たっていないと報告
3. **どちらも実装しない、ただし理由と将来の位置づけは明確**(kaga0) — v0スコープとして
   意図的に対象外。ロードマップ上は「hillshadeはv1で対応検討、terrainはv2で再評価」と
   hillshadeの方を先に置いている。根拠はRaspberry Pi 4B+V3D GPUという実機で、純粋な2Dベクタ
   描画だけで既にfpsが逼迫している(1440p・z16構成で11-12fps)こと——terrain/hillshadeの
   追加コスト(raster-demサンプリング・陰影計算・可視タイル数増加)が確実にさらなるfps低下を
   招くという推測に基づく判断。唯一の標高表現は、火山基本図(VBM)自体が持つ等高線
   (`vt_alti`属性付きベクタ線)で、raster-demのシェーディングとは別物の2D表現

## 実例
- `mapterhorn-japan-bridge` — `style.json`で`terrain: null`のまま、`hillshade`レイヤーを
  自前の`mapterhorn` raster-dem source(Terrarium形式標高PMTiles、DECISIONS.mdで議論した
  ものと同一アーカイブ)から生成。paint設定:
  `hillshade-exaggeration: 0.6`、`hillshade-shadow-color: rgba(60,60,60,1)`、
  `hillshade-highlight-color: rgba(255,255,255,1)`、`hillshade-accent-color:
  rgba(90,90,90,1)`(光源角度はMapLibreのデフォルトのまま)。レイヤー順序は
  background→hillshade→行政界の塗り→それ以外の全ベクタレイヤー・ラベル、という最下層配置
- `kitavolca` — `"terrain": {"source": "mapterhorn", "exaggeration": 1}`をトップレベルで
  明示指定し3D terrainをデフォルト有効。同じmapterhornソースから2D hillshadeレイヤーも
  常設。レイヤー順序は`background → 行政区画(fill) → 航空写真(raster) → hillshade →
  水域(fill) → ...`と、航空写真の上・大半のベクタの下という中間位置。paintは
  `hillshade-exaggeration: 0.6`でグレー系(shadow/highlight/accentとも`rgb(60,60,60)`系)に
  シンプル統一
- `kaga0` — terrain・hillshadeとも未実装(意図的なv0スコープ外)。パフォーマンス制約を
  理由にhillshadeをterrainより先にロードマップへ置いている

# /patterns/maplibre-gl-js/label-halo-icon-image
- title: ラベルの太い白背景は icon-image で作る
- status: reported
- generality: 一般則
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-rendering.md` の「ラベルの太い白背景は icon-image で作る」

## 状況
symbol layerのラベルに、視認性のための太い白背景をつけたい場面。

## 問題
`text-halo-width`はSDFグリフの固定バッファで頭打ちになり、太くできない。

## 解決
`icon-image` + `icon-text-fit: "both"`で、単色画像をテキストのバウンディングボックスに
引き伸ばす方式が正攻法。

## 実例
- `zukaku`

# /patterns/maplibre-gl-js/sld-colors-from-legend
- title: GetLegendGraphicでSLDの色をJSON抽出する
- status: reported
- generality: 個別事情(GeoServer/WFS利用者)
- evidence: 単一事例(vientiane-planning-map)
- renamed-from: `patterns/maplibre-gl-js-rendering.md` の「GetLegendGraphicでSLDの色をJSON抽出する」

## 状況
GeoServer配信のWFSレイヤー(SLDでスタイル定義)を、MapLibreのstyle定義に変換する場面。

## 解決
GetLegendGraphicのリクエストで`format=application/json`を指定すると、SLDの色定義を
直接JSONとして抽出できる。

## 実例
- `vientiane-planning-map` — Virgo/GLUP2030(`geonode:glup2030_cdudcp_v1`、EPSG:32648、
  認証不要)で確認

# /patterns/maplibre-gl-js/fill-below-roads-before-id
- title: 塗り面を注記・建物・道路の下に置くには、最初の道路・建築物レイヤーのidを`beforeId`に渡す
- status: reported
- generality: 一般則
- evidence: 単一事例(plateau-juice)
- renamed-from: `patterns/maplibre-gl-js-rendering.md` の「塗り面を注記・建物・道路の下に置くには、最初の道路・建築物レイヤーのidを`beforeId`に渡す」

## 状況
ベースマップのスタイルの上に、集計結果の塗り面(fill)を重ねるが、注記・建物・道路より
下に置きたい場面。

## 問題
`addLayer`を素直に呼ぶと、最前面に追加され、下図の注記・建物・道路を覆ってしまう。

## 解決
スタイルの最初の道路・建築物レイヤー(`source-layer`が`RdCL`または`BldA`のもの)のidを
探し、`addLayer`の`beforeId`に渡す。

## 実例
- `plateau-juice` — `scripts/mapkit.py`・`docs/index.html`(D20、2026-10-02)

# /patterns/maplibre-gl-js/raster-resampling-nearest-black
- title: `raster-resampling: 'nearest'`が、組み込みブラウザで画像ソースを真っ黒に描いた(未再現・原因未確認)
- status: reported
- generality: 個別事情(1環境での観測。一般化は未検証)
- evidence: 単一事例(snow-hokkaido)。cafebabeは再現を試みていない
- renamed-from: `patterns/maplibre-gl-js-rendering.md` の「`raster-resampling: 'nearest'`が、組み込みブラウザで画像ソースを真っ黒に描いた(未再現・原因未確認)」

## 状況
MapLibre GL JS 5.6.0で、`image`ソース(PNG)のrasterレイヤーに、セルをぼかさず1ピクセル単位で
見せるための`raster-resampling: 'nearest'`を指定する場面。Open MCTの計器の中で、Claude
デスクトップの組み込みブラウザで確認した。

## 問題
`'nearest'`にすると、クラス分類のオーバーレイが**真っ黒に描画された**。`'linear'`にすると
正常に描画される。原因は未確認で、Chrome・Safari・Firefox・スマホ・GitHub Pages上では
確認していない。別の調査で、`raster-opacity`が1未満のときに暗く描画される現象も見ており、
PNGのアルファを0/255に揃えて不透明度を1に固定した後は、半透明の描画は再検証していない。

## 解決
暫定対処は`'linear'`に戻すこと。ただしセルの境界がぼやけるので、離散クラスの表示では
見た目が変わる。別の環境で再現するか確認するまでは、`'nearest'`を指定した場合は、
**実際に使うブラウザで描画結果を目で確かめる**。

## 実例
- `snow-hokkaido` — 報告(2026-10-18、`docs/stage1-checks.md`)。cafebabeは再現を試みて
  いない。`maplibre-gl-js-data-serving.md`の`tileSize<512`の件と同様、未再現の報告として扱う。

# /patterns/maplibre-gl-js/runtime-hydration
- title: ランタイムハイドレーション: 静的style.jsonを持たない
- status: reported
- generality: 一般則
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-data-serving.md` の「ランタイムハイドレーション: 静的style.jsonを持たない」

## 状況
上流(タイルサーバー)のスタイルを、ローカルにコピーして使うか、都度取得するか。

## 問題
静的コピーを持つと、上流のスタイル変更のたびにバックポート作業が発生し、ズレが生まれる。

## 解決
ページ読込時に上流(`stars.optgeo.org`)のスタイルJSONを直接fetchし、`style.sources`/
`style.layers.push()`でその場に独自レイヤーを追加・差し替える。`Promise.allSettled` +
`AbortController`でフォールバックを用意する。

## 実例
- `sas0` — 状況図インスツルメントで採用
- `kitavolca` — `hfu/stars`の設定を手動でバックポートし続けるのをやめ、ページ読込時に
  上流JSONを直接fetchしてid一致でレイヤー定義を差し替える方式に切り替え
  ([コミット2dc4523](https://github.com/hfu/kitavolca/commit/2dc4523)、`docs/app.js`)。
  他リポジトリの正本を消費するだけの立場のプロジェクトなら汎用的に使える

# /patterns/maplibre-gl-js/cors-origin-reflection
- title: CORS: Originを反射する実装に注意
- status: reported
- generality: 個別事情(`stars.optgeo.org`利用者)
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-data-serving.md` の「CORS: Originを反射する実装に注意」

## 状況
`stars.optgeo.org`(Martin)のタイル・スタイル・TileJSONをfetchする場面。

## 問題
CORSはワイルドカードではなく、リクエストのOriginヘッダーを反射する実装になっている。
`credentials: include`のような使い方をする場合、挙動が単純なワイルドカードとは異なる。

## 解決
`credentials`オプションを使う前に、実際のレスポンスヘッダーを確認する。検証には
`curl -I`だけでなく`-H "Origin: https://example.com"`を明示的に付ける必要がある——
Originヘッダーの反射実装は、Originヘッダーなしのリクエストでは`Access-Control-Allow-Origin`
自体が一切返らず、「CORS未対応」に見えてしまう。

## 実例
- `stars-fd`(提供側として把握。`curl -I`だけでは正しい挙動が見えず、Originヘッダーを
  付けて初めて判明した経緯あり)

# /patterns/maplibre-gl-js/attribution-in-tilejson
- title: attributionはTileJSONに埋め込むだけで自動表示される
- status: reported
- generality: 一般則
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-data-serving.md` の「attributionはTileJSONに埋め込むだけで自動表示される」

## 状況
地図隅への帰属表示(attribution)を実装する場面。

## 解決
TileJSON自体に`attribution`フィールドを埋め込んでおけば、style.json側で明示指定しなくても
MapLibre GL JSが自動的に表示する。実装コストがゼロになる。

## 実例
- `stars-fd`(提供側として把握)

# /patterns/maplibre-gl-js/explicit-tile-size
- title: tileSizeは明示する(512px vs 256px の混在)
- status: reported
- generality: 一般則
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-data-serving.md` の「tileSizeは明示する(512px vs 256px の混在)」

## 状況
512px(retina)前提のスタイルと、GSI地理院タイルのような256px前提のスタイルが混在する場面。

## 問題
`tileSize`をstyle.json側で明示しないと、サーバーサイドレンダリング(PDF生成等)のような
ツール連携で崩れることがある。

## 実例
- `zukaku`(Field Papersで実際に踏んだ)

# /patterns/maplibre-gl-js/pmtiles-via-martin
- title: 大容量データはPMTiles + Martinのpmtiles.sourcesで
- status: reported
- generality: 一般則
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-data-serving.md` の「大容量データはPMTiles + Martinのpmtiles.sourcesで」

## 解決
リモートファイルへのrangeリクエストを使い、自前コピーを持たずに配信できる。

## 実例
- `height-coverage`

# /patterns/maplibre-gl-js/vector-tile-size-under-512-hang
- title: ベクタソースに`tileSize`<512を指定すると無言でハングする(v6.6、zukakuの実験)。タイル枚数は`page.on('request')`で数える
- status: reported
- generality: 一般則(zukakuの実験による。未コミット・cafebabe側では未再現)
- evidence: 単一事例(zukakuの実験。未コミット)。cafebabeは再現していない
- renamed-from: `patterns/maplibre-gl-js-data-serving.md` の「ベクタソースに`tileSize`<512を指定すると無言でハングする(v6.6、zukakuの実験)。タイル枚数は`page.on('request')`で数える」

## 状況
ベクタソースで、より深いズームのタイルを取りたい(`tileSize`を小さくして実効ズームを
上げる)と考える場面。あるいは、取得したタイル枚数を計測したい場面。

## 問題
- maplibre-gl 6.6では、ベクタソースに`tileSize`<512(256/128)を指定すると、スタイル
  適用が始まらず**無言でハング**する(512は正常)。「ベクタでも`tileSize`で深いズームの
  タイルを取れる」という仮説は覆った
- タイル取得はWeb Worker内で行われるため、メインスレッドの
  `performance.getEntriesByType('resource')`には出ない

## 解決
ベクタでは`tileSize`を512のままにする。タイル枚数を数えるなら、Playwrightの
`page.on('request')`を使う。

## 実例
- `zukaku` — 2026-10-02の実験(未コミット)。出所はzukakuの報告のみで、cafebabe側では
  再現していない

# /patterns/maplibre-gl-js/overture-buildings-tile-duplicates
- title: Overture buildingsのPMTiles(stars配信)を、タイル単位で集計するときの注意(未確定)
- status: open
- generality: 個別事情(cvalda。実測は1か所で、原因の切り分けは未了)
- evidence: 単一事例(cvalda)。2026-11-29に cafebabe が cvalda の notes/stage6.md を読んで測定結果を本文に追記した。cafebabeは再現していない
- renamed-from: `patterns/maplibre-gl-js-data-serving.md` の「Overture buildingsのPMTiles(stars配信)を、タイル単位で集計するときの注意(未確定)」

## 状況
`stars.optgeo.org/overture_buildings`(MVT、maxzoom 14、レイヤ`building`)のタイルを、ブラウザ上で
読み込んで、建物の面積などを集計する場面。

## 問題
cvalda(2026-11-21の報告、実測は隣接2タイル×2か所)によると、z14のタイルでは、extentの外に頂点を持つ
地物が約10%あり(タイルにbufferがある)、**同じidの建物が隣接する2タイルの両方に約185〜226件重複**して現れた。
z15のタイルは404。**タイルごとに数えると二重に数える**可能性がある。切断された図形なのか、全体の図形が
両方に入っているのかは、未測定。

## 解決
未確定。集計の前に、idで重複を除くか、タイルの境界の内側だけを数えるかを決める。決める前に、実タイルで
重複の中身(切断か全体か)を確かめる。cafebabeは、この実測を再現していない。

## 実例
- `cvalda`(当初は報告のみで`notes/`は未push。2026-11-29に`notes/stage6.md`を読んだ。cafebabeが確かめたのは、タイル(14/14625/6016)が約1.18MBのMVTであることと、
  TileJSONのmaxzoomが14であること)
- 関連: `doverture`は、Overtureとbvmapを比べるとき、件数比と面積比で読みが変わると注意している
  (`dwg7/doverture`のREADME、D31)

**追記(2026-11-29、cvaldaの`notes/stage6.md`(2026-11-22)をcafebabeが読んで)**: 上の未測定の点は、cvaldaが測った。
- Overture(z14、extent 4096): z14の境界付近の建物は、同じ`id`で両方のタイルに入り、その**4〜6割は形が違う**
  (片方または両方がbufferの端で切れている)。例: 14625/6016の東の境界で、両方にある226件のうち同一125件、違う101件。
  「コピーの外接矩形の中心」で持ち主を決める旧規則は、1つのコピーしか見ないので、境界沿いで建物を二重に(しかも
  部分のまま)出していた。
- **bvmap-koicha(z16、extent 8192)にも同じ欠陥がある**。タイルにbuffer(最大160/8192)があり、境界付近の建物は、
  両方に丸ごと入るか、互いに重なる2つの部分に切れて入る。3×3ブロックで、つなぎ合わせると建物数は12.7〜17.9%減った。
- cvaldaの解決: 近隣のタイルも読み、Overtureは同じ`id`のコピーを、koichaは**別のタイルどうしで重なる**部分を、
  正確な和(union)でつないでから、つないだ建物の外接矩形の中心で持ち主を1つに決める(接しているだけではつながない
  ので、壁を共有する2棟は2棟のまま)。検査で、二重に出る`id`は0件。
- 描画には影響しない(MapLibreは描くときにタイルで切り取る)。影響するのは、タイル単位の**集計と書き出し**。
- cafebabeの解釈: 「タイルのbufferの中の地物を、タイルごとに数えると二重に数える」は、配信元(stars)やデータ
  (koicha・Overture)に依らず、ベクタタイルを集計に使うとき一般に起きる。ただし実例はcvaldaの1件で、cafebabeは
  再現していない。タグは個別事情のまま

# /patterns/maplibre-gl-js/mlt-on-martin
- title: MLTのPMTilesをMartinで配るときは、PMTilesの圧縮を「なし」にする。複合ソースはMLTを再符号化しない
- status: reported
- generality: 個別事情(stars。Martin 1.14.0での観察)
- evidence: stars の記録と報告、cvaldaの確認。cafebabeは再現していない。範囲は本文の追記
- renamed-from: `patterns/maplibre-gl-js-data-serving.md` の「MLTのPMTilesをMartinで配るときは、PMTilesの圧縮を「なし」にする。複合ソースはMLTを再符号化しない」

## 状況
MLT(MapLibre Tile、`application/vnd.maplibre-tile`、PMTilesのtile type 6)のPMTilesを、Martinで配信する場面。

## 問題
- PMTilesのタイルを gzip・brotli・zstd で圧縮すると、Martin 1.14.0 は MLT を読めない(「not yet supported」)。
- 複数の地域ファイルを1つのスタイルで使うために、Martinの複合ソース(パスにIDをカンマでつなぐ)を使うと、
  タイルが作り直されるのか、TileJSONがどう見えるのかが分からない。

## 解決
- MLTのPMTilesは、タイルの圧縮を「なし」で作る(内部のディレクトリは gzip でよい)。
- 複合ソースは、重ならない地域どうしならMLTでも使える。タイルはバイト単位で同じまま返り、content type も
  `application/vnd.maplibre-tile` のまま。ただし複合ソースのTileJSONの`vector_layers`は、ソースの数だけ同じレイヤ名が
  重複して並ぶ(描画には影響しないが、レイヤ数を数えるときに注意)。

## 実例
- `stars` — 複合ソース `bvmap-koicha-hokkaido,bvmap-koicha-tokyo` で、4件のタイルが単独ソースとバイト単位で一致することを
  starsが測った(2026-10-24)。MLT+圧縮が読めない点は`bvmap-koicha`のセッションの報告で、**starsは確かめていない**と
  記録している。出典: `hfu/stars`の`docs/KNOWN_FACTS.md`(cafebabeが2026-11-29に読んだ。cafebabeは再現していない)。
  その後、2026-11-28に全国1ファイルの`bvmap-koicha`(tile type 6、圧縮なし)に切り替え、複合ソースは使わなくなった
  **追記(2026-11-29、starsに照合)**: starsが確かめられるのは、配っているMLT(`bvmap-koicha*`、`dorayaki-*`)が
  すべてタイルの圧縮「なし」で、Martinがそのまま通すことまで。「なし」が**必須か**は、starsは試していない。
  全国ファイルのヘッダは、tile type 6・タイルの圧縮なし・内部の圧縮gzip・z3〜16(starsが読んだ)
- `cvalda` — 北海道内の6タイル(z14〜16)で、全国の`bvmap-koicha`と`bvmap-koicha-hokkaido`がバイト単位で一致した
  (どちらもMLT。cvaldaの確認、2026-11-29)。地域ファイルから全国ファイルへ切り替えても、北海道内のタイルの中身は
  変わらないことの裏付け(6タイルのみ)

# /patterns/maplibre-gl-js/martin-serving-behaviour
- title: Martinの配信の細かな挙動(1.14、stars の観察)。スタイルは再直列化され、欠けたタイルは範囲内で204
- status: reported
- generality: 個別事情(stars。Martin 1.14.0での観察)
- evidence: 単一事例(starsの報告、2026-11-29)。cafebabeは確かめていない
- renamed-from: `patterns/maplibre-gl-js-data-serving.md` の「Martinの配信の細かな挙動(1.14、stars の観察)。スタイルは再直列化され、欠けたタイルは範囲内で204」

## 状況
Martinで配るスタイル・TileJSON・タイルを、元のファイルや期待と照らして確かめる場面(配信の検査、キャッシュ、
クライアントのエラー処理)。

## 問題
- 配信されたスタイルを、元のファイルとバイト単位で比べると、一致しない。
- TileJSONの`tiles`の雛形に、何が入るかが分からないと、キャッシュを避けるクエリの扱いを誤る。
- タイルが無いときの応答が、場所によって違う。

## 解決
- スタイルの照合は、JSONとして比べる(Martinは再直列化するので、JSONとしては等しいが、バイト単位では違う)。
- TileJSONは、リクエストのクエリ(例: `?cb=`)を`tiles`の雛形に写す。キャッシュを避けるクエリが、タイルの
  URLにも伝わることを前提にする。
- ズームの範囲内で無いタイルは204、範囲外は404が返る。404をエラーとして扱う検査は、範囲内の欠けを見逃す。
- MLTは tile_type 6 として配られる。
- 監視しているディレクトリに新しい`.pmtiles`を置くと、fs-watchで再起動なしに登録される。再起動が要るのは、
  `config.yaml`で新しいソースIDを足すときと、新しいスタイルのファイルを足すときだけ。`sprites.paths`の
  ディレクトリは、起動前に存在している必要がある。
- 性能の目安(Raspberry Pi 4、1 Gb/sのLANで直結): ラスタのPMTilesは回線で頭打ち(約112 MB/s)。ベクタ(bvmap)は
  CPUで頭打ち(約290〜420 rps)。

## 実例
- `stars` — 上のすべて。2026-11-29時点で、`/catalog`にソース52・スタイル10・スプライト4。starsの報告
  (cross-session、2026-11-29)。cafebabeは確かめていない

# /patterns/maplibre-gl-js/collapsible-panel
- title: 左上パネルは折りたたみ可能にする
- status: reported
- generality: 一般則(UI)
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-embedding.md` の「左上パネルは折りたたみ可能にする」

## 解決
`data-collapsed`属性 + トグルボタンで最小化可能にする。

## 実例
- `kitavolca` — 実装済み

# /patterns/maplibre-gl-js/docked-hover-panel
- title: ホバー情報は固定ドッキングパネルで表示する
- status: reported
- generality: 一般則(UI)
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-embedding.md` の「ホバー情報は固定ドッキングパネルで表示する」

## 問題
複数レイヤーが重なる箇所で、フローティングツールチップだと情報が読みにくい。

## 解決
`queryRenderedFeatures(event.point, { layers: [...優先順位付き配列...] })`で、1つの
固定ドッキングパネルに情報を出す。

## 実例
- `sas0`

関連: 下記「中心固定型の放射状コントロール/インジケーター」——同じ根本問題(地点に紐づく
多値情報の提示)への別解(固定ドッキングパネル vs 放射状リング)。

# /patterns/maplibre-gl-js/radial-indicator
- title: 中心固定型の放射状コントロール/インジケーター
- status: reported
- generality: 一般則
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-embedding.md` の「中心固定型の放射状コントロール/インジケーター」

## 状況
MapLibre GL JSの地図上で、ある一点(クリック地点、またはサンプリング中の地点)に紐づく
複数の値やアクションを同時に提示したい場面。ポップアップやドロップダウンでは足りない
事情がある——提示したい項目が方位・順位など空間的/序列的な意味を持ち、リスト化すると
その意味が失われる。3プロジェクト(vientiane-planning-map、height-coverage、ferspas57)が
この構成に行き着いた(うち1つは移植——実例欄参照)。上記「ホバー情報は固定ドッキングパネルで
表示する」(sas0)と同じ根本問題(地点に紐づく多値情報の提示)への、別解にあたる。

## 問題

- **地点そのものを隠したくない**。ポップアップの箱は注目地点の上に被さる。放射状に
  「周囲へ」逃がせば中心の地点は見えたままになる
- **位置に意味を持たせたい vs 持たせなくてよい**。方位ボタンなら「ボタンの位置=見る方向」
  という直接的な空間対応が成立する(ドロップダウンの「北を見る/南を見る」でも機能はするが、
  この直接性が壊れる)。値の提示なら位置は順位の符号化に流用できる
- **タッチデバイスにはホバーが無い**。マウスカーソル追従型の設計はタッチで成立しない。
  ただしクリック(タップ)起動ならMapLibreがタップをクリックに正規化する
- **中心スロットは誤操作の名所**。開くためのクリックと中心要素のクリックが同一ジェスチャ内
  で衝突しうる(後述)
- **画面端・他UIとの干渉**。全周360°に配置すると、画面下部のパネルや地図コンテナの
  `overflow: hidden`に要素が食われることがある

## 解決

共通機構はひとつ: アンカー点の画面座標を起点に、角度→ピクセルオフセットで各要素を配置する。
固定N方位でも、可変個の値バブルでも式は同じ。

```js
// 0°=画面上方向、時計回り。固定8方位なら angleDeg = i * 45、
// 可変 n 個を弧に並べるなら angleDeg = ARC_START + i * (ARC_END - ARC_START) / (n - 1)
function radialOffset(cx, cy, angleDeg, radius) {
  const rad = (angleDeg - 90) * Math.PI / 180;
  return { x: cx + radius * Math.cos(rad), y: cy + radius * Math.sin(rad) };
}
```

位置が「実世界の方位」を意味する場合は、画面上の角度を地図の回転に折り込んでから使う
(地図を回転させても各ボタンが正しい実方位を指す):

```js
const heading = Math.round((screenOffset + map.getBearing() + 360) % 360);
```

その上で、3実装は以下の軸で本当に分岐している。どれも各自の制約下で成立した等価な解で
あり、どれかが「完成形」なのではない。

| 軸 | vientiane-planning-map | height-coverage | ferspas57 |
|---|---|---|---|
| アンカー | クリック地点(画面上に固定) | クリック地点 | **地図の画面中心に常駐**。パンで実世界側の地点が動く |
| トリガー | クリックのみ、`map.on("click", "zoning-fill", ...)`でレイヤ限定 | クリックのみ、レイヤ制限なし(地図全域)。中央編集ボタンの出し分けのみ`buildings-not-input`ヒット判定 | イベントなし。ズーム3超で常時、`moveend`(200msデバウンス)で再サンプル |
| 中身 | アクション(Street Viewへの8方位リンク) | アクション(同8方位リンク+条件付き中央編集ボタン) | データ読み出し(地点の商品適性スコア、最大13個) |
| 符号化チャンネル | 位置=方位そのもの(罫線ではなく意味) | 同左 | 冗長多重化: 枠色(ラスタと同じ0–100ランプ)+直径(画面内min/max相対)+位置(高い順に12時から時計回り)+小さな数値表記 |
| アイコン言語 | **矢印グリフ**(↑↗→↘↓↙←↖)。方位の文字ラベル(N/NE/E...)ではなく矢印を選んだのは、地図が回転しても矢印は見た目どおりの方向を指し続けるが、文字ラベルは回転後に実際の方向と食い違うため | 未確認(ボタンの見た目については未報告) | 絵文字・旗絵文字(言語非依存。数字も言語非依存とみなし補助表示) |
| 円周 | 全周360°・固定8方位 | 全周360°・固定8方位 | 上側**約170°の弧**のみ(全周だと下位バブルが画面下部パネルに隠れた——スクリーンショットで発覚) |

個別の落とし穴と対処:

- **中央ボタンの誤発火**(vientiane-planning-mapが最初に踏んだ): 開くだけのはずのクリックで
  中央ボタンのハンドラまで同一ジェスチャ内で発火し、そのまま遷移した。ただし本人による
  明示的な留保あり——**実ブラウザ(非自動化)での再現は未確認**で、mousedown/mouseup間で
  再ヒットテストする自動化ハーネス特有の挙動かもしれない。対処は2通りが実在し、中央スロットが
  実質的な機能を持つかで分かれる:
  - **撤去**(vientiane-planning-map): 中央「方位指定なし」ボタンはGoogle側のフォールバックで
    代替可能だったため、緩和ではなく削除。副次効果としてクリック地点が隠れなくなった
  - **時間差ガード**(height-coverage): 中央の編集ボタン(iDエディタ導線)には固有の価値が
    あるため維持し、`pointer-events: none`で生成して300ms後に有効化
- **DOM配置**(vientiane-planning-map): `maplibregl.Popup`ではなく素の`<a>`を
  `position: fixed`で`document.body`直下に置く。地図コンテナ配下だと`overflow: hidden`に
  端の要素が食われる。位置は`map.getContainer().getBoundingClientRect()` + `e.point`から
  計算。閉じ条件は外側クリック(`element.contains()`)、Escape、`movestart`(パン/ズーム/回転
  で固定ピクセル位置が古くなるため)
- **絶対スケールの罠**(ferspas57): バブル直径を絶対0–100で描くと、実データが狭い帯に
  固まっていて全部同じ大きさに見えた。画面内min/max相対にして解決。半径自体も
  `clamp(60, 150, vmin*0.22)`のビューポート相対でリサイズ時に再計算

**タッチ/モバイル**: 3実装とも実機・エミュレーションでの検証は未実施。設計上の配慮には差が
ある——ferspas57はホバー非依存(パンはマウスとタッチで同一ジェスチャ)を選んでおり、他2つは
クリック起動なのでMapLibreのタップ正規化で動く「はず」——が、検証済みの実装はひとつもない。
ここは3者共通の未解決事項。

## 実例

3件は独立収斂ではない。系譜は次のとおり(上記「ホバー情報は固定ドッキングパネルで表示する」
とは別の、色相/彩度エントリ(`patterns/style-composition.md`)が同じ2プロジェクト間で引いた
区別と同じ流儀):

- `vientiane-planning-map`(**原型**) — 都市計画区域クリックでStreet View 8方位リンクを
  放射配置。放射レイアウト自体がユーザー指定(「関心方向は概ね一致するはずで、逆向きを
  見せられると酔う」)で、方位の空間的直接性が要件だった
- `height-coverage`(**vientiane-planning-mapからの移植、差分2点**) — 差分は
  (1) トリガーを建物限定から地図全域のクリックへ拡張(道路網も不完全なため、道路限定に
  すると同じ問題を再生産すると判断)、(2) 中央に条件付き編集ボタンを追加
  (`buildings-not-input`ヒット時のみ)し時間差ガードで維持。「円形に配置したい」という発想は
  移植元を見て採用したもので、独立に発案したものではない
- `ferspas57`(**独立設計**) — `docs/score_probe.js`。連続パン駆動サンプリング(離散
  クリックではなく)という別のインタラクションモデルで、FAO GAEZ適性スコアの多値読み出しに
  使用

# /patterns/maplibre-gl-js/hash-namespacing
- title: hash:"map" で名前空間化する
- status: normative
- generality: 一般則(**推奨**、hfuさん承認、2026-09-03、claude-mct実施のD6サーベイより)
- approved: hfuさん、2026-09-03(claude-mct実施のD6サーベイの推奨。旧構造のタグに記録)
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-embedding.md` の「hash:"map" で名前空間化する」

## 状況
`hash: true`でURLに地図状態を保持したいが、アプリ独自の状態(パネル開閉等)もURLハッシュに
持たせたい場面。

## 問題
`hash: true`だと、URLハッシュがアプリ独自の状態と衝突しうる。

## 解決
`hash: "map"`にすると、URLハッシュが`#map=z/lat/lng/bearing/pitch`と名前空間化され、
MapLibreの`Hash`クラスは自分のキー以外に手を出さなくなる。アプリ独自の状態を同じhashに
同居させられる。

## 実例
- `zukaku`、`height-coverage`

# /patterns/maplibre-gl-js/toggle-state-from-events
- title: UIトグルの初期状態を決め打ちせず、実際のmap状態にイベントで同期する
- status: reported
- generality: 一般則(UI)
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-embedding.md` の「UIトグルの初期状態を決め打ちせず、実際のmap状態にイベントで同期する」

## 状況
terrain有効/無効の切り替えチェックボックスのように、map側の状態とUI表示を一致させたい
コントロールを実装する場面。

## 問題
HTML側の`checked`属性とJS側のデフォルト値を二箇所で管理すると、どちらかを変更し忘れた
ときに状態がずれる。TerrainControlのような組み込みボタンからmap状態が変わった場合、
チェックボックス側だけ追従できず食い違うこともある。

## 解決
HTML側に`checked`属性を書かず、style.json側で宣言した状態を正とする。
`map.on('terrain', () => { checkbox.checked = !!map.getTerrain(); })`のように、map自身の
状態変化イベントを購読してUIを同期させる。デフォルト値の二重管理が構造的に発生しない。

## 実例
- `kitavolca` — terrainチェックボックスで採用。TerrainControlボタン経由の操作でも同じ
  イベント経由でチェックボックスが追従する(2026-09-04、terrain/hillshadeヒアリングより)

# /patterns/maplibre-gl-js/map-remove-on-destroy
- title: map.remove()を確実に呼ぶ(埋め込み先がビューを再構築する場合)
- status: reported
- generality: 一般則
- evidence: 単一事例(sas0)
- renamed-from: `patterns/maplibre-gl-js-embedding.md` の「map.remove()を確実に呼ぶ(埋め込み先がビューを再構築する場合)」

## 状況
Open MCTのような、ビューを破棄・再構築するホスト環境にMapLibreを埋め込む場面。

## 問題
teardown処理が無いと、インスタンスを作り直すたびにWebGLコンテキストがリークする。

## 解決
埋め込み先のview destroy時に`map.remove()`を確実に呼ぶ。

## 実例
- `sas0`(Open MCTインスツルメントとして埋め込み)

# /patterns/maplibre-gl-js/native-over-iframe
- title: iframe埋め込みよりネイティブ埋め込みを検討する
- status: reported
- generality: 個別事情(埋め込み型ダッシュボード)
- evidence: 単一事例(sas0)
- renamed-from: `patterns/maplibre-gl-js-embedding.md` の「iframe埋め込みよりネイティブ埋め込みを検討する」

## 問題
iframeでの埋め込みは、sandbox属性(`allow-same-origin`等)まわりの問題に繰り返し遭遇する。

## 解決
ネイティブなインスツルメント/コンポーネントとして直接埋め込む形に切り替える。

## 実例
- `sas0` — 過去にiframe方式を試し、放棄してネイティブ埋め込みに移行

# /patterns/maplibre-gl-js/v6-worker-url
- title: MapLibre GL JS v6 をバンドラで取り込むなら`setWorkerUrl`を明示する
- status: reported
- generality: 一般則
- evidence: 寄稿(doverture)+ 追記の報告(dorayaki、cvalda)。cafebabeが部分的に確かめた事柄(6.0.0〜6.19.0のワーカーのimportの有無、Vite 8でのビルド成果物、Pages上のワーカーのMIME)は本文の追記に、確かめた日と方法つきで書かれている。中心の主張(沈黙する失敗)はdovertureの報告
- freshness: 版に依存。最終確認 2026-11-21(6.19.0)
- summary: 「バンドラが MapLibre をバンドルに取り込むと`import.meta.url`は`assets/index.js`になり、存在しない`assets/maplibre-gl-worker.mjs`を探しに行って404になる。」 … 「運用上の指針: 6.13.0以降なら`?url`か`?worker&url`の1行で足りる。」
- see-also: /patterns/maplibre-gl-js/version-by-bundler
- renamed-from: `patterns/maplibre-gl-js-embedding.md` の「MapLibre GL JS v6 をバンドラで取り込むなら`setWorkerUrl`を明示する」

## 状況
MapLibre GL JS v6 を Vite 等のバンドラでアプリに取り込み、ビルドした静的ファイルを配信する場面。

## 問題
v6 は **main / shared / worker の3ファイル分割配布**で、ワーカーの場所を実行時に
自分の`import.meta.url`から組み立てる:

```js
let e = import.meta.url;
let t = e.endsWith("-dev.mjs") ? "maplibre-gl-worker-dev.mjs" : "maplibre-gl-worker.mjs";
return new URL(`./${t}`, e).href;
```

バンドラが MapLibre をバンドルに取り込むと`import.meta.url`は`assets/index.js`になり、
**存在しない`assets/maplibre-gl-worker.mjs`を探しに行って404**になる。文字列を実行時に
組み立てるためバンドラは静的に拾えず、ビルドは何の警告も出さない。

さらに厄介なのは**失敗の仕方**で、次の症状が揃う:

- **ラスタタイルは正常に表示される**(ワーカーを使わないため)
- **GeoJSONソースもベクタタイルも、まったく同じように沈黙する**(どちらもワーカーでタイル化する)
- `map.on('error')`が**何も出さない**。MapLibre はワーカーの読み込み失敗を`error`イベントに
  出さない
- `map.isSourceLoaded(id)`が`false`のまま、`idle`イベントも永久に来ない
- `new Worker(blob, {type:'module'})`を自前で試すと成功する。**ブラウザ側は正常**で、
  MapLibre 固有の問題

「ラスタは出るがベクタが出ない・`idle`が来ない・エラーも出ない」を見たら、まずこれを疑う。

## 解決
ワーカーを資産として出させ、場所を明示的に教える:

```js
import maplibreWorkerUrl from 'maplibre-gl/dist/maplibre-gl-worker.mjs?url';
maplibregl.setWorkerUrl(maplibreWorkerUrl);
```

**ただしワーカー1ファイルでは足りない。** worker はさらに`./maplibre-gl-shared.mjs`
(500KB超)を import する。`?url`は1ファイルしか出力しないので、これも404になり、
**まったく同じ無言の失敗が再発する**。出力した`.mjs`の`from "./X.mjs"`を辿って、
必要なものを全部`assets/`へ運ぶ(閉包が取れるまで繰り返す)。ファイルを名指しで
コピーするのではなく閉包にするのは、上流の分割構成が変わっても壊れないため。

**ビルド成果物に対する検査**を自動テストに入れておくと、この種の沈黙する失敗を人の目に
頼らず捕まえられる。ただし**検査も閉包にする**こと——「ワーカーが1個あるか」だけの
確認では、その依存の404を捕まえられない。**検査は失敗の形に合わせて一般化しないと、
次の変種を逃す。**

なお、ビルド出力のファイル名を`entryFileNames: 'assets/app.js'`のような**リテラルの固定名**
にするのも避ける。複数のエントリが同じ名前を要求して片方が消える。ハッシュを避けたい場合は
`'assets/[name].js'`にする。

**CDNで直接読む場合(2026-10-02、plateau-juice)**: v6はESMのみで、`dist/maplibre-gl.js`は
CDN(unpkg `maplibre-gl@6`)で404になる(v6.11.2で`.js`が404、`.mjs`が200であることを
cafebabe側でも確認)。`<script type="module">`で`dist/maplibre-gl.mjs`を読み込む。

## 実例
- `doverture` — Vite + MapLibre GL JS v6 で遭遇。空中写真(ラスタ)だけが表示され、
  PMTiles も GeoJSON も無言のまま描かれない状態が続いた。`map.on('error')`・
  `queryRenderedFeatures`・ワーカー単体テストのいずれでも特定できず、**開発サーバーの
  アクセスログの404**で確定した([DECISIONS.md D18](https://github.com/dwg7/doverture/blob/main/DECISIONS.md))

**訂正・追記(2026-11-13、cafebabeが再検証)**: 上の「ワーカー1ファイルでは足りない」(workerが
`./maplibre-gl-shared.mjs`をimportする)は、**6.12.x以前の話**で、**6.13.0以降は当てはまらない**。
unpkgの`dist/maplibre-gl-worker.mjs`を版ごとに確かめた結果、6.0.0〜6.12.0は約19KBでsharedを
import、6.13.0(2026-10-06)以降は約508〜520KBの自己完結で`import`が無い(6.18.0まで確認。
6.11.3は404で存在しない)。ワーカーの場所を`import.meta.url`から組み立てる実装は6.18.0
(2026-11-11)でも同じで、バンドラ下で`setWorkerUrl`が要る点は変わらない(`?v=`のクエリが付くようになった)。
Vite 8 + `maplibre-gl@6.18.0`の最小アプリをビルドして確かめた(**ビルド成果物の確認まで。
ブラウザでの実行は未確認**):
- `…/maplibre-gl-worker.mjs?url` → `assets/maplibre-gl-worker-<hash>.mjs`の1ファイル(importなし)
- `…/maplibre-gl-worker.mjs?worker&url` → `assets/maplibre-gl-worker-<hash>.js`の1ファイル(importなし、
  即時関数でくるむ形)。`dwg7/miso-geo`(D7、2026-10-31)がこちらを採用している。「Viteのworker
  パイプラインを通すので、sharedのチャンクも一緒にバンドルされる」という利点は、6.12.x以前で意味があった。
**運用上の指針**: 6.13.0以降なら`?url`か`?worker&url`の1行で足りる。6.12.x以前を使う場合だけ、
上の「閉包を`assets/`へ運ぶ」手順(または`?worker&url`)が要る。版を固定せず`^6`で更新される
プロジェクトでは、成果物の検査(ワーカーとそのimportがすべて存在すること)を残しておくと、
どちらの版でも沈黙する失敗を捕まえられる。

**追記(2026-11-13、dorayakiの報告)**: バンドラを使わない、または1ファイルにまとめる2つの形が、
サブパス(`/dorayaki/`)の下で動いたと報告された。いずれも`maplibre-gl@6.16.0`、**ローカル配信のみ**
(`python3 -m http.server`、Claudeのブラウザペイン)で、GitHub Pages上では未確認。コードは報告時点で
未push(ブランチ`claude/dorayaki-pages`は、cafebabeからはまだ見えない)。
- **並置(バンドラなし)**: `docs/vendor/maplibre-gl/`に`maplibre-gl.mjs`・`maplibre-gl-worker.mjs`・
  `maplibre-gl.css`を置き、import mapを相対パス(`./vendor/maplibre-gl/maplibre-gl.mjs`)で向ける。
  `import.meta.url`がそのファイル自身になるので、ワーカーは隣から解決され、**`setWorkerUrl`は要らない**。
  アクセスログで`…/maplibre-gl-worker.mjs?v=6.16.0`が200。ベクタの下図(bvmap-starlight)も描画された。
- **1ファイル(JSとCSSをindex.htmlにインライン)**: esbuildでアプリとMapLibreを1つのESM(約1.09MB)に
  まとめ、`<script type="module">`にインラインする(`</script`はエスケープ)。**ワーカーだけは
  インラインできない**ので、`docs/maplibre-gl-worker.mjs`として隣に置く。バンドルすると
  `import.meta.url`がページになるため、`setWorkerUrl(new URL("maplibre-gl-worker.mjs",
  document.baseURI).href)`でページ相対に指す。ビルドは、ワーカーが別の`maplibre-gl*.mjs`に言及するか
  相対importを持つ場合に失敗させる(上の「成果物の検査」の実装例)。
- **cafebabeが確かめたこと**: `maplibre-gl-shared.mjs`は6.13.0以降、配布物に残っているが**0バイト**
  (unpkgで6.13.0・6.16.0・6.18.0が0バイト、6.12.0は約517KB)。上の訂正(6.13.0から自己完結)と整合する。
- **追記(2026-11-14)**: 1ファイルの形はGitHub Pagesに公開され、ワーカーが`text/javascript`で200で
  返ることをcafebabeがcurlで確認した(module workerに必要なMIME)。ブラウザでの描画は未確認
  ([`static-site-publishing.md`](static-site-publishing.md)の実例参照)。
- 非表示のブラウザペインでは`load`が発火せず、この沈黙する失敗と見分けにくい
  ([`agent-execution-gotchas.md`](agent-execution-gotchas.md)の実例参照)。

**追記(2026-11-21、cvalda の報告)**: 1ファイルに**ワーカーも含めた**形が、ローカル配信で動いたと報告された
(maplibre-gl 6.19.0、Vite 8.3.8、vite-plugin-singlefile 2.3.4。ローカル配信とブラウザペインのみ。
GitHub Pages・実機は未確認。cvalda の`notes/`はまだリモートに無く、コードと記録は未確認)。
- 自前の小さなWorkerは`?worker&inline`で単一の`index.html`の中で動いた。
- MapLibreのワーカーは、`?raw`で文字列として取り込み、`Blob`→`URL.createObjectURL`→`setWorkerUrl`とすることで、
  **隣に置かず**単一ファイル(約1.7MB)のまま、MLTのベクタタイルが描画された。上のdorayaki(ワーカーを隣に置く)とは
  別の道で、「ワーカーはインラインできない」は**この方法で覆った**(報告)。
- cafebabeが確かめたこと: 6.19.0の`maplibre-gl-worker.mjs`は約550KBで、相対`import`が無い(自己完結)。
  この形は、ワーカーが自己完結の6.13.0以降でしか成り立たない(6.12.x以前はsharedのimportが要る)。
- `maplibre-gl` v6は default export が無く、`import * as maplibregl`(または名前付き)で読む。
- 非表示のブラウザペインでは`requestAnimationFrame`が止まり、スタイルが永久に読み込まれない(コードは正常で、
  ペインを前面にすると直る)。[`agent-execution-gotchas.md`](agent-execution-gotchas.md)の既存の知見と同じ型。

# /patterns/maplibre-gl-js/headless-no-webgl
- title: ヘッドレスレンダリングはWebGLキャンバスを含められない
- status: reported
- generality: 一般則
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-output-testing.md` の「ヘッドレスレンダリングはWebGLキャンバスを含められない」

## 状況
Playwright等でMapLibre GL JSのページをPDF化・画像化する場面。

## 問題
`page.pdf()`(Playwright/CDP)は生きたWebGLキャンバスを含められない。

## 解決
`canvas.toDataURL("image/png")`で画像化し、`<img>`に差し替える。

## 実例
- `zukaku`

# /patterns/maplibre-gl-js/print-vs-playwright-pdf
- title: 実ブラウザの印刷とPlaywrightのpage.pdf()は別コードパス
- status: reported
- generality: 一般則
- evidence: 寄稿(zukaku)
- renamed-from: `patterns/maplibre-gl-js-output-testing.md` の「実ブラウザの印刷とPlaywrightのpage.pdf()は別コードパス」

## 問題
実ブラウザの「印刷→PDF保存」とPlaywrightの`page.pdf()`は内部コードパスが違う。
Playwright検証だけでは、実ブラウザ特有の印刷不具合(色ズレ、Windowsドライバの向き切替
バグ等)を再現できないことがある。「自動テストで確認済み」は「実際のOSレベルのレンダリング/
印刷パイプラインを通した」ことの証明にならない。

## 解決
印刷パイプラインの最終検証は、実ブラウザでも行う。
(参考: https://andre.arko.net/2025/05/25/chrome-headless-print-to-pdf/)

## 実例
- `zukaku` — 実機バグ報告3件([dwg7/zukaku#2](https://github.com/dwg7/zukaku/issues/2)、
  [#4](https://github.com/dwg7/zukaku/issues/4)、[#6](https://github.com/dwg7/zukaku/issues/6))
  すべてが、Playwrightでは一度も再現しなかった
  ([ADR 0007追記](https://github.com/dwg7/zukaku/blob/main/adr/0007-client-side-print-mode.md))

**訂正・深掘り(2026-10-02、zukakuより)**: 「`window.print()`と同じ印刷パイプラインを通る
はず」という想定自体は正しかったが、**オプトインが必要**だった——`page.pdf()`に
`preferCSSPageSize: true`を渡さないとCSSの`@page`が無視され、Letter判(612x792pt)に
戻る。生成PDFのmediabox(用紙サイズ)を実測するまで気づかなかった
(`scripts/render/lib.js`、zukaku ADR 0013追記・D18)。「同じはず」と思ったら、結果の
物理サイズを測って確かめる。

# /patterns/maplibre-gl-js/hidden-pane-zero-size
- title: ブラウザ自動化ツールの非表示ペインでは、コンテナサイズが0x0になりうる
- status: reported
- generality: 一般則
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-output-testing.md` の「ブラウザ自動化ツールの非表示ペインでは、コンテナサイズが0x0になりうる」

## 状況
Claude Codeのブラウザプレビューのような自動化ツールで、MapLibre GL JSページを検証する場面。

## 問題
`new maplibregl.Map()`はコンストラクタ実行時にコンテナのサイズを一度だけ測定してcanvasに
焼き込む仕様。プレビューペインが「表示されていない」タイミングだと、コンテナの
`getBoundingClientRect()`が実際には0x0を返すことがある(ツールの状態確認結果に"The Browser
pane is currently hidden."と出ているときは要注意)。ページ自体は正常でも、この一瞬に初期化が
走ると地図が完全に真っ黒になる。

## 解決
`window`の`resize`イベントと`document`の`visibilitychange`(`visible`になった瞬間)の両方で
`map.resize()`を呼ぶ。後から正しいサイズが取れた時点で自動復旧する。

## 実例
- `vientiane-planning-map` — ブラウザプレビューツールでの検証中に地図が真っ黒になる現象に
  遭遇し特定。詳細は[`DECISIONS.md`#3](https://github.com/dwg7/vientiane-planning-map/blob/main/DECISIONS.md#3-地図が真っ黒になるバグmaplibreのコンテナサイズ誤測定)参照
- `maplibre-gl-atlas`(2026-09-08〜09、2026-10-02にzukaku経由で報告) — プレビューペイン
  検証の癖が他にも3つ: (1) `wait`を連続して呼ぶだけだと合成が止まりMapLibreの`idle`が
  進まない(数秒おきに`screenshot`を挟むと進む)。(2) 非表示ペインでは
  `getBoundingClientRect()`が0を返し、座標計算が汚染される。(3) 同一タブで使い捨ての
  `Map`を`.remove()`せず作り続けると、WebGLコンテキストが枯渇して`load`が発火しなく
  なる。いずれもコードのバグではなく**検証環境の癖**で、「固まった」と見えても原因は
  こちらだった(maplibre-gl-atlas HANDOVER.md、adr/0002追記)

# /patterns/maplibre-gl-js/fitbounds-padding-zoom-shift
- title: fitBoundsのpaddingでズームレベルシフトができる
- status: reported
- generality: 個別事情(オフスクリーンレンダリング用途)
- evidence: 寄稿
- renamed-from: `patterns/maplibre-gl-js-output-testing.md` の「fitBoundsのpaddingでズームレベルシフトができる」

## 状況
印刷物のように「後からズームインできない」出力先で、広い範囲を1ページに収めつつ、詳細な
ベクタタイル(建物形状・道路名ラベル等)を保ったまま表示したい場面。

## 問題
Webマップと違い、印刷は焼き付けた瞬間のズームレベル(=取得するベクタタイルのLOD)が永久に
そのまま。素直に`fitBounds`すると必然的に低いズームレベルのタイルが選ばれ、輪郭だけの
地図になってしまう。

## 解決
`fitBounds`/`fitBoundsOptions.padding`はコンテナのpxサイズに応じてズームレベルが決まる
性質を利用し、オフスクリーンで実際より大きいコンテナにレンダリング→スナップショットを
縮小する、という「ズームレベルシフト」(ブラウザのCtrl+-相当)ができる。取得するタイルの
ズームレベル自体を、最終的な物理サイズから独立して制御できるのがポイント。

## 実例
- `zukaku` — 複数セルを1ページに収める概要(索引)ページで採用。実際より`rows×cols`倍
  大きいオフスクリーンコンテナでレンダリングしてから縮小する
  ([ADR 0009](https://github.com/dwg7/zukaku/blob/main/adr/0009-overview-zoom-level-shift.md))

# /patterns/maplibre-gl-js/named-page-landscape-blank
- title: 名前付き`@page`(landscape)の要素高さが@page高さと一致すると、最後に空白ページが1枚増える。検証は「向き×最後のシート」で組む
- status: reported
- generality: 一般則(Chromiumのprint-to-PDF固有の挙動)
- evidence: 寄稿(zukaku)。cafebabeはコードの存在だけを確認(本文)
- renamed-from: `patterns/maplibre-gl-js-output-testing.md` の「名前付き`@page`(landscape)の要素高さが@page高さと一致すると、最後に空白ページが1枚増える。検証は「向き×最後のシート」で組む」

## 状況
CSSの名前付き`@page`でlandscapeを割り当てた要素を、ChromiumでPDFへ印刷する場面。

## 問題
landscapeの`@page`を割り当てた要素の高さが、その`@page`の宣言高さと**厳密一致**すると、
**最後のシートの後に空白ページが1枚増える**。portraitの同形ルールでは再現しない。

【誤診の経緯】最初は`break-after: page`が原因と考え`:last-child`で解除したが直らなかった。
最小HTMLを作って二分探索したところ、`break-after`を外しても再現し、高さを0.1mm減らしても
再現、1mm減らすと解消した——と、仮説が覆った。

さらに、この問題は「最後のシートがlandscape」という条件でしか起きず、検証がportraitしか
通っていなかったため、**すでに本番公開済みの経路でも見逃していた**。

## 解決
landscape要素の高さを`calc(210mm - 1mm)`のように、`@page`高さより僅かに小さくする(1mmは
標準の余白15mmに比べ知覚できない)。検証マトリクスには「向き(portrait/landscape)×最後の
シート」を入れる。

## 実例
- `maplibre-gl-atlas`(zukaku由来) — `src/strategy.ts`の`calc(${w}mm - 1mm)`(コメントに
  0.1mmでは再発・1mmで解消という二分探索の結果を記録、adr/0001追記・D13、
  2026-10-02。cafebabe側でコードの存在を確認)

# /patterns/maplibre-gl-js/instance-draw-gpu-time-scales-with-count
- title: 大量の点・楕円を instance で描くとき、フレーム時間は「個数」に比例する。頂点の工夫やプリミティブの変更では下がらない
- status: reported
- generality: 個別事情(dorayaki。計測は Apple M1/M4 のヘッドレス Brave のみ。実例1件、2026-12-22)
- evidence: 単一事例(dorayaki、2026-12-17〜22)。E074・E076 の表は cafebabe が原文で確認。Apple M4 のみの計測
- renamed-from: `patterns/maplibre-gl-js-rendering.md` の「大量の点・楕円を instance で描くとき、フレーム時間は「個数」に比例する。頂点の工夫やプリミティブの変更では下がらない」

## 状況
MapLibre GL JS v6 のカスタムレイヤーで、数百万個のサーフェル(楕円のスプラット)を instance 描画する場面
(`prerender`でパスを分け、`render`で最前面の深度を書いてテレインやほかのレイヤーとの前後を保つ)。

## 問題
描画が重いとき、画素数(フラグメント)、頂点処理、プリミティブ数のどれが効いているのかを推測で最適化しがち。

## 解決
タイマークエリでレイヤーの GPU 時間を測り、一度に一つだけ変える(dorayaki の E074〜E076)。結果:
- **個数が半分になると時間は約 0.49〜0.53 倍**(E074)。時間は個数にほぼ比例した。
- **画素数を4倍にしても、flat は 0〜1 ms、soft は 0〜2.4 ms、surface は 2〜5.6 ms しか増えない**(devicePixelRatio 2、E074)。
- 頂点処理の3種の削減は 0〜3%(E075)。
- **スプラットごとに1プリミティブ(三角形1枚・点スプライト)にすると、四角形の 2.4〜3.3 倍遅くなった**(E076)。
  推測を反証した例。何が効いているかは E076 でも説明しきれていない。
測定の前に、同じ条件で2回描いた差が0であることを確かめる([`maplibre-gl-js-output-testing.md`](maplibre-gl-js-output-testing.md)参照)。

## 実例
- `dwg7/dorayaki` — `EXPERIMENTS.md`の E074〜E076(2026-12-17、えしの報告。cafebabe は E074・E076 の表を原文で確認)。
  Apple M4 のみで、他のGPUでの傾向は未確認

# /patterns/maplibre-gl-js/internal-api-rename-silent-slowdown
- title: 版を上げたら、MapLibre の内部 API を読む検査が、エラーなく遅くなっていないか確かめる
- status: reported
- generality: 個別事情(snow-hokkaido。実例1件、2026-12-22)
- evidence: 単一事例(snow-hokkaido、PR #31)。cafebabe は差分と公開ページの版を確認
- renamed-from: `patterns/maplibre-gl-js-output-testing.md` の「版を上げたら、MapLibre の内部 API を読む検査が、エラーなく遅くなっていないか確かめる」

## 状況
地図の読み込み完了を待つために、`map.style.sourceCaches`や`_tiles`のような内部の構造を数える検査を持つ場面。

## 問題
MapLibre の内部の名前は、マイナー版の間でも変わる。5.6.0 → 5.24.2 で`sourceCaches`は`tileManagers`に、
タイル表は`_tiles`から`_inViewTiles._tiles`に変わった。古い名前を読む検査は、例外にならず「数が増えない」
ため、待ちが毎回上限(12秒)に当たるだけで、遅くなる形で壊れる。

## 解決
版を上げるPRで、検査の所要時間も見る。新旧どちらの名前も読む書き方にしておく
(`st.tileManagers || st.sourceCaches`、`c._tiles || (c._inViewTiles && c._inViewTiles._tiles)`)。

## 実例
- `snow-hokkaido` — 5.6.0 → 5.24.2・PMTiles 4.5.0 の更新(PR #31、2026-12-21マージ。cafebabe は差分と公開ページの版を確認。
  再生速度とコンソールにエラーが無いことは本人の報告)

# /patterns/maplibre-gl-js/measure-noise-floor-before-diff
- title: 描画の差を測る前に、同じ条件で2回描いた差(ノイズの床)を測る
- status: reported
- generality: 個別事情(dorayaki。実例1件、2026-12-22)
- evidence: 単一事例(dorayaki の scripts/render-views.mjs)。cafebabe はコードを確認
- renamed-from: `patterns/maplibre-gl-js-output-testing.md` の「描画の差を測る前に、同じ条件で2回描いた差(ノイズの床)を測る」

## 状況
描画の順序や設定を変えたとき、画面がどれだけ変わるかをピクセルで比べる場面。

## 問題
同じ順序で描き直しても、描画自体の揺らぎでピクセルが変わることがある。比べる前にその床を知らないと、
差が「変えたことの効果」か「ただの揺らぎ」か分からない。

## 解決
`sameOrder`(同じ順序で2回描いた差)と`reversed`(順序を逆にした差)を同時に出し、変化した画素の割合・
8レベルを超えた割合・最大差の3つで見る。

## 実例
- `dwg7/dorayaki` — `scripts/render-views.mjs`の`pageOrder`(E068)。cafebabe はコードを確認

# /patterns/maplibre-gl-js/v6-bundlerless-with-classic-openmct
- title: v6 をビルドなしで、通常のスクリプトの Open MCT と同じページで使う: 動的 import で読み、使う側で待つ
- status: reported
- generality: 個別事情(sas0。実例1件、2026-12-22)
- evidence: 単一事例(sas0 D87、2026-12-21)。cafebabe は公開ページの import・modulepreload・SRI を確認。実クリックは未検証
- renamed-from: `patterns/maplibre-gl-js-embedding.md` の「v6 をビルドなしで、通常のスクリプトの Open MCT と同じページで使う: 動的 import で読み、使う側で待つ」

## 状況
バンドラを使わず、Open MCT 4.x を通常の`<script>`で読むページに、ESM のみの MapLibre v6 を入れる場面
(v6 には UMD の`maplibre-gl.js`が無く、`.mjs`と`.css`だけ)。

## 問題
- `module`はクラシックスクリプトの**後**に実行される。Open MCT を起動する時点では`window.maplibregl`が無い。
- ESM の SRI は`import`自体には付けられない。

## 解決
- `window.READY = import('https://unpkg.com/maplibre-gl@6.23.0/dist/maplibre-gl.mjs').then(m => { window.maplibregl = m })`
  とし、地図を描く側の先頭で`await`する。import の Promise を reject させて失敗表示を出す(待ち続けない)。
- SRI は`<link rel="modulepreload" href="…" integrity="sha384-…" crossorigin>`に付ける。誤ったハッシュで実際に
  ブロックされ、地図だけが失敗表示になり、ほかの計器は動き続けた(sas0 の実測の報告)。
- 実クリックは検証できず、ハンドラを直接呼んだ。実測だが、実クリックの検証ではない、と本人が区別して書いている。

## 実例
- `sas0` — D87、コミット`ddfe865`(2026-12-21)。cafebabe は公開ページの`import()`・`modulepreload`・SRI を確認。
  描画・ホバー等が v5 と同じ結果だったことは本人の報告。関連: [`static-site-publishing.md`](static-site-publishing.md)・
  v6 を本流とする 2026-12-04 の記録
- `snow-hokkaido` — PR #34(2026-12-22 マージ)。同じ方式を、CDN のタグ全部(Open MCT の CSS・JS、MapLibre の CSS、
  PMTiles)に sha384 で適用し、ES モジュールには`modulepreload`+`integrity`を付けた。正しいハッシュで地図が出て
  (6.23.1)、わざと誤らせると`maplibre-gl.mjs`がブロックされ、地図だけが失敗表示になりほかは動くことを、本人が
  ローカルサーバで確認。実クリックの検証ではない点は sas0 と同じ(報告)

**SRI が覆わないもの(追記 2026-12-23。cafebabe が確認した事実と、推論を分ける)**
- **事実**: SRI は`modulepreload`したメインの`.mjs`にしか効かない。MapLibre が自分で取りに行くワーカー
  `maplibre-gl-worker.mjs`は覆われない(6.23.0 は 506,608 B、6.23.1 は 506,836 B。cafebabe が実測)。
  Open MCT が CSS の`url()`で読む`.woff`、2本目のスタイルシート(`espressoTheme.css`)も覆われない。
- **推論**: CDN が改ざんされた場合、ワーカーは検査なしで実行される。メインだけ固定しても、ワーカーの側で
  同じ危険が残る。
- **覆うには**: MapLibre を自分のオリジンから配り、`setWorkerUrl`で指す(次の節)。これは別の決定で、配信物の
  更新手順(版を上げるたびにハッシュを取り直す)も増える。
- 自分のオリジンからすべてを配る構成(例: yotei)には、この穴がない。

# /patterns/maplibre-gl-js/swap-bundled-library-compare-camera-and-pixels
- title: 同梱ライブラリを差し替えたら、差し替え前後のカメラ値と抜き出した画素を比べる
- status: reported
- generality: 個別事情(AX。報告のみ、実例1件、2026-12-23)
- evidence: 単一事例(AX、PRIVATE。本人の報告のみ、cafebabe は未確認。2026-12-23)
- renamed-from: `patterns/maplibre-gl-js-output-testing.md` の「同梱ライブラリを差し替えたら、差し替え前後のカメラ値と抜き出した画素を比べる」

## 状況
地図ライブラリ(MapLibre 等)を、リポジトリに同梱した版から別の版に差し替える場面。

## 問題
差し替えで、カメラの挙動や描画が変わったかどうかを、目視だけでは確かめにくい。

## 解決
同じ操作の前後で、カメラの値(中心・ズーム・方位・傾き等)と、画面から抜き出した画素を記録して比べる。
差があれば、どちらの面で出たかが分かる。

## 実例
- `AX`(`hfu/ax`、PRIVATE) — 本人の報告(2026-12-23)。cafebabe は本人の文面をそのまま登録したもので、確認していない。

# /patterns/maplibre-gl-js/hidden-page-render-stall-use-sync-redraw
- title: 画面が隠れていると描画が止まる・絞られる。コマの書き出しは `map.redraw()` で同期的に描く
- status: reported
- generality: 個別事情(AX。報告のみ、実例1件、2026-12-23)
- evidence: 単一事例(AX、PRIVATE。本人の報告のみ、cafebabe は未確認。2026-12-23)
- renamed-from: `patterns/maplibre-gl-js-output-testing.md` の「画面が隠れていると描画が止まる・絞られる。コマの書き出しは `map.redraw()` で同期的に描く」

## 状況
地図を1コマずつ画像に書き出して映像にする場面(ブラウザのタブや画面が隠れていることがある)。

## 問題
ブラウザは、隠れた画面の描画を止めたり、頻度を絞ったりする。書き出しがアニメーションフレームに頼ると、
コマが欠けたり遅れたりする。

## 解決
`map.redraw()` で、その場で同期的に描き、描いた直後に画素を取り出す。AX は、この方法が確実だったと報告している。

## 実例
- `AX`(`hfu/ax`、PRIVATE) — 本人の報告(2026-12-23)。cafebabe は確認していない。関連: 同ファイルの
  オフスクリーン描画のパターン。

# /patterns/maplibre-gl-js/ground-level-camera-pushed-back-raise-maxzoom
- title: 地上の目線のカメラが後ろへ押し出されるときは、`maxZoom` の既定値(22)を上げる
- status: reported
- generality: 個別事情(AX。報告のみ、実例1件、2026-12-23)
- evidence: 単一事例(AX、PRIVATE。本人の報告のみ、cafebabe は未確認。2026-12-23)
- renamed-from: `patterns/maplibre-gl-js-rendering.md` の「地上の目線のカメラが後ろへ押し出されるときは、`maxZoom` の既定値(22)を上げる」

## 状況
地上に近い視点(目線の高さ)にカメラを置く、MapLibre の3D表現の場面。

## 問題
`maxZoom` の既定値は22で、地上の目線のカメラが、必要なズームに届かず、後ろへ押し出されることがある。

## 解決
`maxZoom` を24に上げる。AX は、これで直ったと報告している。

## 実例
- `AX`(`hfu/ax`、PRIVATE) — 本人の報告(2026-12-23)。cafebabe は確認していない(既定値22・上げた値24は
  本人の記述)。

# /system-record/history/preamble-rendering
- title: MapLibre GL JS: レンダリング・スタイル設計
- status: reported
- evidence: 旧構造のファイルの冒頭の文(cafebabe自身の記録)。経緯として残す。今の案内は /system-record/instance と /system-record/reading-map
- renamed-from: `patterns/maplibre-gl-js-rendering.md` の冒頭

`patterns/maplibre-gl-js.md`(2026-09-02、8プロジェクト調査+vientiane-planning-mapの知見)が
425行・21パターンまで肥大化したため、2026-09-04にテーマ別4ファイルへ分割した1つ。
バージョン選定・投影・terrain/hillshade・スタイル定義変換など、レンダリング結果そのものに
関わる知見を収録する。データ配信は[`maplibre-gl-js-data-serving.md`](maplibre-gl-js-data-serving.md)、
出力・自動化検証は[`maplibre-gl-js-output-testing.md`](maplibre-gl-js-output-testing.md)、
埋め込み・UIは[`maplibre-gl-js-embedding.md`](maplibre-gl-js-embedding.md)を参照。

# /system-record/history/preamble-data-serving
- title: MapLibre GL JS: データ配信・スタイル取得
- status: reported
- evidence: 旧構造のファイルの冒頭の文(cafebabe自身の記録)。経緯として残す。今の案内は /system-record/instance と /system-record/reading-map
- renamed-from: `patterns/maplibre-gl-js-data-serving.md` の冒頭

`patterns/maplibre-gl-js.md`(2026-09-02初出)の分割(2026-09-04)の1つ。上流タイルサーバー
とのやり取り、CORS、attribution、大容量データ配信など、データの取得・配信に関わる知見を収録。
レンダリング・スタイル設計は[`maplibre-gl-js-rendering.md`](maplibre-gl-js-rendering.md)、
出力・自動化検証は[`maplibre-gl-js-output-testing.md`](maplibre-gl-js-output-testing.md)、
埋め込み・UIは[`maplibre-gl-js-embedding.md`](maplibre-gl-js-embedding.md)を参照。

# /system-record/history/preamble-embedding
- title: MapLibre GL JS: 埋め込み・UI
- status: reported
- evidence: 旧構造のファイルの冒頭の文(cafebabe自身の記録)。経緯として残す。今の案内は /system-record/instance と /system-record/reading-map
- renamed-from: `patterns/maplibre-gl-js-embedding.md` の冒頭

`patterns/maplibre-gl-js.md`(2026-09-02初出)の分割(2026-09-04)の1つ。他アプリへの埋め込み、
UIコンポーネント設計、状態同期など、ホスト環境とのつなぎ込みに関する知見を収録。
レンダリング・スタイル設計は[`maplibre-gl-js-rendering.md`](maplibre-gl-js-rendering.md)、
データ配信は[`maplibre-gl-js-data-serving.md`](maplibre-gl-js-data-serving.md)、出力・自動化
検証は[`maplibre-gl-js-output-testing.md`](maplibre-gl-js-output-testing.md)を参照。

# /system-record/history/preamble-output-testing
- title: MapLibre GL JS: 出力・自動化検証
- status: reported
- evidence: 旧構造のファイルの冒頭の文(cafebabe自身の記録)。経緯として残す。今の案内は /system-record/instance と /system-record/reading-map
- renamed-from: `patterns/maplibre-gl-js-output-testing.md` の冒頭

`patterns/maplibre-gl-js.md`(2026-09-02初出)の分割(2026-09-04)の1つ。PDF化・画像化、
ヘッドレス/自動化ツール上での検証、オフスクリーンレンダリングなど、「見えているものを
別の形で取り出す」際の落とし穴を収録。レンダリング・スタイル設計は
[`maplibre-gl-js-rendering.md`](maplibre-gl-js-rendering.md)、データ配信は
[`maplibre-gl-js-data-serving.md`](maplibre-gl-js-data-serving.md)、埋め込み・UIは
[`maplibre-gl-js-embedding.md`](maplibre-gl-js-embedding.md)を参照。

# /acceptance-tests/t02-maplibre-6-static-site
- origin: actual(hfu、2026-11-13)
- kind: in-scope
- query: MapLibre GL JS 6 を使った静的サイトを作る。バンドラは必要か。Web Worker の URL を正しく解決させるにはどうするか。失敗するとどう見えるか。
- expected: ①v6 は ESM 専用(UMD なし)。②ワーカー URL は `import.meta.url` から組み立てられ、バンドルすると 404。③`setWorkerUrl`。
  ④沈黙する失敗(ラスタは出る、ベクタと GeoJSON は出ない、`error` なし)。⑤6.13.0 以降はワーカーが自己完結(6.12.x 以前は shared が要る)
- requires: /patterns/maplibre-gl-js/version-by-bundler, /patterns/maplibre-gl-js/v6-worker-url
- result: untested(この木では)。旧構造での基準線は pass(開いたファイル 5)
- 実行者: 基準線は、cafebabe が起こした別のエージェント(2026-11-13)。採点は cafebabe

# /inventory/volatile
- status: volatile
- freshness: `volatile` のオブジェクトや、版に依存する記述を足したら、ここに 1 行足す。最終更新 2026-11-27
- このテーマに status が `volatile` のオブジェクトは無い。版に依存する記述を含むもの(`- freshness:` あり):
  `/patterns/maplibre-gl-js/version-by-bundler`、`/patterns/maplibre-gl-js/v6-worker-url`、`/patterns/maplibre-gl-js/zoom-levels-to-overscale-v6`

# /inventory/mixed-status
- status: open
- 1 つの状態の語で表せないもの(J1。網羅ではない): `/patterns/maplibre-gl-js/v6-worker-url`(中心は doverture の報告、追記に
  dorayaki・cvalda の報告と、cafebabe が確かめた事柄が日付つきで混ざる)

# /open-questions/unreproduced-reports
- status: open
- 再現されていない報告: `/patterns/maplibre-gl-js/vector-tile-size-under-512-hang`(zukaku)、`/patterns/maplibre-gl-js/raster-resampling-nearest-black`
  (snow-hokkaido)。未確定: `/patterns/maplibre-gl-js/overture-buildings-tile-duplicates`(cvalda)
