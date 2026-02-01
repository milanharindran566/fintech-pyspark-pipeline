from pyspark.sql.window import Window

def base_window():
    return (
        Window
        .partitionBy("user_id")
        .orderBy("txn_date")
    )

def rolling_3_window():
    return (
        Window
        .partitionBy("user_id")
        .orderBy("txn_date")
        .rowsBetween(-2, 0)
    )
