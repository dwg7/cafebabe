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
