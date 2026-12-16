#!/usr/bin/env python3
"""Claude Code 用の正本（CLAUDE.md、.claude/agents/）から GitHub Copilot 用のファイルを作る。

正本を直したら、このスクリプトを実行して .github/ を作り直す:
    python3 scripts/build_copilot.py
Skill（.claude/skills/）は Copilot もそのまま読み込むため、コピーしない。
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_AGENTS = ROOT / ".claude" / "agents"
OUT = ROOT / ".github"
OUT_AGENTS = OUT / "agents"
NOTE = "<!-- 自動生成：scripts/build_copilot.py。直接編集せず、正本（{src}）を直して再生成すること。 -->\n"

# Claude Code のツール名 → Copilot のツールの別名
TOOL_MAP = {
    "Read": "read", "Glob": "search", "Grep": "search",
    "Write": "edit", "Edit": "edit",
    "WebSearch": "web", "WebFetch": "web",
    "Bash": "execute",
    "Skill": None,  # Copilot は Skill を自動で読み込むため指定しない
}

# CLAUDE.md の言い回しを Copilot 向けに置き換える
TEXT_MAP = [
    ("（このメインセッション）", "（メインの Copilot エージェント）"),
    ("メインセッション", "メインの Copilot エージェント"),
    ("`.claude/agents/`", "`.github/agents/`"),
    ("`.claude/skills/`", "`.claude/skills/`（Copilot も読み込む）"),
    ("サブエージェント", "カスタムエージェント"),
]


def split_front(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    meta = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        meta[k.strip()] = v.strip()
    return meta, m.group(2)


def build_agents():
    OUT_AGENTS.mkdir(parents=True, exist_ok=True)
    for old in OUT_AGENTS.glob("*.agent.md"):
        old.unlink()
    for src in sorted(SRC_AGENTS.glob("*.md")):
        meta, body = split_front(src.read_text(encoding="utf-8"))
        tools = []
        for t in [x.strip() for x in meta.get("tools", "").split(",") if x.strip()]:
            alias = TOOL_MAP.get(t, t.lower())
            if alias and alias not in tools:
                tools.append(alias)
        front = (
            "---\n"
            f"name: {meta['name']}\n"
            f"description: {meta['description']}\n"
            f"tools: [{', '.join(repr(t) for t in tools)}]\n"
            "---\n"
        )
        dst = OUT_AGENTS / f"{meta['name']}.agent.md"
        dst.write_text(front + NOTE.format(src=f".claude/agents/{src.name}") + body, encoding="utf-8")
        print("wrote", dst.relative_to(ROOT))


def build_instructions():
    text = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    for a, b in TEXT_MAP:
        text = text.replace(a, b)
    text = text.replace("# 広報AI組織", "# 広報AI組織（GitHub Copilot 版）", 1)
    extra = (
        "\n## Copilot で使うときの補足\n"
        "- 役職は `.github/agents/` のカスタムエージェント。メインのエージェントが役職に任せられない環境では、"
        "利用者が工程ごとにエージェントを選んで切り替える（例：writer → editor → auditor）。\n"
        "- Skill は `.claude/skills/` にあり、Copilot も読み込む。\n"
        "- ゲートでの人間の承認は、チャットでの明示の返事でもらう。\n"
    )
    dst = OUT / "copilot-instructions.md"
    dst.write_text(NOTE.format(src="CLAUDE.md") + text + extra, encoding="utf-8")
    print("wrote", dst.relative_to(ROOT))


if __name__ == "__main__":
    build_agents()
    build_instructions()
