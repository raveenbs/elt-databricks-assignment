import pyspark.sql.functions as F

df_silver = (spark.table("bronze.telecom_raw")
.fillna({
"Age": 0,
"Gender": "Unknown",
"Tenure": 0,
"MonthlyCharges": 0.0,
"ContractType": "Month-to-Month",
"InternetService": "None",
"TechSupport": "No",
"TotalCharges": 0.0,
"Churn": "No"
})
.withColumn("CustomerID_Hash", F.sha2(F.col("CustomerID"), 256))
.drop("CustomerID") # drop raw PII
)

df_silver.write.format("delta").mode("overwrite").saveAsTable("silver.telecom_clean")
