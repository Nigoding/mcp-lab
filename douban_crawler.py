import requests
import csv
from bs4 import BeautifulSoup
import time

def crawl_douban_top250():
    # 存储所有电影数据的列表
    all_movies = []
    # 请求头，模拟浏览器访问
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    # 豆瓣Top250有25部电影/页，共10页
    for page in range(10):
        # 构造URL，每页25部电影
        url = f'https://movie.douban.com/top250?start={page * 25}'
        
        try:
            # 发送HTTP请求
            response = requests.get(url, headers=headers)
            # 检查请求是否成功
            if response.status_code == 200:
                # 解析HTML内容
                soup = BeautifulSoup(response.text, 'html.parser')
                # 找到所有电影条目
                movie_list = soup.find_all('div', class_='item')
                
                # 遍历电影列表，提取名称和评分
                for movie in movie_list:
                    # 提取电影名称
                    title = movie.find('span', class_='title').text
                    # 提取电影评分
                    rating = movie.find('span', class_='rating_num').text
                    # 将电影信息添加到列表中
                    all_movies.append({'名称': title, '评分': rating})
                
                print(f'第{page + 1}页抓取完成，已获取{len(all_movies)}部电影信息')
                # 休眠1秒，避免请求过于频繁
                time.sleep(1)
            else:
                print(f'请求失败，状态码: {response.status_code}')
        except Exception as e:
            print(f'抓取过程中出现错误: {e}')
    
    return all_movies

def save_to_csv(movies, filename='douban_top250.csv'):
    # 检查是否有数据
    if not movies:
        print('没有数据可保存')
        return
    
    # 将数据写入CSV文件
    try:
        with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
            # 定义CSV文件的字段
            fieldnames = ['名称', '评分']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            # 写入表头
            writer.writeheader()
            # 写入所有电影数据
            for movie in movies:
                writer.writerow(movie)
        
        print(f'数据已成功保存到 {filename}')
    except Exception as e:
        print(f'保存CSV文件时出错: {e}')

def main():
    print('开始抓取豆瓣Top250电影...')
    # 抓取电影数据
    movies = crawl_douban_top250()
    # 保存到CSV文件
    save_to_csv(movies)
    print('抓取完成！')

if __name__ == '__main__':
    main()