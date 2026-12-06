# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/cholick0/python-one-line-dec6/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/cholick0/python-one-line-dec6/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

A make.fun bounty entry: one line of Python that surprises, amuses, or does
something genuinely useful when run.

## The line

```python
print(__import__('shutil').make_archive('../backup-'+__import__('datetime').datetime.now().strftime('%Y%m%d-%H%M%S'),'zip','.'))
```

Run it in any folder and it zips the whole folder — recursively, every file
and subfolder — into a timestamped backup archive in the parent directory,
then prints the archive's path. The archive lands one level up, so it never
contains itself, and the timestamped name means repeated backups never
overwrite each other. One line, no imports to set up, nothing to configure:
an instant, repeatable folder backup from the standard library alone.

## How the entry works

`main.py` is the entry program. It validates the line (a single physical
line, within the kit's 500-character gate, and valid Python) and writes it
as plain text to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`
when set, otherwise `/output`). It is silent on success.

## License

MIT — see `LICENSE`.
