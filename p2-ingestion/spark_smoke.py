from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("smoke").master("local[*]").getOrCreate()

df = spark.range(10**7).withColumn("bucket", F.col("id") % 10)
result = df.groupBy("bucket").agg(F.count("*").alias("n"), F.sum("id").alias("total"))
result.show()

print("Spark UI: http://localhost:4040")
input("Press Enter to stop Spark...")
spark.stop()