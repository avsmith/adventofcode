# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Structure

Solutions are organized as `{year}/day{NN}/day{NN}.py` with input files in the same directory. Input files are typically named `input.txt`, `input{NN}.txt`, or `input{day}.txt` — check each day's directory for the actual filename. Test inputs may be inline in the script or in a `test{NN}.txt` file.

## Running solutions

Solutions that use `Path("input.txt").read_text()` must be run from the day's directory:

```sh
cd 2025/day11 && python day11.py
```

Older solutions using `os.path.join(sys.path[0], ...)` can be run from anywhere:

```sh
python 2023/day05/day05.py
```

There is no build system, test runner, or linter — each puzzle is standalone.

## Code conventions

- Python 3, shebang `#!/usr/bin/env python3`
- `main(debug)` function controlled by `debug = False` in `__main__` block; toggle to switch between test and real input
- `part1()` and `part2()` as top-level functions; `main()` calls them and prints results
- File I/O: prefer `pathlib.Path(...).read_text()` over `open(os.path.join(sys.path[0], ...))`
- Caching: use `@functools.cache` or `@lru_cache` for memoization

## Common libraries

Some days have a local virtual environment (`env{NN}/`) for third-party packages. Activate with `source env{NN}/bin/activate` before running if needed.

Libraries used across solutions:
- `networkx` — graph construction and path-finding
- `pandas` / `numpy` — data manipulation
- `portion` — interval arithmetic
- Standard lib: `pathlib`, `functools`, `dataclasses`, `re`, `math`, `collections`, `itertools`
