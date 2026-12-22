# raw-selector-skill

## Overview

Agent skill that moves Sony a7 II `.ARW` files into `selected/` or `discarded/` using an existing `preview/` folder.

## Repo Structure

```text
raw-selector-skill/
├── README.md              Overview and usage
├── SKILL.md               Photo selection and RAW placement rules
└── raw-script/
    ├── .python-version    Free-threaded Python version
    ├── main.py            Preview generator
    ├── pyproject.toml     Dependencies and checks
    ├── util.py            Preview helpers
    └── uv.lock            Locked versions
```

## How To Use It

Requires [uv](https://docs.astral.sh/uv/). From the repository root:

```sh
cd raw-script
uv sync
uv run main.py "/path/to/raws"
```

The first sync builds `rawpy` and needs a C/C++ compiler. The script writes `/path/to/raws/preview/`.

Give `SKILL.md` and the same folder to an agent. The skill only moves RAWs and keeps `preview/` untouched.

Checks, from `raw-script/`:

```sh
uv run ruff check .
uv run ruff format --check .
uv run mypy main.py util.py
```

## Tech Stack Used

- Free-threaded Python 3.14 and `uv`.
- `rawpy` (LibRaw), `Pillow`, and `tqdm` for previews and progress.
- `ProcessPoolExecutor`: one spawned worker process per photo.
- `ruff` and `mypy` for checks.

`rawpy` lacks free-threaded support, so the script forces the GIL off. Each worker uses one thread.
