from hdfs import InsecureClient
import os

# HDFS URL and credentials
url_hdfs="http://192.168.96.128:9870"
client = InsecureClient(url_hdfs, user='jiuqing', password="Aa123456")
print(client)

for file in client.list('/',status=True):
    print(file)

for file in  os.listdir('..spider/input'):
    if file.find('process') != -1:
        print(file)
        # 线上文件不存在，可以上传
        if not client.exists(file):
            client.upload(file,'/input')
            print('上传成功')
        else:
            print('文件已存在，无需上传')
    if client.status(file) is not None:
        print('目录下已存在文件：'+file)
        #先删除再上传
        client.delete(file)
    
    client.upload(file,'/input')
    print('上传成功：'+file)

#检查上传是否成功
for file in client.list('/input',status=True):
    print(file)