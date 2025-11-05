
import numpy as np, pandas as pd

def _safe_div(a: pd.Series, b: pd.Series):
    b = b.astype(float)
    return pd.Series(np.where((b != 0) & np.isfinite(b), a / b, np.nan), index=a.index)

def add_engineered_features(df: pd.DataFrame, cols, iat_unit: str, prefer_total_rate: bool, keep_both_throughput_methods: bool) -> pd.DataFrame:
    out = df.copy()
    # total rate
    rate_total = out.get(cols.rate_total)
    if rate_total is None and cols.srate in out.columns and cols.drate in out.columns:
        rate_total = out[cols.srate] + out[cols.drate]
    elif rate_total is not None and cols.srate in out.columns and cols.drate in out.columns:
        mask0 = (rate_total == 0)
        rate_total = rate_total.where(~mask0, out[cols.srate] + out[cols.drate])
    else:
        rate_total = pd.Series(np.nan, index=out.index)
    rate_total = pd.Series(rate_total, index=out.index)

    # Transmission time
    if cols.num_packets in out.columns:
        out["Transmission_Time_seconds"] = _safe_div(out[cols.num_packets], rate_total)
    else:
        out["Transmission_Time_seconds"] = np.nan

    # Transmission rate (bps)
    if cols.avg_len_bytes in out.columns:
        out["Transmission_Rate_bps"] = 8.0 * rate_total * out[cols.avg_len_bytes]
    else:
        out["Transmission_Rate_bps"] = np.nan

    out["Throughput_bps_from_rate"] = out["Transmission_Rate_bps"]

    # Bytes / duration method
    if cols.tot_sum_bytes in out.columns and cols.flow_duration in out.columns:
        out["Throughput_bps_from_bytes"] = 8.0 * _safe_div(out[cols.tot_sum_bytes], out[cols.flow_duration])
    else:
        out["Throughput_bps_from_bytes"] = np.nan

    # Preferred throughput
    if prefer_total_rate:
        out["Throughput_bps"] = out["Throughput_bps_from_rate"].where(
            out["Throughput_bps_from_rate"].notna(), out["Throughput_bps_from_bytes"]
        )
    else:
        out["Throughput_bps"] = out["Throughput_bps_from_bytes"].where(
            out["Throughput_bps_from_bytes"].notna(), out["Throughput_bps_from_rate"]
        )

    # Delay & jitter from IAT
    if cols.iat_raw in out.columns:
        factor = 1e9 if str(iat_unit).lower().startswith('n') else 1.0
        out["Delay_seconds_proxy_from_IAT"] = out[cols.iat_raw] / factor
        out["Jitter_seconds_proxy"] = out[cols.iat_raw].diff().abs() / factor
    else:
        out["Delay_seconds_proxy_from_IAT"] = np.nan
        out["Jitter_seconds_proxy"] = np.nan

    # Latency not derivable from CSV
    out["Latency_seconds"] = np.nan

    out.replace([np.inf, -np.inf], np.nan, inplace=True)
    if not keep_both_throughput_methods:
        out.drop(columns=["Throughput_bps_from_rate", "Throughput_bps_from_bytes"], inplace=True, errors='ignore')
    return out
