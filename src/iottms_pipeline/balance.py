
import pandas as pd
from imblearn.under_sampling import RandomUnderSampler

def undersample_positives_keep_negatives(df: pd.DataFrame, label_col: str, target_ratio=None, target_count=None, random_state=42) -> pd.DataFrame:
    y = df[label_col]
    zeros = int((y == 0).sum())
    if target_count is not None:
        ones_target = int(target_count)
    elif target_ratio is not None:
        ones_target = int(zeros * float(target_ratio))
    else:
        ones_target = zeros  # default 1:1
    sampling_strategy = {0: zeros, 1: ones_target}
    rus = RandomUnderSampler(sampling_strategy=sampling_strategy, random_state=random_state)
    X = df.drop(columns=[label_col]); y = df[label_col]
    Xr, yr = rus.fit_resample(X, y)
    return pd.concat([Xr, yr], axis=1)
