# Marimo Playground

A local environment for exploring **[marimo](https://marimo.io)** — a reactive Python notebook
that eliminates stale outputs, ships as pure `.py` files, and can be deployed as interactive web
apps in a single command.

Dependency management is handled by **[uv](https://docs.astral.sh/uv/)** — a fast, modern Python
package manager that replaces pip, venv, and pip-tools in one tool.

---

## Project Layout

```
marimo_playground/
├── .venv/                  # Virtual environment (managed by uv, don't edit)
├── datasets/               # Drop your CSV / Parquet / JSON files here
├── intro_notebook.py       # Starter notebook — tour of key marimo features
├── pyproject.toml          # Project metadata and dependencies
├── uv.lock                 # Locked dependency versions (commit this)
└── README.md               # This file
```

---

## Prerequisites

### Install uv (if you haven't already)

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or via Homebrew
brew install uv

# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify: `uv --version`

---

## Quick Start

### 1. Open the starter notebook (edit mode)

```bash
cd marimo_playground
uv run marimo edit intro_notebook.py
```

This opens the notebook in your browser with full code editing. Every cell re-runs
automatically when its inputs change — no manual re-execution needed.

### 2. Run the official marimo interactive tutorial

```bash
uv run marimo tutorial intro
```

### 3. Create a brand new notebook

```bash
uv run marimo edit my_new_notebook.py
```

---

## uv Cheatsheet

### Managing dependencies

```bash
# Add a package
uv add <package>            # e.g. uv add scikit-learn

# Add a dev-only package
uv add --dev <package>      # e.g. uv add --dev pytest

# Remove a package
uv remove <package>

# Show installed packages
uv pip list

# Sync environment to match pyproject.toml / uv.lock
uv sync
```

### Running code

```bash
# Run any Python script inside the venv
uv run python my_script.py

# Run a module
uv run python -m <module>

# Open a REPL inside the venv
uv run python
```

### Environment info

```bash
# Show the path to the venv Python
uv run which python

# Show project info
uv show
```

---

## Marimo Cheatsheet

### Launching notebooks

```bash
# Edit mode — code visible, live reload
uv run marimo edit <notebook>.py

# App mode — end-user view, code hidden
uv run marimo run <notebook>.py

# Export to HTML (static snapshot)
uv run marimo export html <notebook>.py -o output.html
```

### Key concepts

| Concept | Description |
|---------|-------------|
| **Reactive execution** | Cells re-run automatically when their dependencies change |
| **No hidden state** | Deleting a cell removes its variables; no ghost variables |
| **UI as variables** | `slider.value`, `dropdown.value` etc. are plain Python variables |
| **Pure `.py` files** | Every notebook is a valid Python file — diffable, importable, git-friendly |
| **App deployment** | `marimo run` serves any notebook as a read-only interactive web app |

### Useful UI widgets

```python
import marimo as mo

mo.ui.slider(start=0, stop=100, value=50)
mo.ui.dropdown(options=["a", "b", "c"])
mo.ui.text(placeholder="type something")
mo.ui.number(start=0, stop=1000)
mo.ui.checkbox(label="Enable feature")
mo.ui.radio(options=["X", "Y", "Z"])
mo.ui.date()
mo.ui.file()                        # drag-and-drop file upload
mo.ui.table(df)                     # interactive, sortable DataFrame table
mo.ui.altair_chart(chart)           # brush-linked Altair chart
mo.ui.form(mo.vstack([...]))        # batch inputs, submit on button click
```

### Layout helpers

```python
mo.hstack([a, b, c])               # horizontal stack
mo.vstack([a, b, c])               # vertical stack
mo.tabs({"Tab 1": cell_a, "Tab 2": cell_b})
mo.accordion({"Section": content})
mo.callout(mo.md("message"), kind="info")   # info / success / warn / danger
mo.sidebar(content)
```

### Markdown & rich output

```python
mo.md("# Heading\n**bold** _italic_")       # render markdown
mo.md(f"Value is **{variable}**")           # f-string interpolation
mo.stat(value="42", label="My Metric")      # stat card
mo.image("path/to/image.png")
```

---

## Working with Datasets

Place files in the `datasets/` folder and load them in a notebook cell:

```python
import pandas as pd
import polars as pl

# Pandas
df = pd.read_csv("datasets/myfile.csv")
df = pd.read_parquet("datasets/myfile.parquet")

# Polars (faster for large files)
df = pl.read_csv("datasets/myfile.csv")
df = pl.read_parquet("datasets/myfile.parquet")
```

For drag-and-drop uploads directly in the notebook:

```python
import marimo as mo
import pandas as pd
import io

upload = mo.ui.file(filetypes=[".csv"], label="Upload a CSV")
upload  # render the widget

# In a dependent cell:
if upload.value:
    df = pd.read_csv(io.BytesIO(upload.value[0].contents))
```

---

## Useful Links

- [Marimo documentation](https://docs.marimo.io)
- [Marimo examples gallery](https://marimo.io/gallery)
- [uv documentation](https://docs.astral.sh/uv/)
- [uv GitHub](https://github.com/astral-sh/uv)
