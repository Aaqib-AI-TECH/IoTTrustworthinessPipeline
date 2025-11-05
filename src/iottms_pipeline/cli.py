
import typer
from .config import load_config
from .process import run_all, step_merge, step_binarize, step_clean, step_balance, step_features

app = typer.Typer(add_completion=False)

@app.command()
def run(config: str = typer.Option("config.yaml")):
    cfg = load_config(config)
    run_all(cfg)

@app.command()
def counts(config: str = typer.Option("config.yaml")):
    import pandas as pd, os
    cfg = load_config(config)
    path = cfg.io.features_csv if os.path.exists(cfg.io.features_csv) else cfg.io.merged_csv
    df = pd.read_csv(path, nrows=1_000_000)
    print(df['label'].value_counts(dropna=False))

if __name__ == "__main__":
    app()
