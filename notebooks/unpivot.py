import marimo

__generated_with = "0.14.17"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    return


@app.cell
def _():
    import pandas as pd
    return (pd,)


@app.cell
def _():
    from os import path, getcwd
    return getcwd, path


@app.cell
def _(getcwd, path, pd):
    df = pd.read_csv(path.join(getcwd(), "data", "input", "unpivot.csv"), sep=";")
    df
    return (df,)


@app.cell
def _(df):
    df2 = df.melt(id_vars=df.columns[0])
    print(df2.info())
    df2
    return (df2,)


@app.cell
def _(df2):
    df3 = df2[df2["value"].notna()]
    df3
    return (df3,)


@app.cell
def _(df3, getcwd, path):
    df3.to_csv(path.join(getcwd(), "data", "output", "unpivot.csv"), sep=";", lineterminator='\n')
    return


if __name__ == "__main__":
    app.run()
