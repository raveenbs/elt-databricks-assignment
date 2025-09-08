from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType
from pyspark.sql import functions as F

schema = StructType([
StructField("CustomerID", StringType(), True),
StructField("Age", IntegerType(), True),
StructField("Gender", StringType(), True),
StructField("Tenure", IntegerType(), True),
StructField("MonthlyCharges", DoubleType(), True),
StructField("ContractType", StringType(), True),
StructField("InternetService", StringType(), True),
StructField("TechSupport", StringType(), True),
StructField("TotalCharges", DoubleType(), True),
StructField("Churn", StringType(), True)
])

raw_df = (spark.readStream
.format("cloudFiles")
.option("cloudFiles.format", "csv")
.option("header", "true")
.schema(schema)
.load("abfss://telecom/raw/"))

(raw_df.writeStream
.format("delta")
.option("checkpointLocation", "abfss://telecom/checkpoints/bronze")
.outputMode("append")
.toTable("bronze.telecom_raw"))
