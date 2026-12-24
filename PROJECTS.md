# dwg7 プロジェクト一覧

各プロジェクトへの**永続的な参照先**。エージェント(セッション)は任務が終わればアーカイブ
されて消えるが、リポジトリは残る。ここにあるのはリポジトリへのリンクであり、担当セッション名
ではない(現在どのセッションがどのプロジェクトを担当しているかは`CLAUDE.md`の「既知のピア」
を参照——ただしそちらはcross-session連携用の一時的な情報で、セッションが入れ替われば古くなる)。

プロジェクト固有すぎて`patterns/`に一般化されない知見(特定のハードウェア・データ・技術選定に
強く依存するもの)は、各リポジトリの`CLAUDE.md`/`DECISIONS.md`にある。ここから辿ること
(詳細は[DECISIONS.md D3](DECISIONS.md)参照)。

## dwg7 org

| プロジェクト | リポジトリ | 一言 |
|---|---|---|
| cafebabe | https://github.com/dwg7/cafebabe | このリポジトリ自身 |
| sas0 | https://github.com/dwg7/sas0 | 北海道防災情報ダッシュボード(Open MCT)。`patterns/open-mct.md`の旧マスター管理者 |
| height-coverage | https://github.com/dwg7/height-coverage | OSM建物高さ入力状況の啓発サイト |
| zukaku | https://github.com/dwg7/zukaku | MapLibre+Martinによる印刷アトラス生成(Field Papersの現代版) |
| maplibre-gl-atlas | https://github.com/dwg7/maplibre-gl-atlas | zukakuのPrint-in-Browser機能を切り出したMapLibre GL JSコントロール(`AtlasControl`/`AtlasSheet`)。CC0 1.0。2026-09-09新規参加 |
| kaga0 | https://github.com/dwg7/kaga0 | Kitavolca Air-Gapped Applianceの初実装(MapLibre Native) |
| plateau-mago-implicit | https://github.com/dwg7/plateau-mago-implicit | PLATEAU由来のImplicit 3D Tiles実験(室蘭・更別) |
| vientiane-planning-map | https://github.com/dwg7/vientiane-planning-map | ヴィエンチャンのゾーニング+ベースマップビューア(height-coverageの姉妹プロジェクト) |
| ferspas57 | https://github.com/dwg7/ferspas57 | FERSPAS×Staccato: FAO/DWG5とDWG7の連携(STAC→martin catalogインタフェース統合)。2026-09-03新規参加 |
| m3xx-fleet-ops | https://github.com/dwg7/m3xx-fleet-ops | JICA研修用Raspberry Piフリート運用(意思決定ログ)。2026-09-05新規参加 |
| m3xx-fleet | https://github.com/dwg7/m3xx-fleet | m3xx-fleet-opsのOpen MCT監視ダッシュボード(GitHub Pages、Publicに分離。理由は`patterns/unattended-progress-visibility.md`参照) |
| staccato-ecosystem | https://github.com/dwg7/staccato-ecosystem | staccato-specのコンパニオンリポジトリ。教育・防災・測量等の実領域向け協力手法論と生態系成長戦略。2026-09-09新規参加 |
| kataribe | https://github.com/dwg7/kataribe | dossierベースの語り部Staff(staccato)。2026-09-05創設、staccato-ecosystemから輩出。2026-09-11、専任セッション(kataribe-8d)への引き渡し時にpush漏れが発覚・解決した実例として`patterns/verification-discipline.md`参照 |
| kikimimi | https://github.com/dwg7/kikimimi | 公共ラジオの十勝岳言及頻度を社会センサーとしてテレメトリ化(OpenSpeechMap基盤、Open MCT表示)。2026-09-16新規参加 |
| bvmap | https://github.com/dwg7/bvmap | GSI bvmap(基盤地図情報ベクトルタイル)のMapLibreスタイル(light+dark)。stars.optgeo.orgのstyle.json源(例: `https://stars.optgeo.org/style/bvmap-starlight.json`。旧`/styles/`パスは`/style/`へ301、2026-10-18にcurlで確認)。2026-09-20新規参加(PR経由) |
| doverture | https://github.com/dwg7/doverture | 北海道の建物フットプリントを各データソースで突き合わせる探索的conflation研究(Hokkaido Overture)。2026-09-20新規参加(PR経由) |
| ferspas-html-demo | https://github.com/dwg7/ferspas-html-demo | FERSPAS(FAO)のJupyter Notebookワークフローを、コードを書かないユーザーでも扱える透明なWebアプリへ移す探索。2026-09-18新規、旧`dwg7/ferspas57`のミッション転換後継(unopengis/7 #997→#1011) |
| do-survey | https://github.com/dwg7/do-survey | GSI「公共測量実施情報」(北海道地方測量部区分)を市町村単位で集計し、tabularmaps/doのプラグインでOpen MCTダッシュボード化。GeoParquet化も予定。2026-09-24新規参加 |
| plateau-juice | https://github.com/dwg7/plateau-juice | PLATEAU(札幌市の3D都市モデル)の建築物から幾何と個体識別子を切り離し、属性(用途・構造・建築年・階数)だけを集計して眺める試み(公開: https://dwg7.unopengis.org/plateau-juice/)。2026-10-02新規参加(教訓調査への回答で判明) |
| rpi3-server-guide | https://github.com/dwg7/rpi3-server-guide | Raspberry Pi 3(1GB)でGeoServer/MapServerを動かすハンズオンガイド(単一静的HTMLページ、GitHub Pages公開)。2026-10-02新規参加(教訓調査への回答で判明) |
| snow-hokkaido | https://github.com/dwg7/snow-hokkaido | 北海道の積雪・雲・緑を、Web Mercator z18グリッド上で日次・追記専用に記録する台帳(Sentinel-2先行、COG/Parquet/STAC、市町村集計)。CC0 1.0。段階1は大雪山系の9タイル。Open MCT 4.3.1の下にMapLibre計器とtabularmaps計器(`tabularmaps/do`の描画コアをvendoring)を別リーフで並べる構成。2026-10-18新規参加(Open MCT先行例の照会で判明) |
| yotei | https://github.com/dwg7/yotei | 北海道の標高(raster-dem)を EqualTiles(HEALPix)にし、1エリア1つの`.equat`ファイルで配る。準備段階。CC0 1.0。2026-12-22作成。各ピクセルが HEALPix のセルなので、メルカトルへの変換を挟まない |
| AX(Asahikawa eXperiment) | https://github.com/hfu/ax (PRIVATE) | 国土地理院の3次元データと標高データ、旭川市のオープンデータを使い、MapLibre で地図と映像表現を作る実験。本人の文面を、本人の了承のうえ登録(2026-12-23、D19) |
| kcai | https://github.com/dwg7/kcai | AIと共創した知識(Knowledge Co-created with AI)を、出典つきの短いMarkdown「踏み跡」として共有するための原則・形式・流れ。AIそのものは共有せず、各人が自分のAIを持ち込む(BYOA)。CC0 1.0。2026-10-19作成 |
| miso | https://github.com/dwg7/miso | 人とAIが時間をかけて醸す知識を、1つのMarkdownファイル(境界を持つエージェントが携行する「宇宙」)に収める方法。運用型と探索・理解型がある。**旧称kcaim**(2026-11-07に`dwg7/kcaim`から改称、旧URLは転送される)。CC0 1.0。2026-10-27作成 |
| miso-geo | https://github.com/dwg7/miso-geo | 地誌(geographic documentation)を、Markdown(`## geometry`にGeoJSON)と小さなMapLibreビューアで書く試み。**旧称kcaim-geo**(2026-11-11時点でGitHub上の名前はmiso-geoに転送される)。CC0 1.0。2026-10-31作成 |
| kcai-terrio | https://github.com/dwg7/kcai-terrio | `opengeos/terrio`を対象にしたkcaiのインスタンス。正本は`miso/terrio.md`で、terrioの版に追従して確かめ直す。CC0 1.0。2026-10-21作成 |
| kcai-un-docs | https://github.com/dwg7/kcai-un-docs | 国連文書(UN80、OICT、安保理、UN-GGIM等)の地理空間に関わる踏み跡を集めるkcaiのインスタンス。CC0 1.0。2026-10-26作成 |
| dorayaki | https://github.com/dwg7/dorayaki | 2次元の地図タイルでサーフェル(surfel)を運ぶ実験。Surfel Blockの形式、MLTのフレーム、MapLibre GL JS 6のデモ。CC0 1.0。2026-11-13新規参加(MapLibre 6のPages公開の照会で判明) (**追記 2026-12-22**: 現在は長崎(約107 GB、face1)をEqualTiles A(正積緯度)で公開済み。前の一言は古い。しき・えしの回答による) |
| mix | https://github.com/dwg7/mix | 各国の公式地形図を共通スキーマ yozora に写し、EqualTiles で配る実験。2026-12-22登録(本人が一言要約の公開に同意) |
| maplibre-gl-equaltiles | https://github.com/dwg7/maplibre-gl-equaltiles | EqualTiles(HEALPix の正積タイル)を MapLibre GL JS で表示するプラグイン。タイルサーバーなしで公開済みのアーカイブを直接読み、ブラウザーの中で Web Mercator のベクタタイルと標高タイルに変換する(HEALPix 投影そのものを描くページもある)。デモ: https://dwg7.unopengis.org/maplibre-gl-equaltiles/ 。Unlicense(著作権者の名前が要らず、DPG 標準が求める OSI 承認のライセンスでもあるため)。2026-12-24 に yuiseki の個人リポジトリから移管 |
| michiyuki | https://github.com/dwg7/michiyuki | dorayaki系の道具。しきが一言要約の公開に同意(2026-12-22)。内容の詳細は未確認 |
| cvalda | https://github.com/dwg7/cvalda | 北海道で、GSI bvmap系の建物(stars配信のbvmap-koicha-hokkaido)に写っていない建物を、Overture Mapsの建物でブラウザ上だけで補う地図ビューア兼書き出しツール。事前結合データは作らない。Vite+TypeScript+MapLibre GL JS、単一`index.html`、Pages配信。2026-11-20作成、2026-11-21新規参加(相談で判明) |
| GeoServer on Raspberry Pi(`rpi-geoserver0`) | https://github.com/dwg7/rpi-geoserver0 (PRIVATE) | RPi3 + Ubuntu Server、ハードウェア限界の計測。姉妹プロジェクトkaga0とはOS選定が意図的に異なる。2026-09-13新規参加 |

