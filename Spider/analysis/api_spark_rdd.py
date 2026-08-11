from Spider.analysis.api_spark_sql import spark
from pyspark import SparkContext, SparkConf

conf=SparkConf().setAppName("RDD API Practice").setMaster("local[*]")
sparkContext=SparkContext(conf=conf)

data=[1,2,3,4,5,6,7,8,9,10]
rdd1=sparkContext.parallelize(data)
#Spark 本地文件需要这个前缀，否则默认找 HDFS 文件
rdd2 = spark.textFile("file:///d:/汇总/实训/Spider/Spiderdata/猎聘网20260809.csv")
print(rdd2.collect())
