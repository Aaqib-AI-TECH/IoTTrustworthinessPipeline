
import pandas as pd
from .logging_utils import get_logger
from .labelmap import binarise_labels
from .clean import clean_df
from .balance import undersample_positives_keep_negatives
from .features import add_engineered_features

log = get_logger()

def step_merge(cfg):
    from .merge import merge_csvs
    return merge_csvs(cfg.io.input_glob, cfg.io.merged_csv)

def step_binarise(cfg):
    df = pd.read_csv(cfg.io.merged_csv, low_memory=False)
    df = binarize_labels(df, cfg.labels.benign_names, cfg.labels.output_column)
    df.to_csv(cfg.io.merged_csv, index=False)
    labeled = df['label'].value_counts(dropna=False).to_dict()
    log.info(f"Binarized/normalized labels → counts {labeled}")

def step_clean(cfg):
    df = pd.read_csv(cfg.io.merged_csv, low_memory=False)
    df = clean_df(df, cfg.cleaning, cfg.features.columns)
    df.to_csv(cfg.io.cleaned_csv, index=False)
    log.info(f"Cleaned → {cfg.io.cleaned_csv}")

def step_balance(cfg):
    df = pd.read_csv(cfg.io.cleaned_csv, low_memory=False)
    if 'label' not in df.columns:
        raise RuntimeError("Missing 'label' column before balancing")
    zeros = int((df['label'] == 0).sum())
    exp0 = getattr(cfg.balance, 'expected_zero_count', None)
    if exp0 is not None and zeros != int(exp0):
        log.warning(f"Expected {exp0} zeros after cleaning, found {zeros}. Proceeding anyway.")
    dfb = undersample_positives_keep_negatives(
        df, 'label', cfg.balance.target_ratio, cfg.balance.target_count, cfg.balance.random_state
    )
    dfb.to_csv(cfg.io.balanced_csv, index=False)
    log.info(f"Balanced → {cfg.io.balanced_csv} with counts: 0={(dfb['label']==0).sum()}, 1={(dfb['label']==1).sum()}")

def step_features(cfg):
    df = pd.read_csv(cfg.io.balanced_csv, low_memory=False)
    df = add_engineered_features(df, cfg.features.columns, cfg.features.iat_unit, cfg.features.prefer_total_rate, cfg.features.keep_both_throughput_methods)
    df.to_csv(cfg.io.features_csv, index=False)
    log.info(f"Features saved → {cfg.io.features_csv}")

def run_all(cfg):
    step_merge(cfg)
    step_binarize(cfg)
    step_clean(cfg)
    step_balance(cfg)
    step_features(cfg)
