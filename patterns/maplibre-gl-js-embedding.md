# MapLibre GL JS: 埋め込み・UI

`patterns/maplibre-gl-js.md`(2026-09-02初出)の分割(2026-09-04)の1つ。他アプリへの埋め込み、
UIコンポーネント設計、状態同期など、ホスト環境とのつなぎ込みに関する知見を収録。
レンダリング・スタイル設計は[`maplibre-gl-js-rendering.md`](maplibre-gl-js-rendering.md)、
データ配信は[`maplibre-gl-js-data-serving.md`](maplibre-gl-js-data-serving.md)、出力・自動化
検証は[`maplibre-gl-js-output-testing.md`](maplibre-gl-js-output-testing.md)を参照。

---

## 左上パネルは折りたたみ可能にする

**タグ**: 一般則(UI)

**解決(Solution)**
`data-collapsed`属性 + トグルボタンで最小化可能にする。

**実例(Known uses)**
- `kitavolca` — 実装済み

---

## ホバー情報は固定ドッキングパネルで表示する

**タグ**: 一般則(UI)

**問題/対立する力(Problem / Forces)**
複数レイヤーが重なる箇所で、フローティングツールチップだと情報が読みにくい。

**解決(Solution)**
`queryRenderedFeatures(event.point, { layers: [...優先順位付き配列...] })`で、1つの
固定ドッキングパネルに情報を出す。

**実例(Known uses)**
- `sas0`

関連: 下記「中心固定型の放射状コントロール/インジケーター」——同じ根本問題(地点に紐づく
多値情報の提示)への別解(固定ドッキングパネル vs 放射状リング)。

---

## 中心固定型の放射状コントロール/インジケーター

**タグ**: 一般則

**状況(Context)**
MapLibre GL JSの地図上で、ある一点(クリック地点、またはサンプリング中の地点)に紐づく
複数の値やアクションを同時に提示したい場面。ポップアップやドロップダウンでは足りない
事情がある——提示したい項目が方位・順位など空間的/序列的な意味を持ち、リスト化すると
その意味が失われる。3プロジェクト(vientiane-planning-map、height-coverage、ferspas57)が
この構成に行き着いた(うち1つは移植——実例欄参照)。上記「ホバー情報は固定ドッキングパネルで
表示する」(sas0)と同じ根本問題(地点に紐づく多値情報の提示)への、別解にあたる。

**問題/対立する力(Problem / Forces)**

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

**解決(Solution)**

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

**実例(Known uses)**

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

---

## hash:"map" で名前空間化する

**タグ**: 一般則(**推奨**、hfuさん承認、2026-09-03、claude-mct実施のD6サーベイより)

**状況(Context)**
`hash: true`でURLに地図状態を保持したいが、アプリ独自の状態(パネル開閉等)もURLハッシュに
持たせたい場面。

**問題/対立する力(Problem / Forces)**
`hash: true`だと、URLハッシュがアプリ独自の状態と衝突しうる。

**解決(Solution)**
`hash: "map"`にすると、URLハッシュが`#map=z/lat/lng/bearing/pitch`と名前空間化され、
MapLibreの`Hash`クラスは自分のキー以外に手を出さなくなる。アプリ独自の状態を同じhashに
同居させられる。

**実例(Known uses)**
- `zukaku`、`height-coverage`

---

## UIトグルの初期状態を決め打ちせず、実際のmap状態にイベントで同期する

**タグ**: 一般則(UI)

**状況(Context)**
terrain有効/無効の切り替えチェックボックスのように、map側の状態とUI表示を一致させたい
コントロールを実装する場面。

**問題/対立する力(Problem / Forces)**
HTML側の`checked`属性とJS側のデフォルト値を二箇所で管理すると、どちらかを変更し忘れた
ときに状態がずれる。TerrainControlのような組み込みボタンからmap状態が変わった場合、
チェックボックス側だけ追従できず食い違うこともある。

**解決(Solution)**
HTML側に`checked`属性を書かず、style.json側で宣言した状態を正とする。
`map.on('terrain', () => { checkbox.checked = !!map.getTerrain(); })`のように、map自身の
状態変化イベントを購読してUIを同期させる。デフォルト値の二重管理が構造的に発生しない。

**実例(Known uses)**
- `kitavolca` — terrainチェックボックスで採用。TerrainControlボタン経由の操作でも同じ
  イベント経由でチェックボックスが追従する(2026-09-04、terrain/hillshadeヒアリングより)

---

## map.remove()を確実に呼ぶ(埋め込み先がビューを再構築する場合)

**タグ**: 一般則

**状況(Context)**
Open MCTのような、ビューを破棄・再構築するホスト環境にMapLibreを埋め込む場面。

**問題/対立する力(Problem / Forces)**
teardown処理が無いと、インスタンスを作り直すたびにWebGLコンテキストがリークする。

**解決(Solution)**
埋め込み先のview destroy時に`map.remove()`を確実に呼ぶ。

**実例(Known uses)**
- `sas0`(Open MCTインスツルメントとして埋め込み)

---

## iframe埋め込みよりネイティブ埋め込みを検討する

**タグ**: 個別事情(埋め込み型ダッシュボード)

**問題/対立する力(Problem / Forces)**
iframeでの埋め込みは、sandbox属性(`allow-same-origin`等)まわりの問題に繰り返し遭遇する。

**解決(Solution)**
ネイティブなインスツルメント/コンポーネントとして直接埋め込む形に切り替える。

**実例(Known uses)**
- `sas0` — 過去にiframe方式を試し、放棄してネイティブ埋め込みに移行

---

## v6 をビルドなしで、通常のスクリプトの Open MCT と同じページで使う: 動的 import で読み、使う側で待つ

**タグ**: 個別事情(sas0。実例1件、2026-12-22)

**状況(Context)**
バンドラを使わず、Open MCT 4.x を通常の`<script>`で読むページに、ESM のみの MapLibre v6 を入れる場面
(v6 には UMD の`maplibre-gl.js`が無く、`.mjs`と`.css`だけ)。

**問題/対立する力(Problem / Forces)**
- `module`はクラシックスクリプトの**後**に実行される。Open MCT を起動する時点では`window.maplibregl`が無い。
- ESM の SRI は`import`自体には付けられない。

**解決(Solution)**
- `window.READY = import('https://unpkg.com/maplibre-gl@6.23.0/dist/maplibre-gl.mjs').then(m => { window.maplibregl = m })`
  とし、地図を描く側の先頭で`await`する。import の Promise を reject させて失敗表示を出す(待ち続けない)。
- SRI は`<link rel="modulepreload" href="…" integrity="sha384-…" crossorigin>`に付ける。誤ったハッシュで実際に
  ブロックされ、地図だけが失敗表示になり、ほかの計器は動き続けた(sas0 の実測の報告)。
- 実クリックは検証できず、ハンドラを直接呼んだ。実測だが、実クリックの検証ではない、と本人が区別して書いている。

**実例(Known uses)**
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

## MapLibre GL JS v6 をバンドラで取り込むなら`setWorkerUrl`を明示する

**タグ**: 一般則

**状況(Context)**
MapLibre GL JS v6 を Vite 等のバンドラでアプリに取り込み、ビルドした静的ファイルを配信する場面。

**問題/対立する力(Problem / Forces)**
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

**解決(Solution)**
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

**実例(Known uses)**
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
