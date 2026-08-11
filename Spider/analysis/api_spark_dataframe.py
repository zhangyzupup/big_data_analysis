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
df.groupby("city").agg(count("city").alias("total"),
    min("salary_min").alias("min_salary"),
    max("salary_max").alias("max_salary")
    )\
    .sort(asc("total"),asc("max_salary"))\
    .show(10)
df_order = spark.read.csv("ods_order_data.csv", header=True, inferSchema=True)
#查看数据
df_order.show()
print("行数：", df_order.count(), "列数：", len(df_order.columns))
 #将清洗后的数据写入hdfs
df_order.write.csv("hdfs://localhost:9000/user/dwd_order")

dwd_df_order=df_order.filter(df_order["order_time"]!="").\
    withColumn("order_date",col("order_time").cast("date")).\
    withColumn("order_hour",date_format(col("order_time")).cast("date")).\
    withColumn("year_month",col("order_time").substring(1,7))\
   
dwd_df_order.show()