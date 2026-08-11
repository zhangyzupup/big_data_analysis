'''
采集中国天气网华北区域的当日天气数据，并将数据存储到本地的CSV文件中。
'''
import requests, csv
from datetime import datetime
from bs4 import BeautifulSoup

url = 'https://www.weather.com.cn/textFC/hb.shtml'
headers_request = {
    'Cookie': 'sessionId=uniqueSessionIdValue; sessionId=uniqueSessionIdValue; userNewsPort0=1; f_city=%E9%83%AB%E9%83%BD%7C101270107%7C; defaultCty=101270107; defaultCtyName=%u90EB%u90FD; zs=101270107%7C%7C%7Cyd-uv',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 QuarkPC/7.0.5.931'
}
response = requests.get(url=url, headers=headers_request, timeout=15)
if not response.ok:
    print('请求失败! 状态码：', response.status_code)
    exit(1)

# 处理乱码，直接设置编码格式为 utf-8
response.encoding = 'utf-8'
# print(response.text)

# 以网页源代码解析构建网页结构 DOM
soup = BeautifulSoup(response.text, 'lxml')

# 定位 今天 的天气数据列表
tag_div_today = soup.find('div', class_="hanml").find('div', class_="conMidtab")
# soup.find('div', attrs={
#     'class': 'hanml'
# })
# soup.select_one('div.hanml')
datas = []
for tag_div_province in tag_div_today.find_all('div', class_="conMidtab2"):
    trs = tag_div_province.find('table').find_all('tr')[2:]
    province = trs[0].find('td', class_="rowsPan").find("a").text.strip()
    print(province)

    for tr in trs:
        tds = tr.find_all('td')[-8:]
        city = tds[0].a.text.strip()

        weather_light = tds[1].text.strip()
        weather_light_wind = tds[2].span.text.strip()
        weather_light_wind_level = tds[2].find('span', class_="conMidtabright").text.strip()
        temperature_high = tds[3].text.strip()

        weather_night = tds[4].text.strip()
        weather_night_wind = tds[5].span.text.strip()
        weather_night_wind_level = tds[5].find('span', class_="conMidtabright").text.strip()
        temperature_low = tds[6].text.strip()

        link = tds[7].a.href

        datas.append([
            province, city, weather_light, weather_light_wind, weather_light_wind_level, temperature_high,
            weather_night, weather_night_wind, weather_night_wind_level, temperature_low, link
        ])


with open(fr'data/weather_{datetime.now().strftime("%Y%m%d")}.csv', 'w', newline='', encoding='utf-8')  as f:
    writer = csv.writer(f)
    writer.writerow(
        ['省份', '城市', '白天天气', '白天风向', '白天风力等级', '白天最高温度', '夜间天气', '夜间风向', '夜间风力等级', '夜间最低温度', '详情链接'])
    writer.writerows(datas)