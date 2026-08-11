'''
Spark SQL API 讲解
1、SQL
2、DataFrame API
'''
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count

# 构建 SparkSession
spark = SparkSession \
    .builder \
    .appName("Spark SQL API Practice") \
    .master("spark://csu01:7077") \
    .config("spark.sql.warehouse.dir", "/user/hive/warehouse") \
    .getOrCreate()
print("SparkSession:", spark)
