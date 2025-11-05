
# IoTTrustworthinessPipeline

Reproducible pipeline for CICIoT-2023:
1) Merge 169 CSVs
2) Binarise labels (0=trustworthy, 1=untrustworthy)
3) Clean (drop NA/dups, coerce numerics)
4) Undersample: keep all 0s (trustworthy), reduce 1s (untrustworthy) to target
5) Engineer features (throughput/delay/transmission)
6) Export

## Data Access (CICIoT-2023)
This repository does **not** redistribute the CICIoT-2023 raw CSVs.  
Download from the official source and place all 169 CSVs in `data/raw/`.

## Label semantics and class sizes
- 0 = **trustworthy**
- 1 = **untrustworthy**

**Final post-processing target:** keep all 0s (**549,050**), reduce 1s to **237,090**.  
Configured in `config.yaml → balance.target_count: 237090` and `balance.expected_zero_count: 549050`.

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .
# put the 169 CSVs into data/raw/
iottms run --config config.yaml
```

### Outputs
- `data/interim/merged.csv`
- `data/interim/cleaned.csv`
- `data/processed/balanced.csv`
- `data/processed/ciciot_features.csv`

## Reproducibility
- Config-driven, fixed seed (`random_state=42`).
- CI runs tests on each push.

## Citation
Please cite both this repository and the CICIoT-2023 dataset/paper.
