# 大容量データ処理の落とし穴

大容量データ(タイル生成、地形データパイプライン、ブラウザ向けバンドル等)を扱う際、
外部ライブラリの内部実装に起因して起きる、見えにくい落とし穴について。
2026-09-02、mapterhorn-japan-bridgeからの提供より。

---

## 外部ライブラリが暗黙に`TMPDIR`(起動ディスク)へスクラッチファイルを作る

**タグ**: 一般則

**状況(Context)**
大容量データを扱うPythonライブラリ(例: `pmtiles`)で、呼び出し側が指定した出力先とは別の
場所に、ライブラリが内部的に一時ファイルを作成する場面。

**問題/対立する力(Problem / Forces)**
実データ用の出力ボリュームには十分な空き容量があっても、ライブラリが
`tempfile.TemporaryFile()`のようにパス引数無しで一時ファイルを作ると、OSのデフォルト一時
ディレクトリ(`TMPDIR`環境変数、macOSでは`/var/folders/.../T/`、通常は起動ディスク側)に
バッファされる。起動ディスク側の空き容量が先に枯渇して`ENOSPC`になるが、エラーメッセージ
だけを見ると「容量不足」としか分からず、`df`で実データ用ボリュームを確認しても矛盾している
ように見える。どのボリュームが本当に枯渇しているかは、呼び出し側のコードではなく**ライブラリ
自身のソースまで読まないと分からない**。

さらに厄介なのは、**この対策は言語・プロセスをまたいで継承されない**こと。Pythonスクリプト側
で`TMPDIR`を設定しても、そのスクリプトが`subprocess`等でshell outする外部バイナリ(Go/Rust/C
製のCLIツール、例: `pmtiles cluster`)は独立したプロセスとして起動され、Python側の対策の
恩恵を受けない。また、この種の失敗は必ずしも派手なエラーで落ちるとは限らず、**サイレントに
破損したファイルを生成して正常終了することがある**——起動ディスクが枯渇した瞬間に書き込みが
壊れても、プロセス自体はエラーを出さずに完了し、後で検証コマンド(`pmtiles verify`等)を
実行して初めて破損が発覚する。

**解決(Solution)**
`os.environ.setdefault('TMPDIR', <出力先ボリューム上のパス>)`を、ライブラリのインスタンス化
より前にスクリプト冒頭で設定する。`setdefault`を使うことで、呼び出し側が別途`TMPDIR`を
指定したい場合は上書き可能なままにしておく。

**ただしこれで終わりにしない**: パイプライン内でshell outしている外部バイナリ(`pmtiles`、
`gdalwarp`、`ogr2ogr`、`tippecanoe`等)があれば、それぞれ個別に`TMPDIR`環境変数がシェル
環境で明示的にexportされているか確認する。「Pythonスクリプト側で既に対策済み」は、別プロセス
として起動される外部ツールをカバーしない。処理完了後は、可能であれば検証コマンド
(`pmtiles verify`等)を実行し、「エラーなく終わった」ことを「正しく書き込まれた」ことの
証拠にしない([`patterns/verification-discipline-self-checks.md`](verification-discipline-self-checks.md)
の「『成功終了』は『正しい出力』を意味しない」と同じ精神)。

**実例(Known uses)**
- `mapterhorn-japan-bridge` — `pmtiles`(Python、`protomaps/PMTiles`)の`Writer`クラスが
  `tempfile.TemporaryFile()`(パス引数なし)でタイルデータをバッファすることに起因し、
  同じ問題に2回遭遇(`merge_japan_bundles.py`と`bundle.py`)。実データ用ボリュームには
  900GB以上の空きがあるのに、起動ディスク(空き〜100GB)側が先に枯渇して`ENOSPC`。恒久対処
  として両スクリプト冒頭に`TMPDIR`のデフォルト値設定を追加
- `mapterhorn-japan-bridge`(別件、後日) — 同じプロジェクトで、今度は`pmtiles cluster`
  (`protomaps/go-pmtiles`のGo CLI)が同じ`os.TempDir()`依存の問題を踏んだ。Python側の
  `TMPDIR`対策は既に入っていたが、別プロセスとして起動されるGoバイナリには継承されず、
  起動ディスクが枯渇する中でエラーも出さずに実行が完了し、310GBのpmtilesアーカイブが
  サイレント破損した。後から`pmtiles verify`を実行して初めて`Tile data offset=... out of
  bounds`という破損が発覚した

---

## GitHub rawは`accept-ranges`ヘッダーを返すが、実際はRangeリクエストに応答しない

**タグ**: 一般則

**状況(Context)**
PMTilesのようなHTTP Rangeリクエスト前提のフォーマットを、`raw.githubusercontent.com`で
ホスティングしようとする場面。

**問題/対立する力(Problem / Forces)**
`raw.githubusercontent.com`は`accept-ranges: bytes`ヘッダーを返すため、一見Rangeリクエストに
対応しているように見える。しかし実際に`Range: bytes=0-99`を送っても、206(Partial Content)
ではなく200(全文)が返ってくる。ヘッダーだけを見て「Range対応している」と判断すると、小さい
ファイルなら実害は薄い(毎回全文フェッチされるだけ)が、大きいファイルだと毎回全文ダウンロード
することになり致命的になる。

