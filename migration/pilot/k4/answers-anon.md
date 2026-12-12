=== C01 (question T01)
  - **同じ構成(MapLibre計器とtabular map計器の併置)の完成済み先行例は、記録なし。** [出典]によると、snow-hokkaidoが2026-10-18に「先行例」を照会され、実装中です(報告)。[出典]にも「snow-hokkaidoも実装中」とあります。
  - **MapLibre側(sas0)**
    - sas0がOpen MCTのインスツルメントとしてMapLibreを埋め込んでいます[出典]。
    - ビューを破棄・再構築するホストなので、view destroy時に`map.remove()`を呼びます。呼ばないとWebGLコンテキストがリークします。
    - `raster-resampling: 'nearest'`は、Open MCT内のClaudeデスクトップ組み込みブラウザで真っ黒になりました。暫定対処は`'linear'`で、原因は未確認です[出典]。
  - **tabular map側(tabularmaps/do)**
    - 部品側はdo、組み込み先はsas0です。sas0は`docs/vendor/tabularmap/`にvendoringしています[出典]。
    - do-surveyは描画コア`TabularMap.create`だけをvendoringし、ツリーとproviderは自前で書きました[出典]。
    - 構成は、独自typeのルート→`folder`→leafです。
    - 1オブジェクトを1指標とし、契約は`{label, unit, asOf, min, max, values}`に統一しています[出典]。
    - 自前CSSは、浮いたパネル用に専用の面色トークンを持ちます[出典]。
  - **Open MCT共通**
    - `objects.addProvider`、`composition.addProvider`、独自typeを使う構成です[出典]。
    - Telemetry APIを避け、view内で`fetch`と`setInterval`により再描画します。
    - `SharedWorker`は`undefined`にします。
    - 4.3.1が現行で、unpkgで固定します。
    - 起動時の`TypeError ... 'key'`は概ね無害ですが、`'start'`内で`router.setPath()`を呼ぶと実害が出ます[出典]。

=== C02 (question T01)
 次の先行例と注意点は記録にあります。多くは自己報告(reported)で、cafebabe が再現したものではありません。
  - **木と計器の土台**: Open MCT の拡張は `objects.addProvider` と `composition.addProvider` が基本です。必要に応じて `objectViews.addProvider` を足します。tabularmaps/do が 4.3.1 で追試しました(reported)。独自 type には `composition: []` は不要です[出典]。
  - **1 画面にまとめる**: Plot と Display Layout は未解決(open)なので、先に避けるのが無難です。m3xx-fleet・sas0・kikimimi は、単一の view provider の `view().show()` 内で DOM や SVG を直接組んでいます[出典]。
  - **Telemetry API を使わない構成**: view 内で fetch して `setInterval` で再描画します。tabularmaps/do は、1 オブジェクトを 1 指標とする契約 `{label,unit,asOf,min,max,values}` で実装しました[出典]。
  - **MapLibre の埋め込み**: view の destroy 時に `map.remove()` を呼びます(sas0 の事例、単一)。iframe よりネイティブ埋め込みを推奨します(sas0 が iframe を放棄、個別事情)[出典]。
  - **tabular map の取り込み**: tabularmaps/do の部品を sas0 が採用しました。取得、配色、置き場所の 3 点を外から差し替え可能にし、vendoring して commit hash を記録します。do-survey は描画コアだけを vendoring し、ツリーと provider は自前で書きました[出典]。
  - **MapLibre と tabular map を並べた先行例**: snow-hokkaido が実装中とあります[出典]。`raster-resampling:'nearest'` で画像が真っ黒になった件は、未再現の報告です[出典]。

=== C03 (question T01)
  - **先行例(報告・cafebabe未検証)**: `snow-hokkaido`(dwg7/snow-hokkaido、Public)は、Open MCT 4.3.1 の下に MapLibre 計器と tabularmaps 計器を別リーフで並べる構成です。tabularmaps 側は `tabularmaps/do` の描画コアを vendoring しています。2026-10-18 に参加確認され、実装は進行中です。[出典]
  - **MapLibre の先行例**: sas0 が MapLibre を Open MCT 計器として埋め込んでいます。[出典]
  - **ノウハウ(MapLibre 側)**: view の destroy 時に `map.remove()` を呼ばないと、WebGL コンテキストがリークします。(同上)
  - **ノウハウ(Open MCT 全般)**:
    - 構造は「単一のカスタム type + provider + 自前 DOM/SVG」が実績のある経路です。Display Layout は避けます。[出典]
    - 初期化は `openmct.start()` 直後に同期的に書き、イベント頼みにしません。`window.SharedWorker = undefined` の設定も必要です。[出典]
    - 起動時の `reading 'key'` エラーは概ね無害ですが、`'start'` 内の `router.setPath()` は有害になり得ます。[出典]
  - **ノウハウ(tabular map 部品)**:
    - 組み込み先向けに注入点 `fetchJson`、`scale.colors`、`codesUrl` を用意します。
    - 配布はコミットハッシュを記録した vendoring にします。[出典]
    - 描画コアだけを vendoring して、ツリーと provider は自前で書く方法もあります(do-survey)。[出典]
  - **報告のみ・未検証**: MapLibre で `raster-resampling: 'nearest'` を使うと真っ黒に描画される現象があります。原因は未確認です。[出典]

