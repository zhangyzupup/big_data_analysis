from Spider.analysis.api_spark_sql import spark
from pyspark.sql import SparkSession

spark=SparkSession.builder.appName("SparkSQL").master("local[*]").config("spark.ui.port", "4050").getOrCreate()
print(spark)

df=spark.read.csv("data.csv", header=True, inferSchema=True)
df.show()
# print("行数：", df.count(), "列数：", len(df.columns))

#方式一，sparksql构建临时表，表结构对照数仓的DWD层分析
# df.createOrReplaceTempView("user")
# #数据处理，并保存与dwd_jobs中
# spark.sql("select * from user").show()

#方式二，带哦用sparkDataFream的API进行数据处理
df_clean=df.filter(df["user_id"].isNotNull())
