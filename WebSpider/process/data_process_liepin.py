'''
对采集到的猎聘网数据进行处理，主要包括以下几个方面：
1. 数据清洗：去除重复数据、缺失值处理、异常值处理
2. 数据转换：将薪资数据从字符串格式转换为数值格式，提取城市、学历等信息
3. 数据存储：将处理后的数据保存为 CSV文件，方便后续分析和使用
'''
import pandas
import pandas as pd
from datetime import datetime

# 调整 Pandas 显示设置，确保在打印 DataFrame 时显示所有列和内容
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)
pd.set_option('display.max_rows', 100)
pd.set_option('display.max_colwidth', None)

# 读取数据源
df = pandas.read_csv(filepath_or_buffer=fr'../spider/data/liepin_{datetime.now().strftime("%Y%m%d")}.csv',
                     encoding='utf-8',
                     names=['title', 'dq', 'requireEduLevel', 'requireWorkYears', 'salary', 'job_link', 'compName',
                            'compScale', 'compIndustry', 'comp_link'])
print(df)
print(df.shape)

# 数据清洗
# 空值
print(df.isna().sum())
# 删除空值行，确保关键字段不为空
df.dropna(subset=['title', 'dq', 'requireEduLevel', 'requireWorkYears', 'salary', 'compName'], inplace=True)
df.fillna(value={'compScale': '未知', 'compIndustry': '未知'}, inplace=True)  # 前向填充缺失的公司规模数据
# print(df)
# print(df.ffill()[df['compScale'].isna()])
# print(df[df['compScale'] == '未知'])
print(df.shape)

# 重复值
print(df.duplicated(subset=['title', 'dq', 'requireEduLevel', 'requireWorkYears', 'salary', 'compName']))
df.drop_duplicates(subset=['title', 'dq', 'requireEduLevel', 'requireWorkYears', 'salary', 'compName'], inplace=True)
print(df.shape)

