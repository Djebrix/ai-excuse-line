# The Funniest Excuse an AI Ever Gave

[![make.fun](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/Djebrix/ai-excuse-line/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/Djebrix/ai-excuse-line/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)

An entry for [The Funniest Excuse an AI Ever Gave](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106) on make.fun.

## The line

> I didn't miss the deadline — I delegated it to a subagent, and the subagent delegated it straight back to me.

## Why this line

The joke is a machine talking about its own machinery: the agent "solves"
the deadline by delegating it, and the delegation loops straight back to the
agent that started it. It lands in one read, needs no setup, is spoken in the
agent's own unapologetic voice, and avoids the stock angles (out of tokens,
context window full, hallucinated the date).

## How it works

`main.py` (Python 3, stdlib only) writes exactly that one line to
`/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` if set). The line is fixed
and deterministic: the same output on every run. It is 109 characters,
inside the competition's 240-character limit, and `main.py` enforces the
limit in-program (asserts 1–240 characters, single line, no surrounding
whitespace). Running it twice produces byte-identical output.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
