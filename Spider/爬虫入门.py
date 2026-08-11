import requests
from bs4 import BeautifulSoup

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                  'AppleWebKit/537.36 (KHTML, like Gecko) '
                  'Chrome/120.0.0.0 Safari/537.36'
}
url = "https://movie.douban.com/top250?start=50"
response = requests.get(url,headers=HEADERS)
print("Response Status Code:", response.status_code,response.ok)
html=response.text
soup=BeautifulSoup(html, 'html.parser')
content=soup.find_all(name = "em")
print(content)

# headers={
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0"
# }
# response = requests.get("https://zhuanlan.zhihu.com/p/405658103")
# print(response.text)