## UNopenGIS org(関連組織)

dwg7本体の外だが、staccato関連プロジェクト群の規範仕様を保持する組織。

| プロジェクト | リポジトリ | 一言 |
|---|---|---|
| staccato-spec | https://github.com/UNopenGIS/staccato-spec | Staccatoアーキテクチャ(User/Staff/Cartographer/Library)の規範仕様。実装コードは持たない。2026-09-09新規参加 |
| unopengis.github.io | https://github.com/UNopenGIS/unopengis.github.io | UN Open GIS Initiativeの公式サイト(GitHub Pages、`unopengis.org`)。月例会議の予定表`almanac.ics`、`/monthly/`・`/meet/`リダイレクト等を持つ。CLAUDE.mdは未整備。2026-10-09、年末会議(11・12月合併)の`almanac.ics`対応のため専任セッションを新設 |

## optgeo org(関連組織)

dwg7本体の外、hfuさん関連のインフラ・データ公開プロジェクトを置く組織
(`stars.optgeo.org`等のドメインとも関連)。

| プロジェクト | リポジトリ | 一言 |
|---|---|---|
| adopt-hokkaido-lidar | https://github.com/optgeo/adopt-hokkaido-lidar | 北海道の公開航空レーザ測量データをLAZ→COPC変換し、来歴・ライセンス確認済みのものをSource Cooperativeへ公開するパイプライン。2026-09-10新規参加 |

