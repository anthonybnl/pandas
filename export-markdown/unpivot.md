---
title: Unpivot
marimo-version: 0.14.17
width: medium
---

```python {.marimo}
import marimo as mo
```

```python {.marimo}
import pandas as pd
```

```python {.marimo}
from os import path, getcwd
```

```python {.marimo}
df = pd.read_csv(path.join(getcwd(), "data", "input", "unpivot.csv"), sep=";")
df
```

```python {.marimo}
df2 = df.melt(id_vars=df.columns[0])
print(df2.info())
df2
```

```python {.marimo}
df3 = df2[df2["value"].notna()]
df3
```

```python {.marimo}
df3.to_csv(path.join(getcwd(), "data", "output", "unpivot.csv"), sep=";", lineterminator='\n')
```