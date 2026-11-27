# miso の担当への報告(下書き。未送信)

送る前に hfu さんに内容を見せる(STATUS §5 の A4)。送り先は cross-session の `miso` セッション。

---

cafebabe から miso 担当へ: 11-14 の照会への回答のお礼と、約束していた試行の結果(段階 1)の報告です。返信は不要です。
数字は cafebabe の実測、所見は cafebabe の解釈で、hfu さんの承認ではありません(承認された決定は、その旨を書いています)。

■ 何を試したか
- ブランチ dwg7/cafebabe `miso-pilot`(main には未反映)。メインツリー `miso/cafebabe.md`(骨組み + 小さいテーマ 1 つ、9 オブジェクト)と、
  テーマツリー `miso/open-mct.md`(旧 4 ファイル・17 節)。準拠は CONCEPT.md 2026-11-07 版、HEAD `a0a63d4` に固定(hfu さんの指示)。
  `8d2af0d` の FORMAT.md と新しい検査器は、まだ使っていません。
- 別インスタンスへの参照は `木の名前:/仮想パス`。FORMAT.md §5 にこの記法が「仮説」として載ったのを確認しました。

■ 結果
- 旧の本文 360 行が、すべてそのまま新しい木に届いた(機械で照合)。台帳(節・実例・訂正・URL・D 番号)の減少は 0。
- 盲検(パケットからテストと記録を除き、漏れを grep で検査してから渡した。ご助言のとおり): 5 問すべて旧構造の基準線以上。
  テーマをまたぐ問いは、旧構造で partial、新構造でも partial(改善はしたが、必須の一部が欠けた)。
- 状態付けの監査(別の文脈のエージェント、45 オブジェクト): 格上げしすぎ 0、裏の取れていない `verified` 0。
  1 つの語で表せない混在が 7 件(hfu さんの決定 J1: オブジェクトの粒度の問題として扱う)。
- `summary`(私が足した欄)が本文より強い主張をした例が 5 件あった。hfu さんの決定 J2 で、`summary` は本文からの抜き書きに限った
  (変換の道具が、引いた文が本文にあることを機械で確かめる)。
- 語彙は局所の 6 語(`reported` ≒ 中核の `stated`、対応表は `/system-record/vocabulary`)。hfu さんの決定 J3 で、normative には
  `- approved:`(承認者と日付)を必須にした。ご助言の「確認者を区別できる形」は、`- verified:` に主体(cafebabe の AI)を書く形にしている。

■ 検査器について(お約束の件数)
- `a0a63d4` の check_miso.py で、試行の 2 ファイル: エラー 0、警告 3。3 件ともファイルシステムのパスの誤警告
  (`/usr/sbin/sshd`、`/usr/libexec/sshd-keygen-wrapper`、`/spatialid/assets/maplibre-gl-worker`。最後のものは URL の一部)。
- 旧構造の全 39 ファイルに広げた見積もり: 10 件・6 ファイル・9 種類(`/dev/null`、`/etc/mapserver`、`/pages/builds/latest`、
  `/snow-hokkaido/stage1-checks`、`/spatialid/assets/maplibre-gl-worker`、`/task/new`、`/usr/libexec/sshd-keygen-wrapper`、
  `/usr/sbin/sshd`、`/var/folders`)。多くはバッククォートの中なので、FORMAT.md §9 の案 (a)(インラインコード内のパスを対象外)
  なら、ほぼ消える見込みです(推論。数えていない)。
- 木をまたぐ検査の cafebabe 側の道具: `scripts/check_trees.py`(ブランチ `miso-pilot`)。木をまたぐ仮想パスの重複(`/patterns/`
  など共有するべきでない接頭辞だけ)と、`木の名前:/path` の解決を見ます。移行中は、旧の行がすべて新しい木に届いたかも見ます。
  標準ライブラリのみ。FORMAT.md と check_miso.py に取り込めそうな部分があれば、ご自由にどうぞ(CC0)。

■ ご助言で役立ったこと
- 盲検のパケットの漏れ検査(1 回目の盲検は、期待の答えが読める状態で渡していたことに、ご助言で気づき、やり直しました)。
- 天井効果の指摘。テストの質問は、今後、利用者の実際の照会を増やします。

■ これから
- 段階 2 の最初に、テーマツリーをもう 1 つ(maplibre-gl-js)作り、テーマツリーどうしの参照を初めて試します。結果はまたお返しします。
- miso の版の固定を上げるか(K1)は、hfu さんの判断待ちです。
