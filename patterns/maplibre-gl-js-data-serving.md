# MapLibre GL JS: データ配信・スタイル取得

`patterns/maplibre-gl-js.md`(2026-09-02初出)の分割(2026-09-04)の1つ。上流タイルサーバー
とのやり取り、CORS、attribution、大容量データ配信など、データの取得・配信に関わる知見を収録。
レンダリング・スタイル設計は[`maplibre-gl-js-rendering.md`](maplibre-gl-js-rendering.md)、
出力・自動化検証は[`maplibre-gl-js-output-testing.md`](maplibre-gl-js-output-testing.md)、
埋め込み・UIは[`maplibre-gl-js-embedding.md`](maplibre-gl-js-embedding.md)を参照。

---

## ランタイムハイドレーション: 静的style.jsonを持たない

**タグ**: 一般則

**状況(Context)**
上流(タイルサーバー)のスタイルを、ローカルにコピーして使うか、都度取得するか。

**問題/対立する力(Problem / Forces)**
静的コピーを持つと、上流のスタイル変更のたびにバックポート作業が発生し、ズレが生まれる。

**解決(Solution)**
ページ読込時に上流(`stars.optgeo.org`)のスタイルJSONを直接fetchし、`style.sources`/
`style.layers.push()`でその場に独自レイヤーを追加・差し替える。`Promise.allSettled` +
`AbortController`でフォールバックを用意する。

