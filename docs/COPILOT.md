# GitHub Copilot で使う方法

このリポジトリは、Claude Code と GitHub Copilot の両方で同じAI組織を使えるようにしてある。
正本は Claude Code 用のファイル。Copilot 用のファイルは、そこから自動で作る。

## ファイルの対応
| 中身 | Claude Code（正本） | GitHub Copilot |
|---|---|---|
| 運用ルール | `CLAUDE.md` | `.github/copilot-instructions.md`（自動生成） |
| 役職（6役） | `.claude/agents/*.md` | `.github/agents/*.agent.md`（自動生成） |
| Skill（20本） | `.claude/skills/<名前>/SKILL.md` | 同じフォルダを Copilot も読み込む（コピー不要） |
| 前提・参考資料・テンプレート | `context/`、`references/`、`templates/` | 共通 |

## 直したとき
1. 正本（`CLAUDE.md`、`.claude/agents/`）を直す。
2. 次のコマンドで Copilot 用のファイルを作り直す。
   ```
   python3 scripts/build_copilot.py
   ```
3. 両方を一緒に保存（commit・push）する。`.github/` のファイルは直接編集しない。

## 別のリポジトリで使う場合
配布用zip（`pr-ai-office-copilot.zip`）の中身を、そのリポジトリのルートに展開する。
`context/pr-context.md` は架空の会社（北辰建設（仮称））のままなので、最初に pr-context Skill で作り直す。

## Claude Code との違い（導入時に確認すること）
- **役職への振り分け**：Claude Code では進行管理が役職エージェントを自動で呼ぶ。Copilot では、環境によっては利用者がチャットのエージェント選択で役職を切り替える必要がある（writer → editor → auditor の順など）。
- **ツール名**：役職ファイルの `tools` は Copilot の別名（read／edit／search／web）に置き換えてある。Copilot の版によって名前が違う場合は `scripts/build_copilot.py` の `TOOL_MAP` を直す。
- **モデル**：Claude Code 用の `model: sonnet` の指定は外してある。Copilot 側の設定でモデルを選ぶ。
- **Web取得**：リサーチ担当の Web 取得が使えるかは、Copilot の環境（ネットワーク設定）による。パイロットでは、公式サイトの一覧を取りに行けないことがあった。
- **Skill の読み込み**：Copilot が `.claude/skills/` を読み込むかは、使う Copilot の版と設定で確認する。読み込まない場合は `.github/skills/` にコピーする（そのときは二重に読み込まれないよう、片方だけにする）。