# ['20-30k', '10-20k', '4-5k', '7-15k', '8-10k·13薪', '10-14k', '12-15k·13薪', '23-40k·13薪', '6-10k', '9-11k·16薪', '11-16k·15薪', '30-45k', '10-20k·14薪', '薪资面议', '25-60k·16薪', '23-27k·15薪', '15-16k', '5-6k', '20-40k·14薪', '8-12k', '20-40k·18薪', '15-35k·17薪', '12-24k·13薪', '20-25k', '6-7k', '10-20k·13薪', '25-55k·20薪', '60-90k', '40-60k·13薪', '7-15k·14薪', '40-70k·16薪', '30-50k·13薪', '20-28k', '13-26k·16薪', '10-15k', '20-30k·15薪', '30-60k·15薪', '30-50k', '15-25k·14薪', '25-35k', '10-15k·14薪', '25-40k·13薪', '100-130k·13薪', '20-35k', '45-65k', '12-16k·13薪', '20-30k·17薪', '12-18k', '25-30k', '14-20k·16薪', '20-50k·17薪', '15-30k', '15-17k·13薪', '25-40k·16薪', '45-75k·15薪', '15-25k', '35-65k·20薪', '12-18k·13薪', '30-40k·13薪', '8-16k·13薪', '30-40k', '50-80k·20薪', '10-18k·18薪', '20-30k·13薪', '13-20k·13薪', '7-10k·13薪', '15-30k·14薪', '15-35k', '25-50k·20薪', '20-30k·18薪', '15-18k', '25-30k·13薪', '15-40k·16薪', '25-35k·13薪', '15-30k·19薪', '17-22k·13薪', '10-18k·13薪', '20-25k·16薪', '5-8k', '18-30k·16薪', '20-50k', '6-9k', '12-15k', '10-25k', '18-25k', '11-20k·13薪', '6-8k', '14-18k·16薪', '14-17k·15薪', '12-20k', '15-25k·16薪', '50-70k·14薪', '7-8k', '25-26k', '40-60k·14薪', '45-50k·16薪', '10-19k', '30-35k·16薪', '20-45k·17薪', '25-55k·18薪', '13-25k', '10-16k·13薪', '12-22k', '30-60k·14薪', '20-25k·13薪', '30-60k', '35-65k', '18-35k', '20-50k·18薪', '18-40k·17薪', '7-10k', '20-45k', '20-40k·13薪', '20-40k·15薪', '20-50k·16薪', '11-17k', '17-20k·17薪', '20-40k·16薪', '6-12k', '35-45k·13薪', '22-27k·14薪', '15-35k·16薪', '7-14k', '13-18k', '35-50k·13薪', '13-18k·16薪', '60-70k', '20-50k·20薪', '30-35k', '12-35k·16薪', '20-22k', '20-30k·16薪', '9-12k', '25-40k', '15-25k·17薪', '15-30k·16薪', '10-15k·13薪', '5-10k', '28-50k·16薪', '14-20k·13薪', '15-20k', '30-50k·16薪', '15-20k·13薪', '25-45k·20薪', '15-45k·20薪', '20-45k·20薪', '8-13k', '50-80k', '12-16k·15薪', '12-20k·16薪', '18-25k·16薪', '20-35k·14薪', '15-30k·13薪', '30-40k·20薪', '12-22k·13薪', '30-50k·20薪', '15-23k·16薪', '35-50k', '15-17k', '100-130k', '23-50k·17薪', '11-22k', '25-50k·17薪', '100-200k', '20-35k·19薪', '25-30k·20薪', '20-35k·20薪', '23-70k·17薪', '20-35k·15薪', '12-20k·14薪', '15-20k·15薪', '230-350k', '8-15k', '27-41k·16薪', '28-30k·16薪', '12-16k·16薪', '8-9k', '15-23k', '20-45k·13薪', '7-9k·13薪', '13-25k·19薪', '8-15k·16薪', '15-18k·14薪', '4-8k', '14-35k·16薪', '30-60k·16薪', '27-40k·16薪', '17-20k·13薪', '15-30k·20薪', '20-30k·19薪', '30-55k·16薪', '11-30k', '25-40k·20薪', '25-50k·16薪', '13-35k·16薪', '35-45k·15薪', '8-10k', '25-35k·16薪', '18-25k·13薪', '20-35k·16薪', '12-25k·16薪', '10-12k', '20-40k·20薪', '20-35k·17薪', '10-12k·13薪', '11-20k·16薪', '20-40k·17薪', '70-90k', '10-14k·16薪', '10-20k·20薪', '30-40k·15薪', '13-20k·15薪', '45-65k·20薪', '65-95k·20薪', '20-28k·13薪', '30-50k·14薪', '25-40k·15薪', '26-38k·16薪', '20-30k·20薪', '16-21k·13薪', '18-25k·18薪', '23-30k·15薪', '13-22k', '11-20k', '60-90k·20薪', '30-45k·20薪', '6-11k·14薪', '30-60k·20薪', '30-40k·16薪', '40-60k·19薪', '35-65k·16薪', '15-25k·15薪', '25-30k·15薪', '7-9k', '8-11k', '50-80k·15薪', '10-11k', '4-6k']
print('面议' in df['salary'].unique().tolist())
# 处理 薪资面议 的数据
# TODO 1、直接删
df = df[df['salary'] != '薪资面议']

# TODO 2、保留，但在分析城市薪资区间之前将 薪资面议 的数据过滤掉


print(df['requireEduLevel'].unique().tolist())


# 对每一条数据进行细化处理，提取城市、学历、薪资区间等信息
def func_apply(row):
    # 薪资
    salary_min, salary_max = row['salary'].split('k')[0].split('-')
    row['salary_min'] = int(salary_min) * 1000
    row['salary_max'] = int(salary_max) * 1000

    # 城市
    row['city'] = row['dq'].split('-')[0]
    row['requireEduLevel'] = row['requireEduLevel'].replace('统招', '')

    return row


# 异常值：四分位数法（IQR）检测异常值
def func_outlier(row):
    # 计算四分位数
    Q1 = df['salary_min'].quantile(0.25)
    Q3 = df['salary_min'].quantile(0.75)
    IQR = Q3 - Q1

    # 定义异常值范围
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    # 检测异常值
    if row['salary_min'] < lower_bound or row['salary_min'] > upper_bound:
        row['is_outlier'] = True
    else:
        row['is_outlier'] = False

    # TODO 完善 salary_max 的异常值检测

    return row


df = df.apply(func=func_apply, axis=1)
df = df.apply(func=func_outlier, axis=1)
print(df)
print(df.shape)

df = df[df['is_outlier'] == False]
print(df.shape)
# 删除异常判断列
df.drop(columns=['is_outlier'], inplace=True)
df.to_csv(fr'../spider/data/liepin_processed_{datetime.now().strftime("%Y%m%d")}.csv', index=False, encoding='utf-8')
