# 前線: EqualTiles / equat(三層の台帳)

作成 2026-12-22(D21)。cafebabe の台帳で、各プロジェクトの一次情報源の代わりではない。
**確認済み**=cafebabe が一次情報で確かめた。**報告**=担当セッションの申告で未確認。境界は動くので、
所有者と日付を残す。

## 三層

| 層 | 対象 | 所有・出所 |
|---|---|---|
| 外部技術 | HEALPix、PMTiles v3、MLT、MapLibre GL JS(v6 が本流)、Martin、Source Cooperative、Hugging Face/R2、OSM・Overture・国土地理院のデータ | 外部 |
| 外部だが前線(同盟) | EqualTiles SPEC(`kenjiyoshidahome2026-bit/equaltiles`)、ortho-earth(同 org。WebGPU 地球儀) | Kenji Yoshida 氏 |
| 自分の基礎技術 | equat(`hfu/equat`)、bvmapet(ベイカー)、michiyuki(`dwg7/michiyuki`)、stars/Martin、yozora スキーマ、cafebabe のパターン | hfu・dwg7 |
| 自分の主題データ | mix(`dwg7/mix`)、dorayaki(`dwg7/dorayaki`。長崎 約107 GB)、ax(PRIVATE)、snow-hokkaido、cvalda ほか | dwg7・hfu |

プラグイン`yuiseki/maplibre-gl-equaltiles`は外部(yuiseki 氏)。equat と mix は`f78f77f`(MIT)を複製して
使う。PR #8(MIT→CC0)は、dwg7 org への移管の前提として 2026-12-22 02:21 UTC に**マージ済み**(2026-12-23 に`gh`で確認。
移管そのものの有無は未確認)。

