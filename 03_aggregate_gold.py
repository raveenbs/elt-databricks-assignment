df_gold = (spark.table("silver.telecom_clean")
.groupBy("Churn")
.agg(
F.count("*").alias("customer_count"),
F.avg("MonthlyCharges").alias("avg_monthly"),
F.avg("Tenure").alias("avg_tenure")
)
)

df_gold.write.format("delta").mode("overwrite").saveAsTable("gold.telecom_summary")
