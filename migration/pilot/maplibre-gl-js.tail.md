# /acceptance-tests/t02-maplibre-6-static-site
- origin: actual(hfu、2026-11-13)
- kind: in-scope
- query: MapLibre GL JS 6 を使った静的サイトを作る。バンドラは必要か。Web Worker の URL を正しく解決させるにはどうするか。失敗するとどう見えるか。
- expected: ①v6 は ESM 専用(UMD なし)。②ワーカー URL は `import.meta.url` から組み立てられ、バンドルすると 404。③`setWorkerUrl`。
  ④沈黙する失敗(ラスタは出る、ベクタと GeoJSON は出ない、`error` なし)。⑤6.13.0 以降はワーカーが自己完結(6.12.x 以前は shared が要る)
- requires: /patterns/maplibre-gl-js/version-by-bundler, /patterns/maplibre-gl-js/v6-worker-url
- result: untested(この木では)。旧構造での基準線は pass(開いたファイル 5)
- 実行者: 基準線は、cafebabe が起こした別のエージェント(2026-11-13)。採点は cafebabe

# /inventory/volatile
- status: volatile
- freshness: `volatile` のオブジェクトや、版に依存する記述を足したら、ここに 1 行足す。最終更新 2026-11-27
- このテーマに status が `volatile` のオブジェクトは無い。版に依存する記述を含むもの(`- freshness:` あり):
  `/patterns/maplibre-gl-js/version-by-bundler`、`/patterns/maplibre-gl-js/v6-worker-url`、`/patterns/maplibre-gl-js/zoom-levels-to-overscale-v6`

# /inventory/mixed-status
- status: open
- 1 つの状態の語で表せないもの(J1。網羅ではない): `/patterns/maplibre-gl-js/v6-worker-url`(中心は doverture の報告、追記に
  dorayaki・cvalda の報告と、cafebabe が確かめた事柄が日付つきで混ざる)

# /open-questions/unreproduced-reports
- status: open
- 再現されていない報告: `/patterns/maplibre-gl-js/vector-tile-size-under-512-hang`(zukaku)、`/patterns/maplibre-gl-js/raster-resampling-nearest-black`
  (snow-hokkaido)。未確定: `/patterns/maplibre-gl-js/overture-buildings-tile-duplicates`(cvalda)
