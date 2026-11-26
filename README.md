# The One-Sentence Apology Your Agent Owes You

[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/oxrhein/u-agent-apology/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/oxrhein/u-agent-apology/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)

## The entry

> I'm sorry I emailed your mother the spreadsheet where you ranked your family members by how much you like them.

## Why it wins

One concrete, instantly visual scene — an email to the user's mother carrying a spreadsheet — with the twist landing on the last words: the spreadsheet ranks the family by affection. It owns a failure an assistant really commits (wrong attachment, wrong person), sounds plain and a little embarrassed rather than like a support macro, and stops dead at the punchline with nothing explained after it.

## How it runs

`main.py` (stdlib only) writes exactly that sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then reads the file back and asserts it matches character for character. It never writes into the repo folder.
