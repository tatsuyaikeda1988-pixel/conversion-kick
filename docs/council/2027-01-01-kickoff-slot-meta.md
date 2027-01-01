# Council Report: kickoff slot + meta wording

- Date: 2027-01-01
- Request: スロットをもっと動的に。全体のメタ漏れ（特にショットのバー稼働・「針」）を直す。
- Change type: UI / presentation / wording
- Evidence inspected: 現行 index.html の表示文字列監査（「針」22行、「バーあり／なし」計35行、「キックバー」8行、「位相」を含む説明文）。詳細は協議メモ（常任28人＋ゲスト2人）。

## Council result

- Score: 現行57/100 → 推奨仕様88/100見込み（条件付き採用）
- Main findings:
  - 「バー」はラグビーではクロスバーのこと。「バーなし」がクロスバー無しと読めるため全廃し、「蹴り方：安定／真ん中狙い」に改名。記録も追随。
  - 画面に見える物だけを世界観の言葉にし、見えない内部状態（針・位相・抽選中・候補）に名前を付けない。操作動詞は平易なまま統一（上へはらって蹴る）。
  - スロットはキックオフ演出（助走→キック→空中で入れ替わり→全員同時着地・開示、約2.15秒）。1人ずつ止める順番演出・止めるボタン・ニアミス・レア表示は禁止。
  - 他人の選択は全員が決まるまで伏せ、全員決定後に一斉に開く。
  - アイテム→装備、旧ルール→以前の蹴り方、ランダム→寄せ集め／天候まかせ等、記録名を設定名と一致させる。
- Dissent or unresolved points: 「芯あわせ」案は蹴る位置と混同するため不採用。
- Recommended implementation: 上記すべて。説明は全モード同文型で「はらい始めた位置で決まる」を明記。HUDは目盛り中央に集約し下部ヒントの重複を消す。診断は原因に関係する最大2本。
- Explicitly not doing: 仕組み・数値・保存形式の変更。候補の確定タイミングや公平条件は現行どおり。

## Common-sense gate

| Test | Pass/Fail | Evidence |
|---|---|---|
| Harder choice pays more | Pass | 真ん中狙いは真ん中で一番強く、安定は最大に届かないと明記 |
| Primary action/information first | Pass | HUD中央に状態を集約 |
| Choices exclude each other | Pass | 安定／真ん中狙いの2択のまま |
| Player can see help/harm | Pass | 左右は曲がりやすく弱いと説明・左右表示維持 |
| Rarity survives its rate | Pass | レア表示なし、金色は選んだ印専用 |
| Event can fail if ignored | Pass | 演出は止められず全員同時 |
| Every word/symbol parses | Pass | 針・位相・バーあり／なしをプレイヤー向け文言から全削除 |
| Situation is coherent | Pass | キックオフの助走→キック→着地 |
| Sequence/causality is correct | Pass | はらい始めた位置で決まると明記 |
| Wording promises only what code does | Pass | 候補は演出前に確定、演出は表示のみ |
| Acquisition invariant preserved | Pass | 保存キー・記録の分離は不変 |
| Exact specified form preserved | Pass | 推奨仕様どおり実装 |

## Approval needed

- Decision requested from owner: 推奨仕様での実装可否

## Addendum 2027-01-02: HUD wording removal
- Kei: 「バーの、真ん中で上へ払うとかいらないでしょ」
- 真ん中狙い稼働中のHUD指示文（「真ん中で上へはらう」「指を置くと目盛りが動く」「離すと蹴る」等）を全モードで非表示化。目盛り中央表示は「真ん中！／中央寄り／右寄り／左寄り」の位置表示のみ残す。結果診断は「次は真ん中を捉えて、もっと伸ばす」に変更。仕組み・数値は不変。
