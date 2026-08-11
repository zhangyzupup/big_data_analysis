'''
讲解 Spark Core / RDD API 的基本使用
'''
from pyspark import SparkContext, SparkConf

conf = SparkConf().setAppName("RDD API Practice").setMaster("local[*]")
# conf = SparkConf().setAppName("RDD API Practice").setMaster("spark://csu01:7077")
spark = SparkContext(conf=conf)

# spark = SparkContext(master="spark://csu01:7077",appName="RDD API Practice")

# data = [1, 2, 3, 4, 5]
# rdd1 = spark.parallelize(data)

# rdd2 = spark.textFile("../spider/data/ods_order_data.csv")

rdd3 = spark.textFile("hdfs://csu01:8020/user/hive/warehouse/db_test.db/ods_order/ods_order_data.csv")

# print("rdd1:", rdd1.collect())
# print("rdd2:", rdd2.collect())


# 演示部分 Action API，因为需要 Action API 才能触发 Job 执行
# print("rdd3:", rdd3.collect())
# print('rdd3 count:', rdd3.count())
# print('rdd3 first:', rdd3.first())
# print('rdd3 take(5):', rdd3.take(5))
# print('rdd3 takeSample(5):', rdd3.takeSample(False, 5))
# print('rdd3 takeOrdered(5):', rdd3.takeOrdered(5))
# rdd3.saveAsTextFile("hdfs://csu01:8020/data/spark/save/rdd3_output")
# rdd3.saveAsTextFile("../spider/data/rdd3_output")


# Transformation API 演示
rdd4 = rdd3.map(lambda line: line.split(","))
print(rdd4.take(3))

# rdd5 = rdd3.map(lambda line: len(line))
# print(rdd5.take(3))
#
# rdd6 = rdd3.map(lambda line: line.split(",")[3])
# print(rdd6.take(3))

# rdd7 = rdd3.flatMap(lambda line: line.split(","))
# print(rdd7.take(10))
#
# rdd8 = rdd3.filter(lambda line: "2024-11-11" in line)
# print(rdd8.take(10))
#
# rdd9 = rdd3.filter(lambda line:float(line.split(",")[3]) > 1000)
# print(rdd9.take(10))

# 单列数据集 变更为 键值对数据集
rdd10 = rdd3.map(lambda line: (line.split(",")[1], float(line.split(",")[3])))

print(rdd10.reduceByKey(lambda a, b: a + b)
      .map(lambda x: (x[1], x[0]))
      .sortByKey(ascending=False)
      .map(lambda x: (x[1], x[0]))
      .collect())