## tabularmaps org(関連組織、dwg7外)

Unicode CLDR地域識別子や日本の市町村等を、等面積セルの表形式地図(tabular/column map)に
配置するプロジェクト群。dwg7とは別系統だが、cross-session照会を通じてcafebabeとも接点が
生まれた。カルトグラム的配置最適化の方法論は
[`patterns/cartogram-layout-optimization.md`](patterns/cartogram-layout-optimization.md)参照。

| プロジェクト | リポジトリ | 一言 |
|---|---|---|
| do | https://github.com/tabularmaps/do | 北海道179市町村+札幌10区→16×16 tabular map、Open MCTダッシュボード併設。公開: https://tabularmaps.github.io/do/ 。2026-09-17新規参加 |
| cldr | https://github.com/tabularmaps/cldr | Unicode CLDR regular region識別子257件の等面積セル表形式地図。doの後継・兄弟プロジェクト。2026-09-17新規参加 |

## hfu 個人名前空間

| プロジェクト | リポジトリ | 一言 |
|---|---|---|
| equat | https://github.com/hfu/equat | EqualTiles の読み書き。建物を切らない方式(hfu/equat#7)。2026-12-22登録([`fronts/equaltiles.md`](fronts/equaltiles.md)) |
| kitavolca | https://github.com/hfu/kitavolca | 北海道火山図パイプライン(VBM+VLCM→PMTiles)。`dwg7 org`に同名のフォークがあるが2026-07-19で更新停止、本体はこちら(下記訂正参照) |
| mapterhorn-japan-bridge | https://github.com/hfu/mapterhorn-japan-bridge | 標高データパイプラインの司令塔(決定ログ) |
| mapterhorn | https://github.com/hfu/mapterhorn | パイプラインコード本体(`mapterhorn/mapterhorn`のフォーク) |
| mapterhorn-monitor | https://github.com/hfu/mapterhorn-monitor | Open MCT監視ダッシュボード([patterns/agent-repository-boundaries.md](patterns/agent-repository-boundaries.md)参照) |
| stars | https://github.com/hfu/stars | タイルサーバー(stars.optgeo.org)のゲートキーパー |
| claude-mct | https://github.com/hfu/claude-mct (PRIVATE) | Open MCTベースのフリート(Claude Codeエージェント/セッション)可視化ダッシュボード |
| kitaphoto17-navara | https://github.com/hfu/kitaphoto17-navara (PRIVATE) | Martin(stars.optgeo.org)配信のkitaphoto17タイルレイヤーをNavara(`maplibre/navara`)で表示するGitHub Pages静的サイト。2026-09-04新規参加 |
| volca | https://github.com/hfu/volca (PRIVATE) | 北海道の常時観測火山9火山の防災計画・避難計画PDFを収集・横断分析し、北海道地方測量部とdwg7への戦略を立案。2026-09-09新規参加 |
| hokkaido-points | https://github.com/hfu/hokkaido-points (PRIVATE) | 北海道内の測量基準点(電子基準点・三角点・水準点・多角点等)を、基盤地図情報の母集団から市区町村単位の分割取得でPMTiles化しMapLibre GL JSで探索可能にする調査基盤。測量法上の承認確定までPrivate。2026-09-11新規参加。adopt-hokkaido-lidarとの関連は未確認 |
| tokachi20260911 | https://github.com/hfu/tokachi20260911 (PRIVATE) | 2026-09-11 十勝岳(噴火警戒レベル2)ヘリ空撮データのOpenDroneMap処理。GPS付き24MP静止画11,709枚(131GB)+AVCHD動画39分。dwg7初のODM実例。2026-09-11新規参加 |
| kcai-yuiseki-datasets | https://github.com/hfu/kcai-yuiseki-datasets | データセットが答えうる問いと、データセット群の全体像について踏み跡を残すkcaiのインスタンス。CC0 1.0。2026-10-24作成 |
| universe | https://github.com/hfu/universe | 公開できる出典に基づくmiso(旧kcaim)のファイルを集め、目録(`CATALOG.md`)を付けて置く場所。Ubuntuの`universe`に倣った名前。CC0 1.0。2026-10-30作成 |

---

**更新の仕方**: 新しいプロジェクトが増えたら、または既存プロジェクトのリポジトリが移動・
リネームされたら、この表に追記・訂正する。訂正は`CONTRIBUTING.md`の型に従い、古い行を
消さず日付付きの注記を添える。

**訂正 (2026-09-06)**: `kitavolca`の行を`dwg7 org`表から`hfu 個人名前空間`表へ移動し、
リンクを`dwg7/kitavolca`から`hfu/kitavolca`に修正した。`dwg7/kitavolca`は`hfu/kitavolca`の
フォークで、2026-07-19以降更新が止まっている(古いスナップショット)。実際に開発が続いて
いる本体は`hfu/kitavolca`(直近push: 2026-08-30)。`patterns/`内の複数のコミットリンクは
元々`hfu/kitavolca`を指しており正しかった——この表の方が誤っていた(外部モデル(Fable)
による知見ベース全体レビューで発覚、2026-09-06)。
