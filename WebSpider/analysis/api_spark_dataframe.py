'''
Spark SQL API 讲解
1、SQL
2、DataFrame API
'''
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, sum, min, max, avg, desc, asc, date_format, hour, isnotnull

# 构建 SparkSession
spark = SparkSession \
    .builder \
    .appName("Spark SQL API Practice") \
    .master("spark://csu01:7077") \
    .getOrCreate()
print("SparkSession:", spark)

# 读取数据
df = spark.read.csv("hdfs://csu01:8020/data/jobs/*", encoding='utf-8', header=True)
# df.show(10)
# print('行数：', df.count(), '列数：', len(df.columns))

# 读取 MySQL 中的表数据
# df_mysql = spark.read.jdbc(
#     url="jdbc:mysql://csu01:3306/metastore",
#     table='TBLS',
#     properties={"user": "root", "password": "root", "driver": "com.mysql.cj.jdbc.Driver"}
# )
# df_mysql.show()
# print('行数：', df_mysql.count(), '列数：', len(df_mysql.columns))


# df.printSchema()
# df.select('title', 'salary').show(10)
# print(df.filter(df['salary_min'] > 10000).count())

# 分析1： 各城市岗位数量排名前10
# df.createOrReplaceTempView("jobs")
# spark.sql("select city,count(city) as total from jobs group by city order by total desc limit 10").show()

df.groupBy(col("city")) \
    .agg(
    count('city').alias('total'),
    min('salary_min').alias('min_salary'),
    max('salary_max').alias('max_salary')
) \
    .sort(desc('total'), asc('max_salary')) \
    .show(10)

df_order = spark.read \
    .csv("hdfs://csu01:8020/data/hive/load/*", encoding='utf-8', header=True)
# 1、查看数据
df_order.show(10)

# 2、将清洗后的数据写入 HDFS
df_order.write.csv("hdfs://csu01:8020/user/spark/warehouse/ods_order", encoding='utf-8', header=True, mode='overwrite')

df_dwd_order = df_order.filter(isnotnull('order_id')) \
    .filter(isnotnull('user_id')) \
    .filter(col('amount') > 0) \
    .filter(isnotnull('order_time')) \
    .withColumn("order_date", col('order_time').cast("date")) \
    .withColumn("order_hour", hour(col('order_time').cast("timestamp"))) \
    .withColumn("year_month", date_format(col('order_time').cast("date"), 'yyyy-MM'))

df_dwd_order.show(10)
df_dwd_order.write.csv("hdfs://csu01:8020/user/spark/warehouse/dwd_order", encoding='utf-8', header=True,
                       mode='overwrite')
