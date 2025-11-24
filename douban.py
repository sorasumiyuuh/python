from bs4 import BeautifulSoup
import requests
import time
import random
# 上面这两个是为了引入随机时间，防止豆瓣拒绝请求

for num in range(0, 250, 25):
    # 循环从零开始到250（不包括250），步频25
    time.sleep(random.uniform(3, 5))
    # 等待3到5秒再进行，增加延迟
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
                             'Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'}
    worm = requests.get(f'https://movie.douban.com/top250?start={num}&filter=', headers=headers, timeout=10)
    # 使用f格式化使num参数进去
    cat = BeautifulSoup(worm.text, 'html.parser')
    dog = cat.find_all('span', attrs={'class': "title"})
    for home in dog:
        if "/" not in home.string:
            # 选择不包括/的文本进行打印
            print(home.string)