**解決(Solution)**
`curl -H "Range: bytes=0-99"`で実際にステータスコードを確認してから、Rangeリクエスト前提の
ホスティング先として採用するか判断する。GitHubをファイル配信元として使う予定のプロジェクトは
特に注意する。

**実例(Known uses)**
- `stars-fd` — 76KB・530KBの2ファイルで実測確認。`curl -H "Range: bytes=0-99"`を送っても
  206ではなく200が返ることを確認
- `vientiane-planning-map` — 同じ問題をPMTilesホスティングの検討時に発見し、ローカルパス
  方式に切り替えた。詳細は[`DECISIONS.md`#2](https://github.com/dwg7/vientiane-planning-map/blob/main/DECISIONS.md#2-pmtilesのホスティングローカルパス方式github-rawではなく)参照

---

## ブラウザ向け3Dライブラリは、未使用機能のwasm/アセットもツリーシェイキングで落ちないことがある

**タグ**: 個別事情(Navara利用プロジェクト。実例が1件のみのため一般則への格上げは見送る)

**状況(Context)**
`@navaramap/three`(Navara)のような3Dマップレンダリングライブラリを、raster-tileの表示だけ
といった最小限の用途で使う場面。

**問題/対立する力(Problem / Forces)**
コード上でterrain/atmosphere/3Dモデル関連のAPIを一切呼んでいなくても、ビルド後のバンドル
サイズが大きいまま(実例では20MB超)になることがある。原因は呼び出し側のコードではなく、
ライブラリ自身が**モジュールスコープで**wasmコアやテクスチャ/LUTアセットを静的importして
いるため——これはツリーシェイキングでは落とせない。MapLibre GL JSのような2D中心のライブラリ
で「ラスタータイル1枚だけ表示」した場合の数百KB程度という感覚のまま見積もると、実際の
バンドルサイズを大きく見誤る。

**解決(Solution)**
3Dエンジン系のライブラリを採用する前に、最小構成でビルドして実際の出力サイズ(`npm run
build`後のdist)を確認する。未使用に見える機能(atmosphere、terrain、3Dモデルdecoder等)の
アセットも、ライブラリの設計によっては丸ごと配信物に含まれる前提で見積もる。

**実例(Known uses)**
- `kitaphoto17-navara` — raster-tileソース1枚のみ(DefaultPlugin不使用、terrain/atmosphere
  未使用)の最小構成で検証。navara_wasm_bg.wasm(4.65MB)+navara_wasm_api_bg.wasm(1.85MB)+
  navara_wasm_worker_bg.wasm(1.82MB)のwasmコア一式、draco decoder×2(478KB)、atmosphere用
  テクスチャ/LUT一式(約13MB)、index.js(3.1MB、gzip766KB)が未使用にもかかわらず出力に含まれ、
  合計20MB超になった。コアパッケージが静的importしているためツリーシェイキングで落ちない
  (2026-09-04)

---

## 巨大zipから必要部分だけをHTTP Rangeで取得する。ただし前方一致の取りすぎに注意

**タグ**: 一般則

**状況(Context)**
数GB級のzip(CityGML等)から、一部のファイルだけが必要な場面。回線が細く(約0.4MB/s)、
全体取得に2時間級かかる。

**問題/対立する力(Problem / Forces)**
zip全体を取得するのは無駄が大きい。一方、ディレクトリを前方一致(`udx/bldg/`等)で選ぶと、
目的外のファイル(テクスチャ画像jpg 3,649枚)まで取ってしまう。

**解決(Solution)**
zip末尾の中央ディレクトリを読み、各ファイルのヘッダー位置から圧縮データだけをRangeで取得
して展開する(2.72GBのzipから建築物と都市計画だけ)。対象は前方一致ではなく**拡張子でも
絞る**。再開可能に作っておくと、取りすぎて再実行しても無駄が出ない。

**実例(Known uses)**
- `plateau-juice` — `scripts/fetch-plateau.py`・`scripts/remote_zip.py`(D3、2026-10-02)

---

## `Math.min(...配列)`・`Math.max(...配列)`は、要素が十数万を超えると RangeError になる

**タグ**: 一般則(実例1件、2026-12-22)

**状況(Context)**
タイル数が多い処理で、配列の最小・最大を`Math.min(...a)`/`Math.max(...a)`で求める場面。

**問題/対立する力(Problem / Forces)**
スプレッドは関数の引数として展開されるため、引数の数の上限(エンジン依存)を超えると RangeError で落ちる。
小さなデータでは動くので、大規模データで初めて出る。しきの報告では約13万要素で起きた(未確認の数字)。

**解決(Solution)**
`reduce`やループで求める。

**実例(Known uses)**
- `dwg7/dorayaki` — PR #199「whole-or-nothing tile output, checked markers, no Math.min spread」
  (2026-12-18マージ、cafebabe は PR の題を確認)
