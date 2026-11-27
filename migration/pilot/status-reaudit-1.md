# status-reaudit-1(別の文脈のエージェントの出力そのまま、2026-11-27)

## 再監査の結果(miso/cafebabe.md・miso/open-mct.md、読み取りのみ)

`- summary:` 行があるのは open-mct.md の 4 オブジェクトだけです(cafebabe.md には 0 件)。4 件とも抜き書きは verbatim でした。問題は、どの文を抜いたかの選び方にあります。

### A. summary の抜き書き

| file | path | verdict | reason |
|---|---|---|---|
| open-mct.md | /interpretations/open-mct/limits-and-criteria | PROBLEM(軽度) | 引用は本文 l116-117 と一致します(改行の差だけ)。ただし、`derived` で「以下は推論を含む」「基準は案」とあるオブジェクトから訂正の 1 文だけを抜いているため、単独で読むと「正しくは…」という断定的な事実の主張に見えます。また、このオブジェクトの主題(限界・選ぶ基準(案)・反実仮想なし)が抜けているので、「まず summary を読む」読者は t10 の④を落とします。 |
| open-mct.md | /patterns/open-mct/plot-telemetry-unresolved | PROBLEM(軽度) | 3 文とも本文 l256・l255・l251 と一致します(`**` の差だけ)。ただし最後の「対策:…domain値を先に…」を単独で読むと、Plot が描画されない問題の解決策に見えます。本文では、これは `getXVal` エラーへの対策にすぎず、順序を直しても最小再現では描画されなかったとあり、「この節は未確定として扱うこと。」という肝心の文が抜けています。 |
| open-mct.md | /patterns/open-mct/time-system-required | OK | 2 文とも l333-335・l337 と一致します(コードスパン内の改行と `**` の差だけ)。`verified:` の範囲(最小ページでの再現)を超える主張もありません。ただし「次を呼ぶ」が指すコード(`setTimeSystem('utc')`・`setMode('fixed',…)`)が抜き書きに入っていないため、summary だけでは対処を答えられません。 |
| open-mct.md | /patterns/open-mct/version-selection | OK | 2 文とも l459-462 と一致し、日付つきの訂正なので、`volatile`・freshness 2026-10-20 と見合っています。「上の「…」」が本文を指す点だけは、単独で読むと参照先がありません。 |

### B. normative のオブジェクト

| file | path | verdict | reason |
|---|---|---|---|
| cafebabe.md | /system-record/vocabulary | PROBLEM(軽度) | 承認者と日付(hfu さん、2026-11-27)はあります。ただし承認範囲が「6 語の維持と下の 2 点の追加」に限られ、`- verified:` を書く義務、`see-also`・`generality`・`evidence`・`renamed-from` の各欄の定義が承認範囲に入るのかが読み取れません。根拠の STATUS-2026-11-27 は、この 2 ファイルの外にあります。 |
| cafebabe.md | /authorities/source-precedence | PROBLEM | 規則 3 には日付がありません。規則 1・2 の日付も「hfu さん経由で dwg7 チャットから共有」された日で、hfu さんがこの文面を承認した日ではありません。本文自身が「この 3 規則をこの形にまとめたのは cafebabe」と書いており、規則 1 の「食い違いをここに記録する」などの言い回しには承認の記録がありません。J3 の「書けないものは normative にしない」を満たしていません。 |
| cafebabe.md | /authorities/private-repository-information | PROBLEM(軽度) | 承認者と日付(2026-09-09、D19)はあり、中核部分は正当です。ただし、承認の記録がない「第三者」の行(2026-09-13)が同じオブジェクトの中に印なしで並んでいるため、この行を読む人には normative に見えます。cafebabe.md には mixed-status の一覧もありません。 |

open-mct.md に `normative` のオブジェクトはありません。

### C. ラベルを変更したオブジェクト

