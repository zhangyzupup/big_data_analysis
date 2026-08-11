import requests,csv
from bs4 import BeautifulSoup
from datetime import datetime
import os

url='https://api-c.liepin.com/api/com.liepin.searchfront4c.pc-search-job'
headers={
    "Accept": "application/json, text/plain, */*",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Connection": "keep-alive",
    "Content-Type": "application/json;charset=UTF-8",
    "Cookie": "__gc_id=49d3f7748c8f47cc8f183834e8df300c; XSRF-TOKEN=PjK-mzFyToKUCxYMKynwIg; _ga=GA1.1.542489960.1786003847; __uuid=1786003848489.93; __sessionId=1786003848507.05; Hm_lvt_a2647413544f5a04f00da7eee0d5e200=1786003849; HMACCOUNT=27185CC3F46540D9; acw_tc=276077d417860096194608084ed866199e57c3063b30a7ad57692704ef5925; _ga_54YTJKWN86=GS2.1.s1786009615$o2$g1$t1786009621$j54$l0$h0; Hm_lpvt_a2647413544f5a04f00da7eee0d5e200=1786009622; __session_seq=29; __tlg_event_seq=117",
    "Host": "api-c.liepin.com",
    "Origin": "https://www.liepin.com",
    "Referer": "https://www.liepin.com/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-site",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0",
    "X-Client-Type": "web",
    "X-Fscp-Bi-Stat": '{"location":"https://www.liepin.com/zhaopin/?city=050020&dq=050020&pubTime=&currentPage=0&pageSize=40&key=&suggestTag=&workYearCode=&compId=&compName=&compTag=&industry=&salaryCode=1&jobKind=&compScale=&compKind=&compStage=&eduLevel=&otherCity=&ckId=ag8a08yolddewlo7xrh86a2zqk3p3sib&skId=x47jxku2gcoz5qidqu1oab4k1bv1eua9&fkId=ag8a08yolddewlo7xrh86a2zqk3p3sib&scene=condition&sfrom=search_job_pc&suggestId="}',
    "X-Fscp-Fe-Version": "",
    "X-Fscp-Std-Info": '{"client_id": "40108"}',
    "X-Fscp-Trace-Id": "7e5615a8-c6fc-4e84-a92d-3782cea726b1",
    "X-Fscp-Version": "1.1",
    "X-Requested-With": "XMLHttpRequest",
    "X-XSRF-TOKEN": "PjK-mzFyToKUCxYMKynwIg",
    "sec-ch-ua": '"Not=A?Brand";v="99", "Microsoft Edge";v="151", "Chromium";v="151"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"'
}

payload={
  "data":{
    "mainSearchPcConditionForm": {
    "city": "050020",
    "dq": "050020",
    "currentPage": 0,
    "pageSize": 40,
    "key": "",
    "suggestTag": "",
    "workYearCode": "",
    "compId": "",
    "compName": "",
    "compTag": "",
    "industry": "",
    "salaryCode": "1",
    "jobKind": "",
    "compScale": "",
    "compKind": "",
    "compStage": "",
    "eduLevel": "",
    "otherCity": "",
    "salaryLow": "",
    "salaryHigh": "",
    "hrActiveTimeCode": ""
  },
  "passThroughForm": {
    "ckId": "92jggiz30pddwqiltgf61d3ang753bxa",
    "skId": "x47jxku2gcoz5qidqu1oab4k1bv1eua9",
    "fkId": "ag8a08yolddewlo7xrh86a2zqk3p3sib",
    "scene": "condition",
    "sfrom": "search_job_pc"
  }
  }
}
response=requests.post(url,headers=headers,json=payload,timeout=10)
if response.status_code!=200:
    print("请求失败")
    exit(1)
if not response.ok:
    print("请求失败")
    exit(1)
print(response.status_code)
print(response.ok)
print(response.encoding)
# print(response.json())
# html=response.text
# soup=BeautifulSoup(html,"lxml")
# datasets=[]
#将输出转换为csv文件
path = fr"D:\汇总\实训\Spider\Spiderdata\猎聘网{datetime.now().strftime('%Y%m%d')}.csv"

os.makedirs(os.path.dirname(path), exist_ok=True)
datasets=response.json()["data"]["data"]["jobCardList"]
with open(path,"w",encoding="utf-8") as f:
    writer=csv.writer(f)
    writer.writerow(["岗位名称","岗位地点","岗位薪资","岗位详情链接"])
    for item in datasets:
        writer.writerow([item["job"]["title"],item["job"]["dq"],item["job"]["salary"],item["comp"]["link"]])

