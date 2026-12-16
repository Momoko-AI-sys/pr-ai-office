# 空の記録様式
- plan.jsonは設計用の例で承認記録ではない。CSVは空の記録表。使用前に案件IDと版、実際の調査セルを設定。
- gate-input.jsonは構造チェック用の要約入力。required_cell_idsは承認済みplanから実行制御が抽出し、coverage、evidence、claimsは台帳から生成。人間の承認・監査のフィールドは信頼できる制御ログから入力する（AIに生成させない）。
- CLI例：`python scripts/check_research_gate.py templates/research/gate-input.json`。空の例は意図的に不合格（exit 1）。`--stage audit` は根拠承認前の構造確認、既定の `--stage analysis` は根拠承認後の構造確認。構造の整合しか判定しない。URLの真偽、本人性、ハッシュ、実データの完全性は別途実機で確認する。
- オペレーターは案件ファイルを別領域に保存。評価者専用ファイルを検索対象にしない。
