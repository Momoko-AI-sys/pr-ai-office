# pr-ai-office（広報AI組織）

広報担当（人間）が、Claude Code の「AI社員」に広報の仕事を依頼するためのリポジトリ。
Skill v5.1 をもとにしている。

## 使い方
1. claude.ai/code（Web版）、Claudeアプリ、またはデスクトップアプリで新しいセッションを始める。始めるときに、このリポジトリを選ぶ。
2. 普通の言葉で依頼する。広報以外の一般的な仕事（メール下書き、要約、集計、翻訳など）も頼める。プレスリリースなら、例えば「〇〇についてプレスリリースを作って。資料は cases/〇〇/source-v01.md」。
3. メインのセッションが「進行管理」として依頼を4区分（A 公表物／B リサーチ／C 広報の軽作業／D 一般業務）に分け、A・B は役職エージェントに振り分ける。ゲート①（企画承認）とゲート②（最終承認）では、人間に承認を求める。
4. 成果物は workspace/ に保存される。残したい成果物は、セッションを終える前に保存（push）してもらう。

## 構成
| 場所 | 中身 |
|---|---|
| CLAUDE.md | 運用ルール（体制・進行管理の役割・ゲート） |
| .claude/agents/ | 役職エージェント6役（writer 広報担当、editor 編集担当、auditor 監査担当、cco CCO、researcher リサーチ担当、report-designer 資料担当） |
| .claude/skills/ | Skill 20本（v5.1の13本＋v5.1に無いv4の7本） |
| context/ | 共通の前提ファイル（pr-context.md） |
| references/ | 品質基準（v5・v4）、工程（v4）、記録の形式、技術発表テンプレート、参考例 |
| templates/research/ ・ scripts/ | リサーチの記録の空テンプレートと構造チェック用スクリプト |
| cases/ | 案件ごとの確定資料 |
| workspace/ | 成果物（plan/ 企画、draft/ 原稿、review/ 審査、research/ 調査、report/ 報告書） |

## GitHub Copilot で使う場合
`docs/COPILOT.md` を参照。Copilot 用のファイル（`.github/`）は `python3 scripts/build_copilot.py` で正本から作る。

## メモ
- context/pr-context.md と cases/PILOT-T01 は、パイロット用の架空データ（北辰建設（仮称））。本番前に、実際の前提ファイルを作り直すこと。
- 評価シートと想定回答は、このリポジトリに置かない。
