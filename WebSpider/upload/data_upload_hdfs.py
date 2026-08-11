'''
将 采集并处理后的数据文件上传到 HDFS
'''
from hdfs import InsecureClient
import os

# HDFS 的 Web 访问路径，需要和 HDFS 的文件路径区分 【hdfs://192.168.57.253:8020/】
url_hdfs = 'http://192.168.57.253:9870'
client = InsecureClient(url=url_hdfs, user='csu')

# 将 spider/data/liepin_processed_time.csv 上传到 HDFS 的 /data/jobs 目录下
# for file in client.list('/data/jobs', status=True):  # 查看 HDFS 根目录下的文件和文件夹
#     print(file)

for file in os.listdir('../spider/data'):
    if file.find('processed') != -1:
        print('正在上传文件：', file)

        if client.status(fr'/data/jobs/{file}', strict=False) is not None:
            print('HDFS /data/jobs 目录下已存在文件：', file)
            # 线上文件存在，先删除再上传
            client.delete(fr'/data/jobs/{file}')

        client.upload(fr'/data/jobs', fr'../spider/data/{file}')
        print('上传文件成功：', file)

# 检查上传后的成果
for file in client.list('/data/jobs', status=True):
    print('HDFS /data/jobs 目录下的文件：', file)
