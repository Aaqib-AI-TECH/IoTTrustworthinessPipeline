
import pandas as pd
from .schema import base_schema

def clean_df(df: pd.DataFrame, cleaning_cfg, feature_cols) -> pd.DataFrame:
    out = df.copy()
    # drop columns
    if cleaning_cfg.drop_columns:
        out.drop(columns=[c for c in cleaning_cfg.drop_columns if c in out.columns], inplace=True, errors='ignore')
    # drop all-NA rows
    if cleaning_cfg.drop_all_na_rows:
        out.dropna(how='all', inplace=True)
    # drop duplicates
    if cleaning_cfg.drop_duplicate_rows:
        out.drop_duplicates(inplace=True)
    # enforce numeric types
    for c in cleaning_cfg.enforce_numeric:
        if c in out.columns:
            out[c] = pd.to_numeric(out[c], errors='coerce')
    # basic schema validation (best-effort)
    try:
        base_schema(feature_cols).validate(out, lazy=True)
    except Exception:
        pass
    return out
