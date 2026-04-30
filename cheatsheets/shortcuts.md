# Claude Code — Shortcuts & Commands Cheatsheet

---

## Keyboard Shortcuts

| Action | Mac | Linux/Windows |
|--------|-----|---------------|
| Submit message | `Enter` | `Enter` |
| New line in input | `Shift+Enter` | `Shift+Enter` |
| Cancel running task | `Escape` | `Escape` |
| Clear conversation | `/clear` | `/clear` |
| Previous command | `↑` | `↑` |

---

## Built-in Slash Commands

| Command | What it does |
|---------|-------------|
| `/help` | Show all available commands |
| `/clear` | Clear the current conversation |
| `/compact` | Summarize conversation to save context window |
| `/context` | Show current context window usage |
| `/cost` | Show token usage and cost for this session |
| `/model` | Switch Claude model |
| `/vim` | Toggle vim keybindings |
| `/config` | Open settings |
| `/review` | Run a code review on current changes |
| `/init` | Generate a CLAUDE.md for the current project |

---

## Modes

| Mode | How to activate | Best for |
|------|----------------|----------|
| **Normal** | Default | General tasks with approval prompts |
| **Auto-accept** | `--dangerously-skip-permissions` or via settings | Trusted environments, fast iteration |
| **Plan mode** | `/plan` or ask "make a plan first" | Complex tasks before writing code |

---

## CLI Flags (when launching `claude`)

```bash
claude                        # Interactive mode
claude "do X"                 # One-shot task
claude --model claude-opus-4-7   # Use a specific model
claude --no-stream            # Disable streaming output
claude --output-format json   # Get JSON output (for scripting)
claude -p "prompt"            # Pass prompt via flag
```

---

## Creating a Custom Slash Command

1. Create a file: `.claude/commands/my-command.md`
2. Write your prompt inside the file
3. Use it as `/my-command` in Claude Code

Example — `.claude/commands/standup.md`:
```
Generate a daily standup update based on recent git commits.
Format: Yesterday / Today / Blockers. Keep it under 5 bullet points total.
```

---

## CLAUDE.md Tips

Put `CLAUDE.md` in your project root to give Claude persistent context:

```markdown
# My Project

## Stack
- Python 3.12, FastAPI, PostgreSQL

## Conventions
- Use snake_case for variables
- All endpoints return JSON with {data, error} shape

## Commands
- Run tests: pytest
- Start server: uvicorn main:app --reload
```

---

## Model Quick Reference

| Model | ID | Best for |
|-------|----|----------|
| Opus 4.7 | `claude-opus-4-7` | Complex reasoning, hard tasks |
| Sonnet 4.6 | `claude-sonnet-4-6` | Everyday coding, balanced speed/quality |
| Haiku 4.5 | `claude-haiku-4-5-20251001` | Fast, cheap, simple tasks |