=== C04 (question T01)
  - **先行例(報告)**: `dwg7/snow-hokkaido` が、Open MCT 4.3.1 の下に MapLibre 計器と tabularmaps 計器(`tabularmaps/do` の描画コアを vendoring)を別リーフで並べる構成とされる[出典]。ただし実装中で、得られた知見は「後で戻す予定」[出典]。[出典] も「snow-hokkaidoも実装中」と書く[出典]。完成・動作確認の記録は packet にない。
  - **tabular map 側の部品化(検証済みの先例)**: do→sas0 で vendoring し、コミットハッシュを記録した。色・取得関数・コード表URLの注入口をdo側が用意した[出典]。do-survey は描画コア `TabularMap.create` だけを借り、ツリーとprovider は自前で組んだ[出典]。
  - **Open MCT のノウハウ**:
    - 殻(ツリー・ビュー切替・Inspector)だけ使い、描画は自前の fetch+DOM/SVG が実績ある経路。Plot・PlanLayout・Display Layout は避ける[出典]。
    - 計器ごとにカスタムtypeを登録し、provider 三点セット+独自view にする。`composition: []` は不要[出典]。
    - rootを独自typeにするとビュー切替を絞れる[出典]。
    - 起動時の `'start'` イベントは当てにならない。`start()` 直後に同期で初期化するのが安全[出典]。
    - 起動時の無害なコンソールエラーがある。ただし `'start'` 内の `router.setPath()` は有害になる(同上)。
    - 自前CSSは、浮いたパネル用の面色トークンを別に持つ[出典]。
  - **解釈(cafebabe)**: 本体依存を薄い provider に閉じ込めると出口が安い[出典]。

=== C05 (question T01)
先行例
- tabular map 側: `tabularmaps/do` の部品を `sas0` の既存計器に採択した例がある(do D22、sas0 D77、2026-09-19〜20)。sas0 は `docs/vendor/tabularmap/` にコミット `1042202` を vendoring した。(reported)[出典]
- 変種: do-survey は描画コア `TabularMap.create` だけを vendoring し、ツリーと provider は自前で書いた(2026-09-24)。(reported)[出典]
- do 自身もツリー・ビュー・自前 `setInterval` 再描画で、Open MCT 4.3.1 上で動いた。(reported)([出典])
- MapLibre 側: `sas0` が Open MCT の計器として埋め込んでいる。(reported、単一事例)([出典])

ノウハウ
- 拡張点は `objects.addProvider` + `composition.addProvider` + `objectViews.addProvider` を使う。(reported)([出典])
- 1 画面に束ねるときは Display Layout や Plot を避け、単一カスタムビュー内で DOM を直接組む。(reported)([出典])。この節の status は open で、Plot の無描画原因は未解決。
- ビュー切り替えを絞るなら、カスタム type を使う。(reported)([出典])
- 起動時には `openmct.time.setTimeSystem('utc')` と `setMode` が必須。(verified)([出典])
- MapLibre は view destroy で `map.remove()` を呼ぶ。iframe ではなくネイティブ埋め込みを検討する。(reported。native-over-iframe は個別事情で単一事例)([出典])
- 部品は、取得・配色・置き場所を外から差し替え可能にする。[出典]
- Espresso(暗色)テーマ内では、浮いたパネルに専用の面色トークンが要る。(reported)([出典])

=== C06 (question T01)
 MapLibre と tabular map を同じ Open MCT の下に並べた単一の事例は、パケット内に `記録なし:`。ただし部品ごとの先行例はあります(いずれも寄稿元の報告)。
  - MapLibre 計器: sas0 が Open MCT のインスツルメントとして埋め込んでいます([出典]、status reported、単一事例)。
    - ビューを破棄・再構築するので、view の destroy で `map.remove()` を必ず呼びます。呼ばないと WebGL コンテキストがリークします。
    - iframe 方式は sandbox まわりの問題が続いたため放棄し、ネイティブ埋め込みにしました(同 native-over-iframe、reported、個別事情)。
  - tabular map 計器: tabularmaps/do の部品を sas0 が採択しています[出典]。
    - 取得(`fetchJson`)・配色(`scale.colors`)・置き場所(`codesUrl`)を外から差し替え可能にし、解釈だけを部品側に残します。
    - vendoring して複製元のコミットを記録します(sas0 は `1042202`)。
    - 変種として、do-survey は描画コアだけを vendoring し、ツリーと provider は自前で書きました(2026-09-24)。
  - 並べ方: 合成には Display Layout を使わず、単一の非永続 object provider と単一の view provider で、`view().show(element)` の中で DOM を直接組み立てる実績があります([出典]、status open)。Plot や PlanLayout は動作を仮定しないでください。
  - 起動: `openmct.start()` の前に `setTimeSystem('utc')` と `setMode('fixed', …)` を呼びます。呼ばないと起動時に `reading 'key'` エラーが出ます([出典]、verified、4.3.1 の最小ページで再現。sas0 D74 との食い違いは未解決)。
  - 拡張点: `objects.addProvider` + `composition.addProvider` + `objectViews.addProvider`([出典]、reported)。
  - MapLibre 版: バンドラなしの素の script タグ構成では v5 系が必要という旧推奨が残っています([出典])。2026-12-04 の更新で v6 を主流にする、とも書かれています(normative、approved はこのファイルの記述どおり)。この訂正の全文は読んでいません。

