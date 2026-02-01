from pyspark.sql.functions import *
from src.windows import base_window, rolling_3_window

def enrich_transactions(df):

    bw = base_window()
    rw = rolling_3_window()

    return (
        df
        .withColumn("prev_txn_amount", lag("amount").over(bw))
        .withColumn("prev_txn_date", lag("txn_date").over(bw))
        .withColumn(
            "days_since_prev_txn",
            datediff("txn_date", "prev_txn_date")
        )
        .withColumn(
            "is_reactivated",
            col("days_since_prev_txn") > 7
        )
        .withColumn(
            "running_total_spend",
            sum("amount").over(bw)
        )
        .withColumn(
            "avg_last_3_txns",
            avg("amount").over(rw)
        )
        .withColumn(
            "txn_rank",
            rank().over(bw)
        )
        .withColumn(
            "is_high_value_user",
            col("running_total_spend") >= 1000
        )
    )
