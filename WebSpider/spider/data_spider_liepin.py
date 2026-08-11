'''
测试并采集猎聘网的招聘数据
'''
import random
import time
import os

# 导入 网络请求 库
import requests, csv
from datetime import datetime

# 定义数据采集基本信息
url = 'https://api-c.liepin.com/api/com.liepin.searchfront4c.pc-search-job'
methon = 'POST'
header_request = {
    'content-type': 'application/json;charset=UTF-8',
    'cookie': '__gc_id=e19e00b04023433784d6a591a4ee7458;_ga=GA1.1.615585722.1781513333;__uuid=1781513333655.92;__sessionId=1786001008885.90;__gc_id=e19e00b04023433784d6a591a4ee7458;XSRF-TOKEN=kX1ML5xbQuOfNo61saL2UA;Hm_lvt_a2647413544f5a04f00da7eee0d5e200=1783470579,1786001026;HMACCOUNT=3281EB08304CF68F;Hm_lpvt_a2647413544f5a04f00da7eee0d5e200=1786001030;__session_seq=8;acw_tc=7b3975af17860011101324782e28ab797259b5d2c7cf35fcfeae1d7fa80c97;__tlg_event_seq=32;_ga_54YTJKWN86=GS2.1.s1786001029$o9$g1$t1786001258$j59$l0$h0',
    'host': 'api-c.liepin.com',
    'origin': 'https://www.liepin.com',
    'referer': 'https://www.liepin.com/',
    'sec-ch-ua': '"Not(A:Brand";v="8","Chromium";v="144"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-site',
    'user-agent': 'Mozilla/5.0(WindowsNT10.0;Win64;x64)AppleWebKit/537.36(KHTML,likeGecko)Chrome/144.0.0.0Safari/537.36QuarkPC/7.0.5.931',
    'x-client-type': 'web',
    'x-fscp-bi-stat': '{"location":"https://www.liepin.com/zhaopin/?city=410&dq=410&pubTime=&currentPage=0&pageSize=40&key=&suggestTag=&otherCity=&industry=&scene=input&skId=&fkId=&ckId=0fg3y4drssbt8rgtafk79s5odmhx0bqb&suggest=null&suggestId="}',
    'x-fscp-fe-version': None,
    'x-fscp-std-info': '{"client_id":"40108"}',
    'x-fscp-trace-id': '022cc01c-866e-4a30-9c83-e10252da66ed',
    'x-fscp-version': '1.1',
    'x-requested-with': 'XMLHttpRequest',
    'x-xsrf-token': 'kX1ML5xbQuOfNo61saL2UA',
}
payload = {
    "data": {
        "mainSearchPcConditionForm": {
            "city": "410",
            "dq": "410",
            "pubTime": "",
            "currentPage": "0",
            "pageSize": 40,
            "key": "",
            "suggestTag": "",
            "workYearCode": "",
            "compId": "",
            "compName": "",
            "compTag": "",
            "industry": "",
            "salaryCode": "",
            "jobKind": "",
            "compScale": "",
            "compKind": "",
            "compStage": "",
            "eduLevel": "",
            "salaryLow": "",
            "salaryHigh": ""
        },
        "passThroughForm": {
            "scene": "input",
            "skId": "",
            "fkId": "",
            "ckId": "7356l11fppnxctq60pxsyjfvspzssf99",
            "suggest": None
        }
    }
}

# 循环获取数据 [ )
datas = []
for i in range(0, 10):
    payload['data']['mainSearchPcConditionForm']['currentPage'] = i
    print(f'正在获取第 {i+1} 页数据...')

    #get或者post请求
    response = requests.post(url=url, headers=header_request, json=payload, timeout=15)

    if not response.ok:
        print('请求失败! 状态码：', response.status_code)
        # 如果请求失败，则退出程序 -> 跳过当前页，继续下一页的数据请求
        # exit(1)
        continue

    # 解析数据
    jobs = response.json()['data']['data']['jobCardList'] if 'jobCardList' in response.json()['data']['data'] else []
    for item in jobs:
        # 岗位名称、工作区域、学历要求、工作经验、薪资、岗位详情链接、企业名称、企业规模、企业行业、企业详情链接
        title = item['job']['title'] if 'title' in item['job'] else None
        dq = item['job']['dq'] if 'dq' in item['job'] else None
        requireEduLevel = item['job']['requireEduLevel'] if 'requireEduLevel' in item['job'] else None
        requireWorkYears = item['job']['requireWorkYears'] if 'requireWorkYears' in item['job'] else None
        salary = item['job']['salary'] if 'salary' in item['job'] else None
        job_link = item['job']['link'] if 'link' in item['job'] else None
        compName = item['comp']['compName'] if 'compName' in item['comp'] else None
        compScale = item['comp']['compScale'] if 'compScale' in item['comp'] else None
        compIndustry = item['comp']['compIndustry'] if 'compIndustry' in item['comp'] else None
        comp_link = item['comp']['link'] if 'link' in item['comp'] else None

        datas.append(
            [title, dq, requireEduLevel, requireWorkYears, salary, job_link, compName, compScale, compIndustry,
             comp_link])

    time.sleep(random.randint(1, 3))  # 随机休眠 1-3 秒，防止被封 IP

# 数据采集后，保存在本地文件中 CSV
path = fr'D:\汇总\实训\WebSpider\spider\data\liepin_{datetime.now().strftime("%Y%m%d")}.csv'
os.makedirs(os.path.dirname(path), exist_ok=True)
with open(path, 'a', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerows(datas)