import marimo

__generated_with = "0.23.1"
app = marimo.App(width="medium", app_title="Marimo Playground — Key Features")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _(mo):
    mo.md(r"""
    # Marimo Playground — Key Features Tour

    Welcome! This notebook walks through the most powerful features of **marimo** — a
    reactive Python notebook where every cell re-runs automatically when its dependencies
    change. No stale outputs, no hidden state.

    ---

    ## What makes marimo different?

    | Feature | Jupyter | Marimo |
    |---------|---------|--------|
    | Reactive execution | ❌ manual | ✅ automatic |
    | UI widgets as variables | ❌ | ✅ |
    | Pure Python files | ❌ JSON | ✅ `.py` |
    | Git-friendly | ❌ | ✅ |
    | Deployable as app | ❌ | ✅ |
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    ## 1. Reactive Cells — Variables Flow Automatically
    """)
    return


@app.cell
def _():
    # Change `base_value` here — every cell that uses it updates instantly
    base_value = 44
    return (base_value,)


@app.cell
def _(base_value):
    doubled = base_value * 2
    squared = base_value ** 2
    return doubled, squared


@app.cell
def _(base_value, doubled, mo, squared):
    mo.md(f"""
    `base_value` = **{base_value}**
    `doubled` = **{doubled}**
    `squared` = **{squared}**

    > Try changing `base_value` in the cell above — these outputs update automatically.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## 2. Interactive UI Widgets
    """)
    return


@app.cell
def _(mo):
    # Sliders, dropdowns, text inputs — all reactive variables
    slider = mo.ui.slider(start=1, stop=100, value=50, label="Pick a number")
    dropdown = mo.ui.dropdown(
        options=["linear", "quadratic", "cubic"],
        value="quadratic",
        label="Function type",
    )
    mo.vstack([slider, dropdown])
    return dropdown, slider


@app.cell
def _(dropdown, mo, slider):
    import numpy as np

    x = np.linspace(0, slider.value, 200)

    if dropdown.value == "linear":
        y = x
        formula = f"y = x  (up to x={slider.value})"
    elif dropdown.value == "quadratic":
        y = x ** 2
        formula = f"y = x²  (up to x={slider.value})"
    else:
        y = x ** 3
        formula = f"y = x³  (up to x={slider.value})"

    mo.md(f"**Formula:** `{formula}`")
    return np, x, y


@app.cell
def _(mo):
    mo.md("""
    ## 3. Plotting — Matplotlib, Plotly & Altair
    """)
    return


@app.cell
def _(x, y):
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(7, 3))
    ax.plot(x, y, color="steelblue", linewidth=2)
    ax.set_title("Matplotlib — reactive to slider + dropdown above")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    fig
    return


@app.cell
def _(np):
    import plotly.graph_objects as go

    theta = np.linspace(0, 4 * np.pi, 300)
    r = np.exp(0.1 * theta)
    fig_plotly = go.Figure(
        go.Scatterpolar(r=r, theta=np.degrees(theta), mode="lines", line_color="coral")
    )
    fig_plotly.update_layout(
        title="Plotly — Archimedean spiral (interactive, zoom/pan me!)",
        polar=dict(radialaxis=dict(visible=True)),
        height=400,
    )
    fig_plotly
    return


@app.cell
def _(mo):
    mo.md("""
    ## 4. DataFrames — Pandas & Polars with Built-in Table UI
    """)
    return


@app.cell
def _(mo, np):
    import pandas as pd

    rng = np.random.default_rng(42)
    df = pd.DataFrame(
        {
            "name": [f"Sample {i}" for i in range(1, 21)],
            "value_a": rng.integers(10, 100, 20),
            "value_b": rng.normal(50, 15, 20).round(2),
            "category": rng.choice(["Alpha", "Beta", "Gamma"], 20),
        }
    )
    # mo.ui.table gives you a searchable, sortable table widget
    table = mo.ui.table(df, label="Interactive DataFrame Table", selection="multi")
    table
    return rng, table


@app.cell
def _(mo, table):
    selected = table.value
    mo.md(
        f"**{len(selected)} row(s) selected.** "
        "Select rows in the table above to see them reflected here instantly."
    )
    return


@app.cell
def _(mo):
    mo.md("""
    ## 5. Polars — Fast DataFrames
    """)
    return


@app.cell
def _(rng):
    import polars as pl

    df_pl = pl.DataFrame(
        {
            "id": range(1, 16),
            "score": rng.integers(0, 100, 15).tolist(),
            "group": rng.choice(["X", "Y", "Z"], 15).tolist(),
        }
    )
    summary = df_pl.group_by("group").agg(
        pl.col("score").mean().alias("avg_score"),
        pl.col("score").max().alias("max_score"),
        pl.col("score").count().alias("count"),
    ).sort("group")
    summary
    return


@app.cell
def _(mo):
    mo.md("""
    ## 6. State & Forms — Controlled Updates
    """)
    return


@app.cell
def _(mo):
    # mo.ui.form wraps a single UI element — use mo.ui.dictionary to group widgets
    form = mo.ui.form(
        mo.ui.dictionary({
            "name": mo.ui.text(label="Your name", placeholder="e.g. Alice"),
            "fav_number": mo.ui.number(label="Favourite number", start=0, stop=9999, value=7),
            "library": mo.ui.radio(
                options=["Pandas", "Polars", "Both!"],
                value="Both!",
                label="Preferred DataFrame library",
            ),
        }),
        submit_button_label="Submit",
    )
    form
    return (form,)


@app.cell
def _(form, mo):
    if form.value:
        name = form.value.get("name") or "stranger"
        fav = form.value.get("fav_number", "?")
        lib = form.value.get("library", "?")
        mo.callout(
            mo.md(f"Hi **{name}**! Favourite number: **{fav}**, prefers **{lib}**."),
            kind="success",
        )
    else:
        mo.callout(mo.md("Fill in the form above and hit **Submit**."), kind="info")
    return


@app.cell
def _(mo):
    mo.md("""
    ## 7. Layout & Callouts
    """)
    return


@app.cell
def _(mo):
    mo.hstack(
        [
            mo.callout(mo.md("**info** — general notes"), kind="info"),
            mo.callout(mo.md("**success** — all good"), kind="success"),
            mo.callout(mo.md("**warn** — watch out"), kind="warn"),
            mo.callout(mo.md("**danger** — critical"), kind="danger"),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    ## 8. Running as an App
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    Any marimo notebook can be served as a **read-only interactive web app** — no code visible
    to the end user:

    ```bash
    # Run as a shareable app (hides code)
    uv run marimo run intro_notebook.py

    # Edit mode (shows code)
    uv run marimo edit intro_notebook.py
    ```

    This makes marimo ideal for sharing dashboards with non-technical stakeholders without
    any extra deployment infrastructure.

    ---

    ## Next Steps

    - Drop CSV / Parquet files into the `datasets/` folder and load them with `pd.read_csv()` or `pl.read_parquet()`
    - Use `mo.ui.file()` for drag-and-drop file upload widgets
    - Explore `mo.ui.altair_chart()` for brush-linked visualisations
    - Run `uv run marimo tutorial intro` for the official interactive tutorial
    """)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
