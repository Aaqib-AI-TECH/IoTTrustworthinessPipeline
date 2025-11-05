
from pydantic import BaseModel
from typing import List, Optional
import yaml

class IO(BaseModel):
    input_glob: str
    merged_csv: str
    cleaned_csv: str
    balanced_csv: str
    features_csv: str

class Labels(BaseModel):
    benign_names: List[str] = ["Trustworthy"]
    attack_is_one: bool = True
    output_column: str = "label"

class Cleaning(BaseModel):
    drop_all_na_rows: bool = True
    drop_duplicate_rows: bool = True
    drop_columns: List[str] = ["ts"]
    enforce_numeric: List[str] = []

class Balance(BaseModel):
    strategy: str = "undersample_positives_keep_negatives"
    target_ratio: Optional[float] = None
    target_count: Optional[int] = None
    expected_zero_count: Optional[int] = None
    random_state: int = 42

class Columns(BaseModel):
    flow_duration: str = "flow_duration"
    rate_total: str = "Rate"
    srate: str = "Srate"
    drate: str = "Drate"
    avg_len_bytes: str = "AVG"
    tot_sum_bytes: str = "Tot sum"
    num_packets: str = "Number"
    iat_raw: str = "IAT"
    label: str = "label"

class Features(BaseModel):
    iat_unit: str = "ns"
    prefer_total_rate: bool = True
    keep_both_throughput_methods: bool = True
    columns: Columns = Columns()

class AppCfg(BaseModel):
    io: IO
    labels: Labels
    cleaning: Cleaning
    balance: Balance
    features: Features

def load_config(path: str) -> AppCfg:
    with open(path, "r") as f:
        return AppCfg(**yaml.safe_load(f))
