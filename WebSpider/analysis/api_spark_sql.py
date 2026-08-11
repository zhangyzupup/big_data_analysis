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
    .getOrCreate()
print("SparkSession:", spark)

# 读取数据
# df = spark.read.csv("hdfs://csu01:8020/data/jobs/*", encoding='utf-8', header=True)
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

df_order = spark.read \
    .csv("hdfs://csu01:8020/data/hive/load/*", encoding='utf-8', header=True)
df_order.createOrReplaceTempView("ods_order")
# 1、查看数据
spark.sql("""
          select *
          from ods_order limit 10
          """).show()
# 2、将清洗后的数据写入 HDFS
spark.sql("""
          select *
          from ods_order
          """) \
    .write.csv("hdfs://csu01:8020/user/spark/warehouse/ods_order", encoding='utf-8', header=True, mode='overwrite')

spark.sql("""
          SELECT order_id,
                 user_id,
                 product_id,
                 amount,
                 TO_DATE(order_time) AS order_date, HOUR (order_time) AS order_hour, city, DATE_FORMAT(TO_DATE(order_time), 'yyyy-MM') AS year_month
          FROM ods_order
          WHERE order_id IS NOT NULL
            AND user_id IS NOT NULL
            AND amount
              > 0
            AND order_time IS NOT NULL
          """).createOrReplaceTempView("dwd_order")
spark.sql("SELECT * FROM dwd_order LIMIT 10").show()
spark.sql("""
          select *
          from dwd_order
          """) \
    .write.csv("hdfs://csu01:8020/user/spark/warehouse/dwd_order", encoding='utf-8', header=True, mode='overwrite')
