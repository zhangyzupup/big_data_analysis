import os
import requests,csv
from bs4 import BeautifulSoup
from datetime import datetime

import time
headers={
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0",
    "cookie":"sessionId=uniqueSessionIdValue; userNewsPort0=1; Hm_lvt_080dabacb001ad3dc8b9b36d43b=1786006917; Hm_lpvt_080dabacb001ad3dc8b9b36d43b=1786006917; HMACCOUNT=27185CC3F46540D9; f_city=%E9%83%AB%E9%83%BD%7C101270107%7C"
}

# 全国地区代码
regions = {
    "hb": "华北", "db": "东北", "hd": "华东", "hz": "华中",
    "hn": "华南", "xb": "西北", "xn": "西南"
}

datasets=[]
for code, region_name in regions.items():
    url = f"https://www.weather.com.cn/textFC/{code}.shtml"
    print(f"正在爬取: {region_name} ({url})")
    response = requests.get(url, headers=headers, timeout=10)
    if not response.ok:
        print(f"  {region_name} 请求失败，跳过")
        continue
    #处理乱码，直接设置编码格式为utf-8
    response.encoding='utf-8'
    #以网页源代码解析构建网页结构DOM
    soup = BeautifulSoup(response.text, features="lxml")
    #定位今天的天气数据列表
    tag_div_today = soup.find(name="div", class_="hanml")
    if not tag_div_today:
        print(f"  {region_name} 未找到数据，跳过")
        continue
    tag_div_today = tag_div_today.find(name="div", class_="conMidtab")

    for tag_div_province in tag_div_today.find_all(name="div",class_="conMidtab2"):
        trs =tag_div_province.find('table').find_all('tr')[2:]
        province =trs[0].find(name="td", class_="rowsPan").find("a").text.strip()
        print(f"  {region_name} - {province}")
        # 从第2行开始遍历数据行（第1行是省级行）
        for tr in trs[1:]:
            tds =tr.find_all('td')[-8:]
            city = tds[0].a.text.strip()

            weather_light = tds[1].text.strip()
            weather_light_wind = tds[2].span.text.strip()
            weather_light_wind_level = tds[2].find(name="span", class_="conMidtabright").text.strip()
            temperature_light = tds[3].text.strip()

            weather_night = tds[4].text.strip()
            weather_night_wind = tds[5].span.text.strip()
            weather_night_wind_level = tds[5].find(name="span", class_="conMidtabright").text.strip()
            temperature_night = tds[6].text.strip()

            link = tds[7].a.get('href')
            datasets.append([region_name,province,city,weather_light,weather_light_wind,weather_light_wind_level,temperature_light,weather_night,weather_night_wind,weather_night_wind_level,temperature_night,link])

    # 避免请求过快被限制
    time.sleep(1)

path=fr"D:\汇总\实训\Spider\Spiderdata\天气数据"+datetime.now().strftime("%Y%m%d")+".csv"
os.makedirs(os.path.dirname(path),exist_ok=True)
with open(path,"w",encoding="utf-8-sig",newline="") as f:
    writer=csv.writer(f)
    writer.writerow(["地区","省份","城市","白天天气","白天风向","白天风力","白天温度","夜间天气","夜间风向","夜间风力","夜间温度","详情链接"])
    writer.writerows(datasets)

print(f"\n爬取完成,共 {len(datasets)} 条数据")
print(f"保存到: {path}")
