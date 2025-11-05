
import pandas as pd
from iottms_pipeline.features import add_engineered_features
from iottms_pipeline.config import Columns

def test_features_minimal():
    df = pd.DataFrame({
        "Rate": [10.0, 0.0],
        "AVG": [100.0, 50.0],
        "Number": [100, 0],
        "IAT": [1e9, 2e9],
        "flow_duration": [10.0, 0.0],
        "Tot sum": [1000.0, 0.0],
    })
    cols = Columns()
    out = add_engineered_features(df, cols, "ns", True, True)
    assert "Throughput_bps" in out.columns
    assert "Delay_seconds_proxy_from_IAT" in out.columns
