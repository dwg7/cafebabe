# HANDOVER

## 2026-12-27 の引き継ぎ(下の本文より新しい)

- 決定: D22(PR は手元でマージ)、D23(ライブラリアン)、D24(slate のゴミ箱)。G の束は無くす
  ([fronts/equaltiles.md](fronts/equaltiles.md))。
- 進行中: **slate のディスク整理**(cafebabe は台帳と段取りの係。データは動かさない)。申告は stars・mix・しきが
  届き、yotei が未着。詳しい台帳と段取りは slate の `/Volumes/ngs/slate-ledger-draft.md`(公開しない)。
- 長いバッチ: yotei の全国計算と mix の世界版が slate で実行中(12-27 午前の時点)。重い走査をしない。
- hfuさんの返事待ち: yotei の PR 13、たくみの削除の確認。
- 急がない持ち越し: waterloo の `docs/equaltiles.md`、古い3セッション(evergreen・cvalda・bvmap-koicha)、
  比喩の実験、`AGENTS.md`、miso の品質点検。

## 追記 2026-12-24(18時台の状態。下の 2026-12-23 の記述より新しい)

**整理の対象(2026-12-23 の8項目)の状態**
- 完了: sas0 の SRI(案 A は実施済みで、D89 が記録)、AX の登録(`2954a91`)、`main` への取り込み、stars の`-hokkaido`/`-tokyo`
  削除(どちらも 404 を確認)。
- yotei: 履歴の書き換えは不要(hfuさんの決定)。改善の提案は送付済み。新しいコミットは ID 付きの形式。単純形式の10件は
  履歴に残る(下の「7コミット」は古い数)。`CLAUDE.md`・README・`tools/`に`/Volumes`のパスは無い。`documents/reports/`の
  重複と、README と Y9 の範囲の食い違いは、確かめていない。
- `AGENTS.md`: hfuさんの承認で削除(2026-12-23)したが、12-24 02:37 に再び現れた。`CLAUDE.md` の「claude」を「Codex」に
  置き換えた写しで、固有名が壊れている。Codex 系のツールの生成というのは推測。扱いは hfuさんの判断待ち。
- 比喩の実験: 実施した。3体・72比較で、展開 65・対照 0・同点 7、客観性の差 +0.94。ただし評価者に伝えた客観性の定義に
  「喩えが少ないほど高い」を含めたので、結果は循環している。「喩えの少ない版が選ばれる」以上のことは示せていない。
  手順と制約は手元の`scratch/metaphor/RESULTS.md`(git の管理外)。次の扱い(再評価・人の目隠し確認・暫定で終了)は
  hfuさんの判断待ち。
- 未着手・未了: miso の品質点検、pmtiles の版の不一致、UNopenGIS/7 の週次確認、`verification-discipline-self-checks.md`への
  実例追記。

**前線(2026-12-24。詳しくは[`fronts/equaltiles.md`](fronts/equaltiles.md))**
- equat は PR #14〜#18 をマージした。order ごとの取得ズームは`--max-z`で解決し、ファイルを結合する道具は要らない。
  下の「bvmap の`.equat`」の節の改修項目は、この一連の PR で大きく進んだ(項目ごとの照合はしていない)。
- mix は equat `6269e01` で北海道を焼き直した(分割を変えて2回、下書きのみ)。全国の bake と公開は未実施。
  `WA` の違いを直してから全国に進むかが、hfuさんの判断待ち(mix の案は、直してから)。
- ほかに hfuさんの返事を待つもの(各セッション側): dorayaki(しき)の 12-24 のレビュー報告の判断項目、yotei の4地区の
  アップロード。
- 教訓の候補(未登録): equat の 12-24 のレビューで、(1) `bake-verify` と試験が通っても、多角形の外周が穴になっていた、
  (2) 試験が`.ts`でなく、コミットされた古いコンパイル済み`.js`を読んでいた。

