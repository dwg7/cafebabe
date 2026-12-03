# K2 の試行: 3 通りの採点(2026-12-04)

hfu さんの承認(推奨の組み合わせ: 機械 + 別モデル + hfu さん)。対象は T01・T02 の記録済みの回答 **20 本**(cafebabe は直前の報告で
「13 本」と書いたが、数え違い)。回答の本文だけを取り出し、出典の記述を `[出典]` に置き換え、順番を混ぜて匿名にした(`extract.py`)。

- 機械: `grade_machine.py`(必須項目を語句で照合。結果を見て調整していない。ただし作者は回答を以前に読んでいる)。
- 別モデル: Opus の別の文脈のエージェント 1 回。匿名の回答 1 ファイルと採点基準だけを渡した。
- cafebabe: 以前の採点を項目ごとに書き直したもの(O=あり、H=半分、X=なし)。

| 回答 | 問い | 構造 | cafebabe | 別モデル(Opus) | 機械 |
|---|---|---|---|---|---|
| A01 | T02 | 新 new-6 | OOOOO | OOOOO | OOOOO |
| A02 | T02 | 新 pk | OOOOO | OOOOO | OOOOO |
| A03 | T01 | 新 a3 | OOOO | OOOO | OOOO |
| A04 | T02 | 新 new-5 | OOOOH | OHOOH | OOOOO |
| A05 | T02 | 旧 pk | OOOOO | OHOOO | OOOXO |
| A06 | T01 | 新 pk | OOHO | OOHO | OOXO |
| A07 | T01 | 旧 pk | OOXO | OOXO | OXXO |
| A08 | T02 | 新 pk | OOOOO | OOOOO | OOOXO |
| A09 | T02 | 旧 pk | OOOOO | OOOOO | OOOXO |
| A10 | T02 | 旧 pk | OOOOO | OOOOO | OOOXO |
| A11 | T02 | 新 new-4 | OOOOO | OHOOO | OOOOO |
| A12 | T01 | 新 pk | OOOO | OHOO | OXOO |
| A13 | T02 | 旧 base | OOOOO | OOOOO | OOOOO |
| A14 | T02 | 新 b1 | OXOOO | OXOOO | OXOOO |
| A15 | T01 | 新 pk | OOHO | OOHO | OOHO |
| A16 | T01 | 旧 pk | OXXO | OXXO | OXXO |
| A17 | T01 | 旧 pk | OOXO | OOXO | OOXO |
| A18 | T02 | 新 pk | OXOOO | OXOOO | OXOOO |
| A19 | T01 | 旧 base | OOXO | OXXO | OXXO |
| A20 | T01 | 新 b1 | OOHO | OOHO | OXHO |

| 採点者 | T01 旧 | T01 新 | T02 旧 | T02 新 |
|---|---|---|---|---|
| cafebabe | 0/4 | 2/5 | 4/4 | 4/7 |
| opus | 0/4 | 1/5 | 3/4 | 3/7 |
| machine | 0/4 | 1/5 | 1/4 | 4/7 |

- cafebabe と opus: 91 項目中 86 一致。食い違い: A04②, A05②, A11②, A12②, A19②
- cafebabe と machine: 91 項目中 81 一致。食い違い: A04⑤, A05④, A06③, A07②, A08④, A09④, A10④, A12②, A19②, A20②
- opus と machine: 91 項目中 79 一致。食い違い: A04②, A04⑤, A05②, A05④, A06③, A07②, A08④, A09④, A10④, A11②, A12②, A20②

(表の値は「全項目 O の回答の数 / 回答の数」。)

## 所見(cafebabe の解釈)

1. 別モデルとの食い違いは 5 項目で、すべて②、すべて **cafebabe のほうが甘い**。読み直すと、A05・A11(因果の文が無い)、A12
   (provider の組に触れていない)は別モデルが正しいと考える。A19(「provider 三点セット」)は境目。A04 は cafebabe も境目としていた。
2. 厳しい採点でも向きは変わらない。T01 は新構造がわずかに良く(旧 0/4、新 1/5)、T02 は新構造が悪い(旧 3/4、新 3/7)。
   T01 の新構造の利点は、cafebabe の採点より小さい。
3. 機械の採点は、語そのものを問う項目(T01 ①④、T02 ①③)では 3 者が一致した。言い換えがある項目(T02 ④、因果、「避ける」)では
   外れる。**機械は語の項目に限るのがよい。**
4. 限界: 出典を伏せても `reported`・`normative` などの語で構造は推測できる。別モデルは同じ会社のモデルで、実行は 1 回。

## 基準の確定と、確定後の値(2026-12-04、hfu さんの承認)

②の基準(因果の文は必須。「provider 三点セット」は可)を当てると、食い違った 5 項目は、A04・A05・A11・A12 が H、A19 が O になる。
全項目 O の回答の数は、**T01: 旧 0/4、新 1/5。T02: 旧 3/4、新 3/7。** 今後の基準線は、この値で読む(旧構造の T02 も、
全問 pass ではなくなった)。割合で見ると、T02 の新構造(3/7)は、旧構造(3/4)を下回ったままである。

