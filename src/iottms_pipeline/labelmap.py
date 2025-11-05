
import pandas as pd

def binarise_labels(df: pd.DataFrame, benign_names, output_column: str) -> pd.DataFrame:
    out = df.copy()
    # If already numeric 0/1, standardise dtype and name
    if 'label' in out.columns:
        try:
            vals = set(pd.unique(out['label']).astype(float))
            if vals.issubset({0.0,1.0}):
                out['label'] = out['label'].astype(int)
                return out
        except Exception:
            pass
    col = 'Label' if 'Label' in out.columns else 'label'
    out['label'] = (~out[col].isin(benign_names)).astype(int)
    return out
