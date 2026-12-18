# The Funniest Excuse for Being Late to Work

[![make.fun](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/WaterRainCat/latework-safe-place/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/WaterRainCat/latework-safe-place/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

> Sorry I'm late — I put my keys in a 'safe place' last night, and this morning that safe place refused to disclose its location.

Everyone has hidden something in a "safe place" so safe that even they
cannot find it again, so the joke lands instantly — no traffic, no dog,
no elaborate story. The twist is treating that safe place like a witness
under interrogation: it *refused to disclose* its location, as if your
own kitchen drawer had hired a lawyer. It stays sayable to a real boss
because it is honest about the actual failure (you misplaced your keys),
takes the blame with a smile, and is over in one breath before anyone
has to decide whether to be annoyed.

## Run

```bash
python3 main.py
```

This writes the excuse (one line, UTF-8) to `/output/entry.txt`,
creating the directory if needed. If `/output` is not writable, the
program falls back to `entry.txt` in the current directory and says so
on stdout. To choose the destination yourself:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

After writing, the program reads the file back, verifies it matches,
and prints the sentence with its character and word counts.

### Validation rules

Before writing anything, `main.py` checks that the excuse is:

- a single line (no newline characters),
- between 1 and 160 characters long,
- free of leading/trailing whitespace,
- ended by terminal punctuation (`.`, `!`, or `?`),
- exactly one sentence — no terminal punctuation hiding inside it,
- at least three words long.

Every failure raises an error that includes the actual count or
position found, so a broken edit is easy to diagnose.

## License

MIT
