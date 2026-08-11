import random
import pandas as pd
from datetime import datetime, timedelta
import os

# 设置种子保证可复现
random.seed(42)

# 生成2000条订单数据
num_orders = 2000
orders = []

# 用户ID池（100个用户）
user_ids = [f'U{str(i).zfill(4)}' for i in range(1, 101)]
# 商品ID池（50个商品）
product_ids = [f'P{str(i).zfill(4)}' for i in range(1, 51)]
# 城市列表
cities = ['北京', '上海', '广州', '深圳', '杭州', '成都', '武汉', '南京', '西安', '重庆']

# 生成2024年1月1日到2024年12月31日的数据
start_date = datetime(2024, 1, 1)
end_date = datetime(2024, 12, 31)

for i in range(num_orders):
    # 随机生成订单ID
    order_id = f'O{str(i+1).zfill(6)}'
    
    # 随机选择用户、商品
    user_id = random.choice(user_ids)
    product_id = random.choice(product_ids)
    
    # 金额:10-5000元，保留2位小数
    amount = round(random.uniform(10, 5000), 2)
    
    # 随机生成时间（分布在2024年全年）
    days_diff = (end_date - start_date).days
    random_days = random.randint(0, days_diff)
    random_time = start_date + timedelta(days=random_days, 
                                         hours=random.randint(0, 23),
                                         minutes=random.randint(0, 59))
    order_time = random_time.strftime('%Y-%m-%d %H:%M:%S')
    
    # 城市（部分用户有固定城市，增加真实性）
    city = random.choice(cities)
    
    orders.append({
        'order_id': order_id,
        'user_id': user_id,
        'product_id': product_id,
        'amount': amount,
        'order_time': order_time,
        'city': city
    })

# 保存为CSV文件
df = pd.DataFrame(orders)
# 基于脚本位置定位，避免相对路径依赖 cwd
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
path = os.path.normpath(os.path.join(BASE_DIR, "..", "Spiderdata", "ods_order_data.csv"))
os.makedirs(os.path.dirname(path), exist_ok=True)
df.to_csv(path, index=False, encoding='utf-8')

print(f"已生成 {len(orders)} 条订单数据")
print("前5条数据预览:")
print(df.head())
print("\n数据统计信息:")
print(f"总订单数: {len(df)}")
print(f"用户数: {df['user_id'].nunique()}")
print(f"商品数: {df['product_id'].nunique()}")
print(f"金额范围: {df['amount'].min():.2f} - {df['amount'].max():.2f}")
print(f"日期范围: {df['order_time'].min()} 到 {df['order_time'].max()}")

# client=InsecureClient(url="hdfs://192.168.96.128:9870",user="root")
# if client.status(path) is not None:
#     print('目录下已存在文件：'+path)
#     client.delete(path)
# client.upload("/data/hive/load",'../Spiderdata/ods_order_data.csv')
# print('上传成功：'+path)  