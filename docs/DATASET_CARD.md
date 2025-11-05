
# Dataset Card — CICIoT-2023 (for IoTTrustworthinessPipeline)

**Source:** CICIoT-2023; official CSVs (169 files).  
**Task:** Binary trust classification (0=trustworthy, 1=untrustworthy).  
**Processing:** Merge → Binarise → Clean → Undersample (keep all 0s, reduce 1s to target) → Engineer features.  
**Ethics & Use:** Do not attempt de-anonymisation; follow dataset license/terms. This repo does not redistribute raw data.

## Features (selected)
- `Rate`, `Srate`, `Drate` (packets/s), `Number` (packets), `AVG` (bytes/packet), `Tot sum` (bytes), `IAT` (ns-or-seconds), `flow_duration`.
- Engineered: `Transmission_Time_seconds`, `Transmission_Rate_bps`, `Throughput_bps` (+ two methods), `Delay_seconds_proxy_from_IAT`, `Jitter_seconds_proxy`.

## Class sizes (target)
- Trustworthy (0): keep all **549,050**
- Untrustworthy (1): undersample to **237,090**

## How to obtain data
Download the CICIoT-2023 CSVs from the official site and place in `data/raw/`.
