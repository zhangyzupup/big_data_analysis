'''
使用 Spark SQL 对 猎聘 岗位数据进行分析，主要包括以下几个方面：
1、排名前10的城市岗位数据
2、各学历占比
3、各城市薪资区间
4、企业规模分布
5、企业行业分布

方式一：使用 Spark SQL 构建临时表，表结构对照 数据仓库的 DWD 层表结构，进行分析
方式二：使用 Spark DataFrame API 进行分析

'''
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, split, regexp_replace, count, desc, when, min, max

spark = SparkSession.builder \
    .appName('Spark SQL 数据分析') \
    .master('spark://csu01:7077') \
    .getOrCreate()

df = spark.read.csv("hdfs://csu01:8020/data/jobs/*", encoding='utf-8', header=True)
df.write.csv("hdfs://csu01:8020/user/spark/warehouse/ods_jobs", encoding='utf-8', header=True, mode='overwrite')

# 方式一：使用 Spark SQL 构建临时表，表结构对照 数据仓库的 DWD 层表结构，进行分析
# df.createOrReplaceTempView("ods_jobs")

# 数据处理，并保存在表 dwd_jobs 中
# spark.sql("""
#           select *
#           from ods_jobs
#           where title is not null
#             and dq is not null
#             and requireEduLevel is not null
#             and requireWorkYears is not null
#             and salary is not null
#             and compName is not null
#           """).alias("ods_jobs_dropna").createOrReplaceTempView("ods_jobs_dropna")
# # 构建 select 语句，如果 compScale 或 compIndustry 为空，则将其设置为 '未知'
# spark.sql("""
#           select title,
#                  dq,
#                  requireEduLevel,
#                  requireWorkYears,
#                  salary,
#                  job_link,
#                  compName,
#                  COALESCE(compScale, '未知')    AS compScale,
#                  COALESCE(compIndustry, '未知') AS compIndustry,
#                  comp_link
#           from ods_jobs_dropna
#           """).alias("ods_jobs_dropna_fillna").createOrReplaceTempView("ods_jobs_dropna_fillna")
# df_ods_jobs_drop_duplicates = spark.sql("""
#                                         select distinct(title, dq, requireEduLevel, requireWorkYears, salary, compName),
#                                                        title,
#                                                        dq,
#                                                        requireEduLevel,
#                                                        requireWorkYears,
#                                                        salary,
#                                                        compName,
#                                                        job_link,
#                                                        compScale,
#                                                        compIndustry,
#                                                        comp_link
#                                         from ods_jobs_dropna_fillna
#                                         """).alias("ods_jobs_drop_duplicates")
# df_ods_jobs_drop_duplicates.createOrReplaceTempView("ods_jobs_drop_duplicates")
# df_ods_jobs_drop_duplicates.show(10)
# spark.sql("select count(*) from ods_jobs_drop_duplicates").show()


# 方式二：使用 Spark DataFrame API 进行分析
df_dwd_jobs = df.dropna(subset=['title', 'dq', 'requireEduLevel', 'requireWorkYears', 'salary', 'compName'], how='any') \
    .fillna(value='未知', subset=['compScale', 'compIndustry']) \
    .dropDuplicates(subset=['title', 'dq', 'requireEduLevel', 'requireWorkYears', 'salary', 'compName']) \
    .withColumn('city', split(col('dq'), '-')[0]) \
    .withColumn('requireEduLevel', regexp_replace(col('requireEduLevel'), '统招', '')) \
    .withColumn('salary_min', split(split(col('salary'), 'k')[0], '-')[0].cast('long') * 1000) \
    .withColumn('salary_max', split(split(col('salary'), 'k')[0], '-')[1].cast('long') * 1000)

print('数据清洗后：', df_dwd_jobs.count(), '行数，', len(df_dwd_jobs.columns), '列数')
df_dwd_jobs.show(10)

df_dwd_jobs.write.csv("hdfs://csu01:8020/user/spark/warehouse/dwd_jobs", encoding='utf-8', header=True,
                      mode='overwrite')

# 1、排名前10的城市岗位数据
df_dws_city_top10 = df_dwd_jobs.groupBy('city').agg(count('city').alias('count')).sort(desc('count'))
df_dws_city_top10.show(10)
df_dws_city_top10.write.csv("hdfs://csu01:8020/user/spark/warehouse/dws_city_top10", encoding='utf-8', header=True,
                            mode='overwrite')
