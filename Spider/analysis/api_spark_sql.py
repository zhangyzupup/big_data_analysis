from codecs import ascii_encode

from numpy.ma import count

from pyspark.sql import SparkSession

#构建spark session
spark = SparkSession.builder.appName("SparkSQL").master("local[*]").config("spark.ui.port", "4050").getOrCreate()
print(spark)

#读取数据
df = spark.read.csv("data.csv", header=True, inferSchema=True)
df.show()
print("行数：", df.count(), "列数：", len(df.columns))

# #读取mysql数据
# df_mysql = spark.read.jdbc(url="jdbc:mysql://localhost:3306/spark", table="user", properties={"user": "root", "password": "123456"})
# df_mysql.show()
# print("行数：", df_mysql.count(), "列数：", len(df_mysql.columns))  
# df.printSchema()
# df.select("title","salary").show(10)
# print(df.filter(df["salary"]>10000).count())

#各城市岗位前10·
# df.createOrReplaceTempView("user")
# spark.sql("select city,title,count(*) as user_count from user group by city,title order by user_count desc limit 10").show()
df.groupby("city").agg(count("city").alias("user_count")).sort("total",ascending=False).limit(10).show()



df_order=spark.read.csv("ods_order_data.csv", header=True, inferSchema=True)
df_order.createOrReplaceTempView("order")

#查看数据
spark.sql("select * from order limit 10").show()
# 清洗数据
spark.sql("""
        delete from order where order_id is null
        where order_id is not null
        or user_id is not null
        or amount <=0
        or order_time is not null
""")
# #将清洗后的数据写入hdfs
spark.sql("select * from order").write.mode("overwrite").parquet("hdfs://localhost:9000/user/order")
#验证DWD层数据
spark.sql("select * from order limit 10").createOrReplaceTempView("dwd_order")
spark.sql("select * from dwd_order limit 10").show()
spark.sql("select all from dwd_order").write.mode("overwrite").parquet("hdfs://localhost:9000/user/dwd_order")

