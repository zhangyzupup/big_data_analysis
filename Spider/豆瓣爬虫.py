# -*- coding: utf-8 -*-
"""
豆瓣电影 Top 250 爬虫
功能：抓取电影名称、评分，保存为 CSV
注意：请遵守 robots.txt，不要高频请求！
"""

import requests
from bs4 import BeautifulSoup
import csv
import time
import random

# 设置请求头，伪装成浏览器
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                  'AppleWebKit/537.36 (KHTML, like Gecko) '
                  'Chrome/120.0.0.0 Safari/537.36'
}


def get_movies_from_page(url):
    """从单个页面提取电影数据"""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()  # 检查 HTTP 错误
        response.encoding = 'utf-8'  # 豆瓣使用 UTF-8 编码

        soup = BeautifulSoup(response.text, 'html.parser')
        movie_list = []

        # 找到所有电影条目（每个 <div class="item"> 是一部电影）
        items = soup.find_all('div', class_='item')
        for item in items:
            # 提取电影标题（主标题）
            title_tag = item.find('span', class_='title')
            title = title_tag.get_text() if title_tag else "未知"

            # 提取评分
            rating_tag = item.find('span', class_='rating_num')
            rating = rating_tag.get_text() if rating_tag else "无评分"

            movie_list.append((title, rating))
            print(f"✅ 已获取: {title} | 评分: {rating}")

        return movie_list

    except Exception as e:
        print(f"❌ 请求失败: {e}")
        return []


def save_to_csv(data, filename='douban_top250.csv'):
    """将数据保存为 CSV 文件"""
    with open(filename, 'w', newline='', encoding='utf-8-sig') as f:  # utf-8-sig 支持 Excel 中文
        writer = csv.writer(f)
        writer.writerow(['电影名称', '评分'])  # 表头
        writer.writerows(data)
    print(f"\n🎉 数据已保存至 {filename}，共 {len(data)} 条记录。")


def main():
    all_movies = []
    base_url = "https://movie.douban.com/top250?start={}&filter="

    # 爬取前 3 页（每页 25 部，共 75 部）
    for page in range(3):
        url = base_url.format(page * 25)
        print(f"\n🌐 正在爬取第 {page + 1} 页: {url}")

        movies = get_movies_from_page(url)
        all_movies.extend(movies)

        # 随机延时 1～2 秒，避免触发反爬
        delay = random.uniform(1, 2)
        print(f"⏳ 等待 {delay:.1f} 秒...")
        time.sleep(delay)

    # 保存结果
    save_to_csv(all_movies)


if __name__ == "__main__":
    main()