df_dws_city_top10.write.jdbc(url="jdbc:mysql://csu01:3306/spark", table='dws_city_top10', mode='overwrite',
                             properties={"user": "root", "password": "root", "driver": "com.mysql.cj.jdbc.Driver"})
# df_dws_city_top10.write.csv("../spider/data/dws_city_top10.csv", encoding='utf-8', header=True, mode='overwrite')
df_dws_city_top10.toPandas().to_csv("../spider/data/dws_city_top10.csv", encoding='utf-8', index=False)

# 2、各学历占比
df_dws_edu_level = df_dwd_jobs.groupBy('requireEduLevel').agg(count('requireEduLevel').alias('count')) \
    .withColumn('sort_index', when(col('requireEduLevel') == '学历不限', 1)
                .when(col('requireEduLevel') == '中专/中技', 2)
                .when(col('requireEduLevel') == '大专', 3)
                .when(col('requireEduLevel') == '本科', 4)
                .when(col('requireEduLevel') == '硕士', 5)
                .otherwise(6)) \
    .sort('sort_index') \
    .drop('sort_index')
df_dws_edu_level.show(10)
df_dws_edu_level.write.csv("hdfs://csu01:8020/user/spark/warehouse/dws_edu_level", encoding='utf-8', header=True,
                           mode='overwrite')
df_dws_edu_level.write.jdbc(url="jdbc:mysql://csu01:3306/spark", table='dws_edu_level', mode='overwrite',
                            properties={"user": "root", "password": "root", "driver": "com.mysql.cj.jdbc.Driver"})
df_dws_edu_level.toPandas().to_csv("../spider/data/dws_edu_level.csv", encoding='utf-8', index=False)

# 3、各城市薪资区间
df_dws_salary_range = df_dwd_jobs.groupBy('city') \
    .agg(
    min('salary_min').alias('salary_min'),
    max('salary_max').alias('salary_max')
)
df_dws_salary_range.show(10)
df_dws_salary_range.write.csv("hdfs://csu01:8020/user/spark/warehouse/dws_salary_range", encoding='utf-8', header=True,
                              mode='overwrite')
df_dws_salary_range.write.jdbc(url="jdbc:mysql://csu01:3306/spark", table='dws_salary_range', mode='overwrite',
                               properties={"user": "root", "password": "root", "driver": "com.mysql.cj.jdbc.Driver"})
df_dws_salary_range.toPandas().to_csv("../spider/data/dws_salary_range.csv", encoding='utf-8', index=False)

# 4、企业规模分布
df_dws_comp_scale = df_dwd_jobs.groupBy('compScale').agg(count('compScale').alias('count')) \
    .withColumn('sort_index', when(col('compScale') == '未知', 0)
                .when(col('compScale') == '1-49人', 1)
                .when(col('compScale') == '50-99人', 2)
                .when(col('compScale') == '100-499人', 3)
                .when(col('compScale') == '500-999人', 4)
                .when(col('compScale') == '1000-2000人', 5)
                .when(col('compScale') == '2000-5000人', 6)
                .when(col('compScale') == '5000-10000人', 7)
                .when(col('compScale') == '10000人以上', 8)
                .otherwise(9)) \
    .sort('sort_index') \
    .drop('sort_index')
df_dws_comp_scale.show(10)
df_dws_comp_scale.write.csv("hdfs://csu01:8020/user/spark/warehouse/dws_comp_scale", encoding='utf-8', header=True,
                            mode='overwrite')
df_dws_comp_scale.write.jdbc(url="jdbc:mysql://csu01:3306/spark", table='dws_comp_scale', mode='overwrite',
                             properties={"user": "root", "password": "root", "driver": "com.mysql.cj.jdbc.Driver"})
df_dws_comp_scale.toPandas().to_csv("../spider/data/dws_comp_scale.csv", encoding='utf-8', index=False)

# 5、企业行业分布
df_dws_comp_industry = df_dwd_jobs.groupBy('compIndustry').agg(count('compIndustry').alias('count'))
df_dws_comp_industry.show(10)
df_dws_comp_industry.write.csv("hdfs://csu01:8020/user/spark/warehouse/dws_comp_industry", encoding='utf-8',
                               header=True, mode='overwrite')
df_dws_comp_industry.write.jdbc(url="jdbc:mysql://csu01:3306/spark", table='dws_comp_industry', mode='overwrite',
                                properties={"user": "root", "password": "root", "driver": "com.mysql.cj.jdbc.Driver"})
df_dws_comp_industry.toPandas().to_csv("../spider/data/dws_comp_industry.csv", encoding='utf-8', index=False)
