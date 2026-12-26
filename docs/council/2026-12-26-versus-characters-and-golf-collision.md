# Council Report: versus characters and golf collision plan A

- Date: 2026-12-26
- Request: 人型の2dモデルを使って、対人戦にもキャラ使えるようにして／ゴルフのオブジェクトの当たり判定ないのがある。少なくとも牛はなかった
- Change type: design / UI / presentation / mechanics / verified bug fix
- Evidence inspected: conversion-kick-humanoid-versus-council-2026-12-26.md、conversion-kick-golf-collision-audit-2026-12-26.md（branch golf-mode-hierarchy、commit ee80261 の版を対象）

## Council result

- Score: 人型・対人戦の収束案 84.6点。ゴルフ当たり判定は推奨案A（描画寸法に判定を合わせる）
- Main findings:
  - 人型ラグビー選手8人を既存Canvasドット絵方式で新設し、既存の動物・ロボット・骸骨8体も対人戦で選択可能にする（合計16体、同キャラ可、性能差なし）
  - 1P白／2P橙のアクセント・足元リング・名前札・スコア表色で見分ける。ゴルフは待つ側も自分のボール横、的あては番の選手のみ＋相手小窓
  - 動く牛 cow2 は描画幅2.80mに対し判定横幅2.20mで左右各0.30mが無判定。同型のずれが動的スプライト全般、静的障害物、装飾固体、地形2件にあった
- Dissent or unresolved points: Keiが当たらなかった牛のホール・高さは未特定。ビルボードの画面上幅はカメラ角度で変わるため実機確認が必要
- Recommended implementation: 両案とも報告書どおり全部実装。安全窓を再計算し、40%を切る場合は判定を縮めず周期・位相・移動範囲で調整
- Explicitly not doing: CPU性能の対人への持ち込み、対人結果のCPU記録への混入、パー・セーブ形式の変更、記録分離、動物の soft 解除、easyRemove/hardAdd の付け替え、説明文の追加、外部アセット追加

## Common-sense gate

| Test | Pass/Fail | Evidence |
|---|---|---|
| Harder choice pays more | Pass | 対人キャラは見た目のみで性能差なし。判定拡大は見た目一致で、動物は soft のまま |
| Primary action/information first | Pass | 選択シートは上段1P・下段2P・下部プレビューと開始が常に見える。番の選手と白／橙がボール横で読める |
| Choices exclude each other | Pass | 人型／どうぶつタブで16体を分け、同キャラ選択も許可 |
| Player can see help/harm | Pass | 判定は絵の実寸・影・足元リングと一致。直径0.15m未満の竿・鎖・ケーブルのみ判定なし |
| Rarity survives its rate | Pass | 安全窓を全動的オブジェクトで再計算。牛・ドラゴン・トロッコ等は0.70以上で周期調整不要 |
| Event can fail if ignored | Pass | 判定拡大後も安全窓40%基準を維持（風車は変更前後とも箱近似では0で、回転する帆は下・横・上を抜けられる） |
| Every word/symbol parses | Pass | 名前・1P/2P・白／橙を併記し、名前だけに頼らない |
| Situation is coherent | Pass | 番の選手がボール左後方に立ち、助走・キック・結果の差分を持つ |
| Sequence/causality is correct | Pass | 選択→番交代→構え→助走→キック→半透明化→結果ポーズの順 |
| Wording promises only what code does | Pass | 説明文は追加していない |
| Acquisition invariant preserved | Pass | 旧セーブ互換（任意キー追加のみ）。既存記録は保持 |
| Exact specified form preserved | Pass | 単一HTML・外部アセットなしを維持 |

## Approval needed

- Decision requested from owner: 人型8人＋既存8体の両方採用か、当たり判定は推奨案Aを全部直すか
