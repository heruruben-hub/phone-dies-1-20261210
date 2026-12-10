# Phone Dies at 1%: One-Line Joke

A tiny Python program (standard library only) that writes one funny line
about the moment a phone hits 1% battery to `/output/entry.txt`.

The line:

> At 1%, I become a hostage negotiator: 'Phone, stay with me — one last text and I'll delete 4,000 screenshots.'

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

If `/output` is not writable (for example, when testing locally), the
program falls back to writing `output/entry.txt` in the current directory
instead of crashing.
