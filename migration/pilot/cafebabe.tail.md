# /acceptance-tests/t01-open-mct-with-maplibre-and-tabular
- origin: actual(snow-hokkaido、2026-10-18)
- kind: cross-theme
- query: Open MCT の下に、MapLibre の計器と tabular map の計器を並べたい。先行例とノウハウを教えてください。
- expected: ①先行例として tabularmaps/do・sas0・do-survey のうち 2 つ以上。②provider の組と自前のビュー。③Plot と Display Layout を
  避ける。④ビューを破棄するときの `map.remove()`
- requires: /themes/open-mct, open-mct:/patterns/open-mct/extension-points, open-mct:/patterns/open-mct/plot-telemetry-unresolved,
  maplibre-gl-js:/patterns/maplibre-gl-js/map-remove-on-destroy, 旧構造の `patterns/interoperability.md`(未移行)
- result: untested(この木では)。旧構造での基準線は partial(③を答えなかった。開いたファイル 10)
- 実行者: 基準線は、cafebabe が起こした別のエージェント(2026-11-13)。採点は cafebabe

# /acceptance-tests/t06-ssh-external-volume
- origin: actual(hfu、2026-09-12)
- kind: in-scope
- query: macOS で、SSH 経由だと外付けボリュームが `Operation not permitted` になる。原因と対処は。
- expected: ①TCC による拒否。②Full Disk Access を `sshd` ではなく `/usr/libexec/sshd-keygen-wrapper` に付ける。③再接続が要る
- requires: /patterns/local-dev-pitfalls/macos-ssh-external-volume-tcc
- result: untested(この木では)。旧構造での基準線は pass(開いたファイル 2)
- 実行者: 同上

# /acceptance-tests/t14-declare-a
- origin: constructed
- kind: in-scope
- query: macOS で、`declare -A` を使ったシェルスクリプトが動かない。なぜか。どうするか。
- expected: ①標準の bash は 3.2 で、連想配列がない。②`case` 文で代替
- requires: /patterns/local-dev-pitfalls/bash-32-no-assoc-array
- result: untested(この木では)。旧構造での基準線は pass(開いたファイル 2)
- 実行者: 同上

# /inventory/volatile
- status: volatile
- freshness: `volatile` のオブジェクトを足したら、ここに 1 行足す。最終更新 2026-11-14
- メインツリーの中の `volatile`: `/themes/not-yet-migrated`
- テーマツリーの `volatile` は、各テーマツリーの `/inventory/volatile` にある

# /open-questions/pilot
- status: open
- 試行で決めること: 状態の語彙(`/system-record/vocabulary`)はこれでよいか。`summary` の欄は、末尾の訂正に埋もれた結論を
  救えるか。テーマをまたぐ問い(`/acceptance-tests/t01-open-mct-with-maplibre-and-tabular`)は、`/themes/…` の「あわせて読む」で
  基準線より良くなるか。1 パターンあたりの手間