| file | path | verdict | reason |
|---|---|---|---|
| cafebabe.md | /system-record/agent-contract | OK | 承認の記録がない取り決めなので、J3 のとおり `derived` で、その理由も明記されています。 |
| open-mct.md | /system-record/agent-contract | OK | ラベルは正当です。ただし l29 の「まず summary を読み、必要なら本文」は D の問題の原因になっています(下記)。 |
| cafebabe.md | /system-record/vocabulary | PROBLEM(軽度) | B のとおり、承認範囲がオブジェクト全体を覆っていません。 |
| cafebabe.md | /authorities/source-precedence | PROBLEM | B のとおりです。`- approved:` の要件(承認者と日付)を満たしていないので、normative でなく derived とするか、規則ごとに承認元の原文を引くべきです。 |
| cafebabe.md | /authorities/private-repository-information | PROBLEM(軽度) | B のとおり、承認済みの部分と承認のない部分が混ざっています。 |
| cafebabe.md | /themes/open-mct | OK | cafebabe が作った案内なので `derived` は J3 どおりです。 |
| cafebabe.md | /themes/local-dev-pitfalls | OK | 同上です。旧構造の文は「そのまま」と明示されています。 |
| open-mct.md | /system-record/history/split-2026-09-08 | OK | cafebabe 自身の過去の記録で、確かめ直していないので `reported` は J3 どおりです。ただし本文の相対リンク(`open-mct-object-model.md` など)は、miso/ から辿ると切れています。 |
| open-mct.md | /sources/contributing-projects | OK(条件付き) | 「最終確認なし」と正直に書き、現行の版は version-selection を参照させています。ただし `reported, volatile` という 2 語の併記は vocabulary に定義がありません。表の sas0 行(`4.3.0-rc1`)にも、その場には訂正の印がありません。 |
| open-mct.md | /patterns/open-mct/version-selection | OK | `volatile`・freshness・`verified:` の範囲が明記されています。本文前半の旧記述と「暫定的な指針」(誰の判断か不明)が混ざっている点は、mixed-status に挙がっています。 |
| open-mct.md | /inventory/volatile | OK(軽度の注記) | 中身は正確です(volatile は 2 件)。ただし「最終更新 2026-11-14」は、11-27 のラベル変更より古い日付です。また、cafebabe 自身の案内なのに `derived` でなく `volatile` で、/themes/… の扱いと揃っていません。 |
| open-mct.md | /inventory/unverified-implications | OK | `open` は妥当です。「reported はすべて cafebabe が確かめていない」は J3 と整合します。 |
| open-mct.md | /inventory/mixed-status | OK(軽度の注記) | 「監査の指摘」と出典は明示しています。ただし網羅的ではありません。tree-is-not-dag、provider-structure、request-subscribe などは `reported` ですが、本文に cafebabe の「現時点の結論」「傾向」(derived 相当)を含みます。読者が一覧を全数と受け取るおそれがあります。 |

### D. 読み方の規則は、誤った summary に本文を上書きさせるか

open-mct.md の /system-record/instance l17-18 は、「summary は本文からの抜き書きで、本文より新しい情報は持たない」としています。summary に本文より強い権威はなく、形式上は本文が優先です。ただし、実際には次の 3 点で、まだ summary が本文の代わりになりえます。

1. 「食い違えば本文(末尾の訂正)が優先する」と明文で書いていません。
2. agent-contract l29 の「まず summary を読み、**必要なら**本文と訂正を読む」が、summary だけで答えを終えることを許しています。`open` や `derived` のオブジェクトでも同じです。そのため、verbatim でも選び方の偏った抜き書き(A の 2 件)は、事実上本文に代わって答えになります。
3. summary が verbatim かどうかを読む側が確かめる手順がありません。

提案は次のとおりです。「summary と本文が食い違えば本文が優先」と明記し、status が `open`・`derived` のときは summary だけで答えないこと、と書き足します。

### そのほか、確かさについて読者を誤らせうる点

- **オブジェクトをまたぐ訂正が規則に乗っていません(重要)。** /patterns/open-mct/bootstrap-pitfalls の本文末尾は、今も「無害なコンソールエラー」「ローカル検索インデクサの既知の癖」「'start' は原因不明」で終わっています。実際には `verified` の /patterns/open-mct/time-system-required が、これを設定漏れと訂正しています。しかしそのつながりは `see-also`(案内のみで、主張ではない)だけです。「新しい結論は本文の末尾にある」という規則に従う読者は、古い結論で答えてしまいます。
- open-mct.md の /system-record/instance l15-16 にある語彙の要点には、J3 の追加が反映されていません(自分の記録は reported、案内は derived、`approved:` が必須)。このファイルだけを持ち出すと、これらの規則が失われます。
- cafebabe.md の /system-record/instance l12「cafebabe が確かめたものは verified、それ以外は reported」は二分法です。vocabulary の 6 語(derived・normative・volatile・open もある)と食い違います。
- /interpretations/open-mct/strengths(derived)の本文は、断定調です(「寸分違わず」「実証そのもの」「相互運用性が確認できた」)。また「3 プロジェクト」という数え方も、今は 8 件あるので古くなっています。summary もないため、本文だけを読むと解釈が事実に見えます。
- /patterns/open-mct/time-system-required の title「原因は…設定漏れだった」は、一般的な因果として断定しています。本文では、mapterhorn-monitor と kikimimi への含意は未検証で、sas0 D74 との食い違いも未解決です。
