from src.spark_session import get_spark
from src.pipeline import enrich_transactions
from pyspark.sql.functions import to_date

spark = get_spark()

df = (
    spark.read
    .option("header", True)
    .csv("data/sample_transactions.csv")
)

df = df.withColumn("txn_date", to_date("txn_date"))

final_df = enrich_transactions(df)

final_df.show(truncate=False)