## 追記 2026-12-23(compact 前の引き継ぎ。下の 2026-12-22 の記述より新しい)

**進め方(hfuさんの決定、2026-12-23)**: 先に下の「整理の対象」をすべて片づけ、そのあとで mix の巨大データ問題に取り組む。
実作業(PR、測定の実行)は mix と equat で閉じる。cafebabe は計画と記録の側にいる。実行の go は hfuさんから mix へ直接出す。

**整理の対象(未了、順不同)**
1. yotei(`dwg7/yotei`)の7コミットが`hfu@users.noreply.github.com`(IDなしの単純形式)。履歴の書き換えと slate の git 設定の
   修正は hfuさんの判断。ほかに、公開 CLAUDE.md・`tools/`の`/Volumes/...`パス、`documents/reports/`の同一ファイルの重複、
   README(北海道)と Y9(全国)の食い違いが未解消。
2. sas0 の SRI: snow-hokkaido は A 案(主 `maplibre-gl.mjs` の modulepreload だけに SRI、穴を文書化、PR #34)で決定済み。
   sas0 にも同じ穴があることを確認済み(読み取り)。A 案を当てはめるかは hfuさんの決心待ち(cafebabe の推奨は当てはめる)。
3. AX(PRIVATE)の登録と教訓の使用(D19)。
4. `AGENTS.md`(未追跡)の出所。
5. `main` への取り込み(未実施): SRI の穴のパターン(`maplibre-gl-js-embedding.md`。事実と推測を分け、6.23.0 と 6.23.1 の
   worker 大きさ 506,608/506,836 B を記す)、snow-hokkaido の module 起動の別方式、`fronts/equaltiles.md`の更新(プラグイン
   PR #8 は 2026-12-22 02:21 UTC にマージ、`.equat`は raster-dem の hpxd も持つ)、`PROJECTS.md`への yotei。取り込み後に
   `miso-pilot`へ main をマージし、対応表を足し、木を作り直して検査を再実行する。
6. 比喩の実験(hfuさん承認済み、未着手): 仮説は「比喩を正確な用語に展開すると客観性の評価が上がる」(H1)、理解度は変わらない(H2)。
   盲検の独立サブエージェントで、約30節を層化して抽出。検出は独立、書き換えは別担当、事実保存は機械検査、評価は左右無作為の
   対比較。対照群は「比喩に触れず同じ長さにした書き直し」。事前の基準: 対照比の勝率 70% 以上(同点除く)かつ客観性平均 +0.5 以上、
   理解度が下がらず、事実の欠落 0 で支持。50% 以下か理解度低下で反証。`scratch/`で行い、`miso/`の本文と`normative`の節は触らない。
   cafebabe は検出も採点もしない。
7. miso の品質点検: `migration/QUALITY.md`と`quality_scan.py`は`miso-pilot`に在る。独立の点検の結果は`migration/quality/<テーマ>.md`、
   修正は移行のコミットとは別のコミット。段階2の続き(data-provenance、aerial-photogrammetry、小さいテーマ)と B2 の採点の
   記録(RESULTS)も未了。
8. 他: stars の`-hokkaido`/`-tokyo`削除(hfuさんの確認が要る)、pmtiles の版の不一致(sas0 4.3.0 と snow-hokkaido 4.5.0)、
   UNopenGIS/7 の週次確認、`verification-discipline-self-checks.md`への実例追記(下の mix の件。hfuさんの確認後)。

**dorayaki の面座標の件(2026-12-23、記録)**: 上流 equaltiles の issue #5 で、dorayaki の surfel タイルは order 12 以下で
x,y が SPEC §3 の面座標ではなく、タイルのアフィン枠の逆変換を通した値だと指摘された(最大のずれ: order 5 で約2.6 km、
6 で約640 m、8 で約40 m、12 で約0.16 m。13 以上は無視できる)。方針は「全 order で厳密な面座標を格納し、order 13 未満だけ
ビューアで厳密に投影」(dorayaki #206)。**dorayaki に限定される見込み。数値の検証と、読み手側の確認は残る。** 根拠(コードの読み取り):
equat の`assign.ts`と bvmapet の`cellassign.mjs`は`toFaceXY`の厳密な面座標を量子化するだけ。dorayaki の識別子
(`EXACT_BELOW`、`metresToUv`、`exactMetres`、`hpxFrame`)は`dwg7/dorayaki`の外に無い(`gh search code`。PRIVATE は対象外)。
yotei は HEALPix セルそのものがピクセルで近似の工程が無い。未検証: equat と mix の低 order(2〜10)の出力を独立実装と
突き合わせる数値検査、プラグイン(読み手)の投影の厳密さ。dorayaki の改修結果が出たら、「SPEC の面座標と実装都合の座標の区別」を
`interoperability.md`に追記する価値がある。

**bvmap の`.equat`(mix の巨大データ問題。整理の後に着手)**
- hfuさんの決定(2026-12-23): 案(a1)= order k ← z min(k+3, 16)、ただし order 11 の最大タイルが密な場所(新宿・渋谷)で
  512 KiB を超えうるので、段階1の測定が条件。ファイル名は`bvmap-hokkaido-1.equat`と`bvmap-1.equat`(全国)。ellipsoid は GRS80。
  order は bvmap の全データ(offset 3 で order 2〜14)。入力は koicha でなく bvmap(国土地理院の更新に追従しやすい)。
  段階0(equat の改修)は mix が PR、equat がレビュー。go は hfuさんから mix へ。bvmapet は基本凍結
  (`scratch/bvmapet-freeze-prompt.md`を hfuさんが中継)。
- 事実(私が確認): GSI 原本`optimal_bvmap-v1.pmtiles`は 16,900,460,966 B、Last-Modified 2026-11-26、タイルごとに
  Last-Modified と ETag が返る。stars の bvmap は ETag(弱)と max-age=14400 のみで更新日が分からない。
  slate の`/Volumes/pmtiles-store/gsi-bvmap-2026-11/`に原本が在る(ハッシュの再計算はしていない)。データのボリュームは
  gsi2024-5 が 1.8 TiB 空き、pmtiles-store が 1.1 TiB 空き、起動ディスクは 42 GiB。メモリ 16 GiB、10 コア。
- mix の北海道の bake(order 1〜14、offset 3、max-z 16)は 2026-12-23 07:55 に order 11 の途中でヒープ不足により異常終了
  (ヒープ上限 6,144 MB 指定、ピーク 約8.1 GB、実時間 4,671 秒)。mix は 18:39 に「進行中」と誤報告し、確認後に訂正した
  (ログ末尾だけを見てプロセスを確認しなかった)。空の一時ディレクトリ`.equat-bake-IwfK4g`が残る(削除は hfuさんの確認後)。
  order 9 に約13分、order 10 に約20分。1 order を全部メモリに持つ制約が根拠で、分割処理が必須。
- equat のレビュー基準(main 08b47a1 前提): 新オプション無しの出力不変、`--z-offset 3 --max-z 16`の order 14 が offset 2 の
  order 14 と一致、分割あり/なしの一致、gzip の OS バイト(level 6 のまま 255)と made の指定、`bake.ts:152-154`のスプレッド除去、
  `bake-verify`の分割、枝刈りは手元の PMTiles なら無効、分割 order = 元の z − 8、並列は 2〜4 プロセス、中間ファイルは
  データのボリュームへ。
- 運用の教訓: ピアの「進行中」報告は、PID と最終ログ時刻を添えさせ、こちらでも実状態(ps とログの更新時刻)を確認する。

## 追記 2026-12-22(この下の 2026-11-13 の記述より新しい。書き直しは別途)

- **役割(D21)**: cafebabe は作戦参謀。案は hfuさんに示し、決心を得てから担当エージェントへ伝える。
  三層の台帳は[`fronts/equaltiles.md`](fronts/equaltiles.md)。
- **miso 移行(D20)**: `miso-pilot`ブランチに`miso/`の試行(Open MCT・MapLibre GL JS・検証の規律)。段階2
  (data-provenance・aerial-photogrammetry・小さいテーマ)は未着手。新規の寄稿は`main`の`patterns/`に先に入れ、
  あとで`miso-pilot`へ取り込む(今回の追加分も未反映)。B2(検証の規律)の盲検の採点・記録は未了。
- 今回`main`に入れたもの: D21、`fronts/`、PROJECTS(mix・michiyuki・equat)、パターンへの追記(描画の GPU 時間、
  内部 API の名前変更、ノイズの床、ビルドなしの v6、スプレッドの上限、`lat`/`latitude`)。
- 判断待ち(hfuさん): AX(PRIVATE)の登録と教訓の使用、`AGENTS.md`(未追跡)の出所、stars の`-hokkaido`/`-tokyo`削除。

## Status as of 2026-11-13

パターン集は`patterns/`に39ファイル(テーマは26)。`PROJECTS.md`は約50件のリポジトリを収録
(dwg7・UNopenGIS・optgeo・tabularmaps の各org と hfu 個人名前空間)。ADRはD1〜D20。

**最大の進行中の事項は、知識表現を miso に書き換える移行(D20)。** 段階0(基準線)まで終わり、
段階1(試行)に進むかの判断を hfuさんに仰ぐところ。計画と結果は`migration/`にある:

- `migration/PLAN.md` — 妥当性の検討と計画(段階0〜5、能力C1〜C10、判断事項)
- `migration/inventory.py`・`baseline.json` — 台帳。節199・実例248・訂正12・外部URL 95 が減らないことの基準
- `migration/acceptance-tests-v0.md`・`baseline-run-1.md` — 受け入れテスト24問と基準線(pass 23、partial 1)
- `migration/inbound-links.md` — 外からのリンク(28リポジトリ。切れるURLは14件・2ファイル)

決定済み(hfuさん、2026-11-13): 正本はメインツリー(`miso/cafebabe.md`、小さいテーマを持つ)と
テーマツリー(`miso/<テーマ>.md`、大きいテーマだけ)。置き場所は`miso/`。`DECISIONS.md`と`HANDOVER.md`は
第1期は外に残す。全体の結合版は作らない。**移行が終わるまで、旧構造(`patterns/`)が正本で、寄稿は
今の形で受ける。** 移行で1つに戻るファイルを、今から分割しない(300行の目安を超えたファイルが
あるが、そのままにする)。

**運用(D14)**: 判断待ちは2〜3件溜まったら会話内でまとめて確認。1件だけ急ぐならその場で。5件超は
Planモード。
**運用(D17)**: cafebabe自身の解釈は歓迎される。ただし解釈・推論・未検証であることを明記する。
**運用(D19)**: PRIVATEリポジトリは名前・URL・技術構成の一言要約まで。第三者の識別情報も同じ。

## この期間にあったこと(2026-09-24〜11-13、要約)

- **fleetの重心が、知識を人とAIで醸す方法(kcai、miso)へ移った。** 公開のkcai系7件を登録済み
  (kcai、miso、miso-geo、kcai-terrio、kcai-un-docs、kcai-yuiseki-datasets、universe)。非公開の3件は
  未登録(登録前に本人へ確認する)
- **新規参加**: plateau-juice、rpi3-server-guide、unopengis.github.io、snow-hokkaido、do-survey(寄稿4件)、
  dorayaki。寄稿から新設したファイル: `analysis-report-verification.md`、
  `administrative-records-as-observations.md`、`static-site-publishing.md`
- **Open MCTの評価**(hfuさんの問い「採用して良かったか」)を、`open-mct.md`の「限界と選ぶ基準」に
  cafebabeの解釈として記録。起動時の`reading 'key'`エラーの原因(時刻系の未設定)を、do-surveyの特定と
  cafebabeの再現で記録
- **hfuさんの推奨を1件記録**: 静的サイトは、JSとCSSをインラインにした1ファイルの`index.html`にまとめる
- **cafebabe自身の誤りと古い記述を、4件訂正した**: Open MCT 4.3.0の正式版、MapLibre v6のワーカーの閉包
  (6.13.0以降は自己完結)、Plotの実績の書きすぎ、`.nojekyll`が無いときの挙動。後の2件は、基準線の
  実行で別のエージェントが指摘した
- **教訓調査**(2026-10-02): 稼働中の3セッションに実施、18件を反映。稼働セッションが多いときに再実施の
  価値がある

## Pending

1. **miso移行の段階1に進むかの判断**(hfuさん)。あわせて未決: 状態の語彙(6語の案)、分ける規則の
   しきい値、試行のテーマ(Open MCTは4項目の形になっていない難しい例。典型的なテーマの実測が別に要る)
2. **`dwg7/miso`の担当への照会**(未了。担当セッションが稼働していなかった)。問い: 同じ共有地の中で
   互いに参照する複数のインスタンス(メインツリーとテーマツリー)は想定の内か。検査器が本文中の
   ファイルシステムのパスを「解決しない参照」と警告する件
3. `dwg7/cafebabe`・`UNopenGIS/7`のissueとPRの定期確認(「起床」と言われたら必ず両方。`git fetch`も)
4. `PROJECTS.md`に未登録の、動いているリポジトリ(bvmap-koicha、waterloo、chigent、spiccato、caketest、
   layers-martin、oam-starc、dwg7.github.io、foil4g、adsb-survey、kikicom ほか)
5. D1'(hfuさん未レビューの.mdの棚卸し): 6ファイル完了のまま。miso移行の段階2(状態の割り当て)に
   吸収するのが自然——hfuさんには未確認
6. hfuさん側で止まっているもの: slateのOllamaをaaltoから使う件(SSHトンネルを11435番で張る案の結果待ち)、
   `unopengis.org/almanac.ics`の年末会議(2026-12-09)の反映(担当セッションは終了)
7. zukaku#9のフォロー(優先度低)

## Known open items

- 「個別事情」タグと「プロジェクト固有すぎて置かない」の境界は、運用しながら見極め中(D3)
- 「助言→実装→検証」の実例は、独立収束と証拠の重みが違うことを毎回明記する
- 未再現のまま記録している報告: MapLibreの`tileSize<512`のハング、`raster-resampling: 'nearest'`の真っ黒
- cafebabeが「聞くだけでなく自分で検証する」場面が増えている。確かめたこと、報告のままのこと、推論を
  書き分ける(miso移行の動機でもある)

## Where to look

- miso移行 → [migration/PLAN.md](migration/PLAN.md)、D20
- D1〜D20の経緯 → [DECISIONS.md](DECISIONS.md)
- dwg7の組織文脈 → [DWG7-CONTEXT.md](DWG7-CONTEXT.md)、Staccato → [STACCATO-CONTEXT.md](STACCATO-CONTEXT.md)
- 各プロジェクトのリポジトリ → [PROJECTS.md](PROJECTS.md)
- 知見 → [README.md](README.md)の一覧、未実装のアイデア → [`ideas/README.md`](ideas/README.md)
- 運用 → [CLAUDE.md](CLAUDE.md)、貢献 → [CONTRIBUTING.md](CONTRIBUTING.md)

## Resume prompt

1. このファイルと、D20、`migration/PLAN.md`の§5・§6を読む
2. `dwg7/cafebabe`・`UNopenGIS/7`のissueとPRを`gh`で確認する
3. cross-session messageが届いていれば、まず対応する。寄稿は旧構造(`patterns/`)に取り込む
4. miso移行は、hfuさんの判断が出た段階だけを進める。段階の終わりごとに報告して、判断を仰ぐ
