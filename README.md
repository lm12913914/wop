# wop
Work on Principles Only, with Ai Agents

## Skills 同期

このリポジトリが skill の **単一の正 (source of truth)** です。

```
.claude/skills/<name>/SKILL.md   <- ここに置く（name はフォルダ名と一致必須）
scripts/sync_skills.py           <- Claude chat への同期スクリプト（stdlib のみ）
.claude/skills/.skill-ids.json   <- skill 名 -> Claude 上の skill_id（自動生成・追跡）
```

### 3つの同期先

| 同期先 | 仕組み | 操作 |
|---|---|---|
| **Claude Code**（このワークスペース） | `.claude/skills` を自動読込 | `git pull` するだけ |
| **GitHub repo** | このリポジトリ自体 | `git add/commit/push` |
| **Claude chat**（claude.ai） | Skills API（git連携なし） | `python scripts/sync_skills.py push` |

> Skills API は読み取りがメタデータのみ。chat 側の本文はダウンロードできないため、
> 取り込み（import）は常に「ファイルをこのリポジトリへ入れる」方向で行う。

### 使い方

```bash
# 既存 skill フォルダ / zip をリポジトリへ取り込む
python scripts/sync_skills.py import ~/some/skill-folder
python scripts/sync_skills.py import ./bundle.zip --name my-skill

# Claude chat へ push（初回 create、以降は自動で新バージョン）
export ANTHROPIC_API_KEY=sk-...
python scripts/sync_skills.py push            # 全 skill
python scripts/sync_skills.py push my-skill   # 個別

# chat 上の skill 一覧（メタデータ）
python scripts/sync_skills.py list

# 全プロジェクトで使えるよう ~/.claude/skills へシンボリックリンク
python scripts/sync_skills.py link
```

典型フロー: `import` → `git commit && push` → `python scripts/sync_skills.py push`。
