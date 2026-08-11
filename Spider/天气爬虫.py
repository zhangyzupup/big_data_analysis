# import requests
# from bs4 import BeautifulSoup
# import time
#
#
# def crawl_weather(city_pinyin):
#     """
#     爬取天气信息
#     示例城市拼音：beijing, shanghai, guangzhou
#     """
#     url = f"https://www.tianqi.com/{city_pinyin}.html"
#     HEADERS = {
#         'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
#                       'AppleWebKit/537.36 (KHTML, like Gecko) '
#                       'Chrome/120.0.0.0 Safari/537.36'
#     }
#
#     try:
#         response = requests.get(url, headers=HEADERS, timeout=10)
#         response.raise_for_status()
#         response.encoding = 'utf-8'
#
#         soup = BeautifulSoup(response.text, 'html.parser')
#
#         # 查找温度信息（实际网站可能需要调整选择器）
#         temp_element = soup.find('span', class_='temp')
#         weather_element = soup.find('p', class_='weather')
#
#         temperature = temp_element.get_text() if temp_element else "未知"
#         weather = weather_element.get_text() if weather_element else "未知"
#
#         print(f"城市: {city_pinyin}")
#         print(f"温度: {temperature}")
#         print(f"天气: {weather}")
#
#         return {"temperature": temperature, "weather": weather}
#
#     except Exception as e:
#         print(f"爬取失败: {e}")
#         return None
#
#
# # 使用示例
# result = crawl_weather("shenzhen")

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta

# 数据
tasks = [
    {"ID": "01", "name": "赛道选定与方向确立", "start": "2025-11-01", "end": "2025-11-20"},
    {"ID": "02", "name": "前期调研与产品设计", "start": "2025-11-20", "end": "2025-12-10"},
    {"ID": "03", "name": "明确分工与技术学习", "start": "2025-12-11", "end": "2025-12-31"},
    {"ID": "04", "name": "项目开发与前后端整合", "start": "2026-01-01", "end": "2026-01-20"},
    {"ID": "05", "name": "测试优化与材料提交", "start": "2026-01-21", "end": "2026-02-01"},
]

# 转换日期
starts = [datetime.strptime(t["start"], "%Y-%m-%d") for t in tasks]
ends = [datetime.strptime(t["end"], "%Y-%m-%d") for t in tasks]

# 设置颜色
colors = ["#3498db", "#2ecc71", "#f39c12", "#9b59b6", "#e74c3c"]

# 创建图形
fig, ax = plt.subplots(figsize=(12, 6))

# 绘制条形图
for i, (start, end) in enumerate(zip(starts, ends)):
    ax.barh(i, (end - start).days, left=start, height=0.5, color=colors[i], edgecolor='black', linewidth=0.5)

# 设置 y 轴标签
ax.set_yticks(range(len(tasks)))
ax.set_yticklabels([t["name"] for t in tasks])

# 设置 x 轴为日期格式
ax.xaxis_date()
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y/%m/%d'))
ax.xaxis.set_major_locator(mdates.DayLocator(interval=10))  # 每10天一个刻度

# 标题和网格
ax.set_title("项目时间规划与阶段进程（甘特图）", fontsize=16, pad=20)
ax.grid(True, axis='x', alpha=0.3)
ax.set_xlim(starts[0], ends[-1])
ax.invert_yaxis()  # 从上到下排列任务

# 显示
plt.tight_layout()
plt.show()