**実例(Known uses)**
- `sas0` — 状況図インスツルメントで採用
- `kitavolca` — `hfu/stars`の設定を手動でバックポートし続けるのをやめ、ページ読込時に
  上流JSONを直接fetchしてid一致でレイヤー定義を差し替える方式に切り替え
  ([コミット2dc4523](https://github.com/hfu/kitavolca/commit/2dc4523)、`docs/app.js`)。
  他リポジトリの正本を消費するだけの立場のプロジェクトなら汎用的に使える

---

## CORS: Originを反射する実装に注意

**タグ**: 個別事情(`stars.optgeo.org`利用者)

**状況(Context)**
`stars.optgeo.org`(Martin)のタイル・スタイル・TileJSONをfetchする場面。

**問題/対立する力(Problem / Forces)**
CORSはワイルドカードではなく、リクエストのOriginヘッダーを反射する実装になっている。
`credentials: include`のような使い方をする場合、挙動が単純なワイルドカードとは異なる。

**解決(Solution)**
`credentials`オプションを使う前に、実際のレスポンスヘッダーを確認する。検証には
`curl -I`だけでなく`-H "Origin: https://example.com"`を明示的に付ける必要がある——
Originヘッダーの反射実装は、Originヘッダーなしのリクエストでは`Access-Control-Allow-Origin`
自体が一切返らず、「CORS未対応」に見えてしまう。

**実例(Known uses)**
- `stars-fd`(提供側として把握。`curl -I`だけでは正しい挙動が見えず、Originヘッダーを
  付けて初めて判明した経緯あり)

---

## attributionはTileJSONに埋め込むだけで自動表示される

**タグ**: 一般則

**状況(Context)**
地図隅への帰属表示(attribution)を実装する場面。

**解決(Solution)**
TileJSON自体に`attribution`フィールドを埋め込んでおけば、style.json側で明示指定しなくても
MapLibre GL JSが自動的に表示する。実装コストがゼロになる。

**実例(Known uses)**
- `stars-fd`(提供側として把握)

---

## tileSizeは明示する(512px vs 256px の混在)

**タグ**: 一般則

**状況(Context)**
512px(retina)前提のスタイルと、GSI地理院タイルのような256px前提のスタイルが混在する場面。

**問題/対立する力(Problem / Forces)**
`tileSize`をstyle.json側で明示しないと、サーバーサイドレンダリング(PDF生成等)のような
ツール連携で崩れることがある。

**実例(Known uses)**
- `zukaku`(Field Papersで実際に踏んだ)

---

## 大容量データはPMTiles + Martinのpmtiles.sourcesで

**タグ**: 一般則

**解決(Solution)**
リモートファイルへのrangeリクエストを使い、自前コピーを持たずに配信できる。

**実例(Known uses)**
- `height-coverage`

---

## ベクタソースに`tileSize`<512を指定すると無言でハングする(v6.6、zukakuの実験)。タイル枚数は`page.on('request')`で数える

**タグ**: 一般則(zukakuの実験による。未コミット・cafebabe側では未再現)

**状況(Context)**
ベクタソースで、より深いズームのタイルを取りたい(`tileSize`を小さくして実効ズームを
上げる)と考える場面。あるいは、取得したタイル枚数を計測したい場面。

**問題/対立する力(Problem / Forces)**
- maplibre-gl 6.6では、ベクタソースに`tileSize`<512(256/128)を指定すると、スタイル
  適用が始まらず**無言でハング**する(512は正常)。「ベクタでも`tileSize`で深いズームの
  タイルを取れる」という仮説は覆った
- タイル取得はWeb Worker内で行われるため、メインスレッドの
  `performance.getEntriesByType('resource')`には出ない

**解決(Solution)**
ベクタでは`tileSize`を512のままにする。タイル枚数を数えるなら、Playwrightの
`page.on('request')`を使う。

**実例(Known uses)**
- `zukaku` — 2026-10-02の実験(未コミット)。出所はzukakuの報告のみで、cafebabe側では
  再現していない

---

## Overture buildingsのPMTiles(stars配信)を、タイル単位で集計するときの注意(未確定)

**タグ**: 個別事情(cvalda。実測は1か所で、原因の切り分けは未了)

**状況(Context)**
`stars.optgeo.org/overture_buildings`(MVT、maxzoom 14、レイヤ`building`)のタイルを、ブラウザ上で
読み込んで、建物の面積などを集計する場面。

**問題/対立する力(Problem / Forces)**
cvalda(2026-11-21の報告、実測は隣接2タイル×2か所)によると、z14のタイルでは、extentの外に頂点を持つ
地物が約10%あり(タイルにbufferがある)、**同じidの建物が隣接する2タイルの両方に約185〜226件重複**して現れた。
z15のタイルは404。**タイルごとに数えると二重に数える**可能性がある。切断された図形なのか、全体の図形が
両方に入っているのかは、未測定。

**解決(Solution)**
未確定。集計の前に、idで重複を除くか、タイルの境界の内側だけを数えるかを決める。決める前に、実タイルで
重複の中身(切断か全体か)を確かめる。cafebabeは、この実測を再現していない。

**実例(Known uses)**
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

---

## MLTのPMTilesをMartinで配るときは、PMTilesの圧縮を「なし」にする。複合ソースはMLTを再符号化しない

**タグ**: 個別事情(stars。Martin 1.14.0での観察)

**状況(Context)**
MLT(MapLibre Tile、`application/vnd.maplibre-tile`、PMTilesのtile type 6)のPMTilesを、Martinで配信する場面。

**問題/対立する力(Problem / Forces)**
- PMTilesのタイルを gzip・brotli・zstd で圧縮すると、Martin 1.14.0 は MLT を読めない(「not yet supported」)。
- 複数の地域ファイルを1つのスタイルで使うために、Martinの複合ソース(パスにIDをカンマでつなぐ)を使うと、
  タイルが作り直されるのか、TileJSONがどう見えるのかが分からない。

**解決(Solution)**
- MLTのPMTilesは、タイルの圧縮を「なし」で作る(内部のディレクトリは gzip でよい)。
- 複合ソースは、重ならない地域どうしならMLTでも使える。タイルはバイト単位で同じまま返り、content type も
  `application/vnd.maplibre-tile` のまま。ただし複合ソースのTileJSONの`vector_layers`は、ソースの数だけ同じレイヤ名が
  重複して並ぶ(描画には影響しないが、レイヤ数を数えるときに注意)。

**実例(Known uses)**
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

## Martinの配信の細かな挙動(1.14、stars の観察)。スタイルは再直列化され、欠けたタイルは範囲内で204

**タグ**: 個別事情(stars。Martin 1.14.0での観察)

**状況(Context)**
Martinで配るスタイル・TileJSON・タイルを、元のファイルや期待と照らして確かめる場面(配信の検査、キャッシュ、
クライアントのエラー処理)。

**問題/対立する力(Problem / Forces)**
- 配信されたスタイルを、元のファイルとバイト単位で比べると、一致しない。
- TileJSONの`tiles`の雛形に、何が入るかが分からないと、キャッシュを避けるクエリの扱いを誤る。
- タイルが無いときの応答が、場所によって違う。

**解決(Solution)**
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

**実例(Known uses)**
- `stars` — 上のすべて。2026-11-29時点で、`/catalog`にソース52・スタイル10・スプライト4。starsの報告
  (cross-session、2026-11-29)。cafebabeは確かめていない
