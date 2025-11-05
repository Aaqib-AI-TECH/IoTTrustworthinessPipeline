
import pandas as pd, glob
from .logging_utils import get_logger
log = get_logger()

def merge_csvs(input_glob: str, out_csv: str) -> str:
    paths = sorted(glob.glob(input_glob))
    if not paths:
        log.warning(f"No CSVs found for pattern: {input_glob}")
    frames = (pd.read_csv(p, low_memory=False) for p in paths)
    df = pd.concat(frames, ignore_index=True)
    df.to_csv(out_csv, index=False)
    log.info(f"Merged {len(paths)} files → {out_csv} with {len(df):,} rows")
    return out_csv
