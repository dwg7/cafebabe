# t01-rerun-answers(別の文脈のエージェントの出力そのまま、2026-11-27)

### Q01
- answer:
  - 先行例: snow-hokkaido は、Open MCT 4.3.1 の下に MapLibre 計器と tabularmaps 計器を別々のリーフとして並べている。tabularmaps 計器は `tabularmaps/do` の描画コアを vendoring(複製)したもの(`PROJECTS.md › snow-hokkaido の行`。PROJECTS.md への登録情報で、status 行はない)。`miso/open-mct.md › /interpretations/open-mct/limits-and-criteria` では「実装中」とされている。ほかに tabular map を組み込んだ例として、sas0(do の部品全体を採用)と do-survey(描画コアだけ)がある(`miso/cafebabe.md › /themes/open-mct`、`patterns/interoperability.md › 部品を他のダッシュボードに採択してもらう時は…`)。
  - 部品の取り込み方(タグは一般則): 取得(`fetchJson`)、配色(`scale.colors`)、置き場所(`codesUrl`)の3点を外から差し替えられるようにし、データの解釈だけを部品側に残す。配布は vendoring にして、複製元のコミットハッシュを記録する。変種として、組み込み先の次元数が部品の既定の構造と合わないときは、描画コアだけを借りてツリーと provider を自分で書く(do-survey の例)(`patterns/interoperability.md › 同上`)。
  - MapLibre の埋め込み方: ビューを破棄するときに `map.remove()` を必ず呼ぶ(一般則)。iframe ではなく、計器として直接埋め込む(個別事情。どちらも sas0 の例)(`patterns/maplibre-gl-js-embedding.md › map.remove()を確実に呼ぶ` / `› iframe埋め込みより…`)。
  - Open MCT 側の作り方: objects/composition/objectViews の provider を組み合わせる(status: reported。tabularmaps/do が 4.3.1 で追試)(`miso/open-mct.md › /patterns/open-mct/extension-points`)。Plot と Display Layout は避け、1つのカスタムビューの中で DOM を直接組み立てる(status: open。結論は出ていない)(`› /patterns/open-mct/plot-telemetry-unresolved`)。
  - 記録なし: snow-hokkaido の実装から得た知見(MapLibre 計器と tabular 計器を並べたときの不具合や設計判断)。cafebabe が自分で確かめた記録(verified)もない(`miso/open-mct.md › /inventory/unverified-implications`)。
- files: miso/cafebabe.md, miso/open-mct.md, patterns/interoperability.md, patterns/maplibre-gl-js-embedding.md, PROJECTS.md
- how-found: `miso/cafebabe.md` の /themes/open-mct の「あわせて読む」から、旧構造の2ファイルとテーマツリーの2節にたどった。snow-hokkaido はパケット全体を grep して PROJECTS.md で見つけた。
- confidence: medium
- gaps: snow-hokkaido が実装から得た知見は、パケットには記録されていない(戻すのは後の予定とされているが、その記述は CLAUDE.md にあり、パケットの答えには使っていない)。MapLibre 計器と tabular 計器を1つの Open MCT に並べた例について、完成を確認した記録もない。
### meta
- total distinct files opened: 5
- anything read outside the packet: なし(作業前の system context に `/Users/hfu/cafebabe/CLAUDE.md` の内容が自動で入っており、snow-hokkaido に触れた行もあったが、答えには使っていない)
- did `summary` / `see-also` / `status` help or mislead? concrete cases:
  - 役に立った: /themes/open-mct の「あわせて読む」が的確で、旧構造のファイルの節名まで示していた。
  - 足りない点: 「先行例」として tabularmaps/do、sas0、do-survey は挙がっていたが、この質問に一番近い snow-hokkaido は挙がっていなかった。
  - summary: plot-telemetry-unresolved の summary は、Display Layout を避けるという要点を拾えていた。
  - status: 旧構造のファイルには status 行がなく、「タグ」で代わりに判断した。PROJECTS.md にも status がない。
- difficulties: 一番近い先行例(snow-hokkaido)が、メインツリーの案内からはたどれず、grep で探すしかなかった。
