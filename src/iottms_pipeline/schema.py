
import pandera as pa
from pandera import Column, DataFrameSchema

def base_schema(cols) -> DataFrameSchema:
    return DataFrameSchema({
        cols.flow_duration: Column(float, nullable=True),
        cols.rate_total: Column(float, nullable=True),
        cols.srate: Column(float, nullable=True),
        cols.drate: Column(float, nullable=True),
        cols.avg_len_bytes: Column(float, nullable=True),
        cols.tot_sum_bytes: Column(float, nullable=True),
        cols.num_packets: Column(float, nullable=True),
        cols.iat_raw: Column(float, nullable=True),
    }, coerce=True)