**訂正(2026-12-27)**: 上の「外部(yuiseki 氏)」は古い。プラグインは 2026-12-24 に `dwg7/maplibre-gl-equaltiles` へ
移管され(dwg7/cafebabe#4 の指摘)、ライセンスは Unlicense(12-27 に`gh`で確認)。デモは
https://dwg7.unopengis.org/maplibre-gl-equaltiles/ (同日に 200 を確認)。equat と mix の複製が更新されたかは未確認。

## 追従する3つの上流(2026-12-22 時点)

- **SPEC**: `e20f792`(12-20)で**正積緯度(authalic)が定義**。`index.json`の`lat`("authalic"|"geodetic"、
  無ければ geodetic)と`ellipsoid`(WGS84 既定、GRS80)。12-21 に月は`"ellipsoid": "MOON"`(半径1737.4 km の
  球)。DATA.md: 公開バンドルはすべて WGS84・authalic、12-20 前の geodetic は撤回、混在不可。§5(Vector)は
  建物を切らず、代表点(面積重心)を含むタイルに丸ごと属させる。はみ出しの上限は SPEC に無い。確認済み(SPEC 読了、前回の窓)。
- **プラグイン**: `f78f77f`(12-20)が`lat`/`ellipsoid`を読む。未解決 issue: #5 つないだ線が逆向きになりうる、
  #6 ID なしの地物がプロパティ一致で統合される、#7 メルカトルのタイル構築が約6倍遅い。読み込む余白は
  タイルあたり約6%(equat の報告、未計測)。
- **ortho-earth**: SPEC の先を走る(月・火星・水星・金星の楕円体、12-21 のコミット)。参照実装の
  `lib/healpix.ts`は geodetic のまま。正積の実装は ortho-earth の`packages/ortho-core/src/healpix.ts`と`ellipsoid.ts`。

## 前線の摩擦と、すでに起きたこと

- **`lat` と `latitude` のキー取り違え**(最大約14 km のずれ)を、mix・dorayaki・equat が独立に踏んだ。
  dorayaki の長崎カタログは両方を持つ。NYC は geodetic バンドルで、どちらも無い(確認済み)。
  mix は`tools/add_latitude_field.py`・`check_base_map_latitude.mjs`で防ぐ(確認済み)。
- **建物の切り方**: equat は切らない(hfu/equat#7)。mix の bvmapet は、hfu/bvmapet#2 と mix#103 で
  丸ごとモードと断片の結合を足した(報告、12-21)。
- **Kenji 氏への3つの未調整の下書き**: equat の`documents/notes/proposal-to-kenji.md`(未送信、SPEC 変更前に作成)、
  dorayaki の`kind: "surfels"`の issue(12-22 予定、hfuさんの了承待ち)、mix の`levels.step: 2`
  (SPEC に無い。プラグインでの動作は未確認)。送る前に一本化するのが望ましい(cafebabe の提案)。
- 重複する実装: 正積変換(dorayaki、mix=二分法、ortho-earth=ニュートン法)と、ベクタ→EqualTiles の焼き込み
  (mix・equat)。統合は不要という見立て(12-20、hfuさんは当面現状維持)。共通の緯度の適合性テストは未決の提案。

## 次に見るもの

- プラグインの dwg7 への移管(PR #8 のマージは済み)。
- **`.equat`はベクタだけではない**: `dwg7/yotei`は標高(raster-dem)を hpxd の`.equat`にして Source Cooperative に置く
  (3ファイルの SHA-256 が README と一致、確認済み)。
- SPEC の建物のはみ出しの上限、`kind`/`levels.step`の扱い。
- Kenji 氏への連絡の一本化(hfuさんの決心待ち)。

## 追記 2026-12-24(上の 2026-12-22 の記述より新しい)

### 上流(確認済み: GitHub のコミットの題と本文)
- SPEC: `7d22130`(12-23)で`kind`の一覧(`surfels`を含む)と、知らない`kind`は読み飛ばすことを明記。`5a8ebc6`(12-24)で、
  大きい面の細かい order を分割して置ける(catalog parts)ようになった(題から。本文の差分は未読)。
- 上の「Kenji 氏への3つの下書き」のうち、dorayaki の`surfels`は issue #5 で送られ、回答を得た。Kenji 氏は
  `"encoding": "surfel-block-v6"`の追加を求めている。公開中の3つの`index.json`には、まだ無い(確認済み)。

### equat / mix
- equat は #14〜#18 をマージ(確認済み)。分割 bake(`--max-z`・`--split-order`・`--chunk-tiles`/`--chunk-bytes`)、
  MultiPolygon の外周が穴になる不具合の修正(#16)、全国 bake の条件(#17、equat の D17)。
- #17 の本文によると、分割を変えると一部のタイルは今も変わる(同じ属性のポリゴンの結合。札幌では`AdmArea`のみ)。
- **mix の報告(cafebabe は未再現)**: `6269e01`で北海道(order 1〜14、A、GRS80)を分割を変えて2回焼き、両方とも
  `bake-verify` 全 PASS、835,767 タイル、約3.92 GB、接合の失敗 0(前は163)。2回の間で 1,995 タイルが異なる
  (前は 214,978)。内訳は主に`AdmArea`(既知)と`WA`。`WA`は、接合した面をセルに切る段階が原因と equat が見ており、
  修正は試作の段階。全国の bake と公開は未実施で、下書きは slate の`mix-out`にある。

### dorayaki / yotei
- dorayaki: 面座標を直した NYC と Sasebo の`.equat`の作り直し(PR #213)は手元のみで、公開物は未差し替え(PR の記述)。
  公開中の NYC は geodetic で`lat`が無いまま(確認済み、12-24 18時台)。
- yotei: 渡島を加えた4地区のアップロードが hfuさんの操作待ちで、公開済みの3ファイルも作り直したものに差し替わる予定
  (yotei の報告)。上の「SHA-256 が一致」は、差し替え前の3ファイルについての確認。


## 2026-12-25: SPEC は authalic のみになった

equat の共有を受け、一次情報で確かめた(2026-12-25 夜)。

- **SPEC**(kenjiyoshidahome2026-bit/equaltiles、`e67760c` の時点の`SPEC.md`): `lat`は常に`"authalic"`。
  `lat`の無いカタログと`"geodetic"`のカタログは EqualTiles の束ではない。地球では最大約14 km ずれる。
- **equat**: [hfu/equat#35](https://github.com/hfu/equat/pull/35) をマージ(`4049171`)して追従。
- **公開データ**: `foil4gr1/equat/sapporo/` の一覧に geodetic の束は無く、authalic の2ファイルがある。
- **確かめていないこと**: HPXD(標高形式)と trees 層の追加の中身。公開中の各束の`lat`(上の 12-24 の記録にある
  NYC の geodetic の束が、dorayaki#219 の後にどうなったかを含む)。

## 2026-12-25(決定): geodetic(G)の束を無くす

hfuさんの決定(equat のセッションでの決定を equat が伝え、cafebabe のセッションで「1 は間違いない」と確認)。

- **方針**: EqualTiles の SPEC.md に忠実に従い、`lat`は authalic だけ。G の束は、`.equat` も以前の12ファイル形式も
  削除の対象(stars にあるものを含みうる)。
- **順序**: ① 代わりの authalic(A)版があるかを中身で確かめ、無ければ先に作る → ② `equat check`に合格したら
  hfuさんの確認を得て公開 → ③ 読み元(カード・リンク・切り替え・デモ・サイト)を A に差し替える → ④ 公開サイトで
  成功を確かめる → ⑤ G の写しを取ってから消す。利用者から見てリンク切れにしない。
- **新しい生産**: なるべく [cosmotiler](https://github.com/yuiseki/cosmotiler)、難しければ`equat bake`。どちらも
  公開前に`equat check`の合格が必須。目安は、OSM・GeoJSON・GeoTIFF からは cosmotiler、Web Mercator の
  ベクタタイルからは`equat bake`。
- **記録**: 各プロジェクトは、消した G に対して作るべき A を自分の記録に書く。lat の無い`index.json`は
  geodetic と読む。
- **削除の承認**: この決定は個々の削除の承認ではない。対象の一覧を hfuさんに示し、確認を得て行う。
- **状況(equat の報告、cafebabe は未確認)**: Source Cooperative の G 18件のうち8件は削除済み、10件は mix の
  公開待ち。A が無いのは bvmapet(stars の北海道と昭和基地)だけで、担当セッションは未定。
