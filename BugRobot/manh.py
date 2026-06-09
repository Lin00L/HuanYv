import json

import requests
import parsel
from urllib.parse import urlparse, urljoin
import os
headers={
'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 Edg/137.0.0.0'
}

def search(keyword):
    baseurl = 'https://www.mkzhan.com/search/?keyword='
    seaurl = f'{baseurl}{keyword}'
    response = requests.get(url=seaurl, headers=headers, timeout=10)
    html = response.text
    jsda=[]
    selector = parsel.Selector(html)
    title = selector.css('.comic__title a::text').getall()
    info = selector.css('.comic-feature::text').getall()
    href = selector.css('.comic__title a::attr(href)').getall()
    img = selector.css('.lazy::attr(data-src)').getall()
    for i in range(len(title)):
        gzjson(title[i], info[i], href[i], img[i], jsda)
    return json.dumps(jsda, ensure_ascii=False, indent=2)

def cymzs(keyword):
    url='https://www.mkzhan.com/category/'
    leibwz = {'首页': '', '修真': '?theme_id=two', '恋爱': '?theme_id=3', '校园': '?theme_id=4', '搞笑': '?theme_id=6',
              '悬疑': '?theme_id=13', '恐怖': '?theme_id=14', '灵异': '?theme_id=15', '穿越': '?theme_id=20', '古风': '?theme_id=19'}
    response=requests.get(url=url+leibwz[keyword],headers=headers,timeout=10)
    html=response.text
    selector=parsel.Selector(html)
    title=selector.css('.comic__title a::text').getall()
    #worker=selector.css('.item dl dt span::text').getall()
    info=selector.css('.comic-feature::text').getall()
    href=selector.css('.comic__title a::attr(href)').getall()
    img=selector.css('.lazy::attr(data-src)').getall()
    jsda = []
    for i in range(len(title)):
        gzjson(title[i],info[i], href[i], img[i],jsda)
    return json.dumps(jsda, ensure_ascii=False, indent=2)
def comicjt(keyword):
    url = 'https://www.mkzhan.com'
    response = requests.get(url=url+keyword, headers=headers, timeout=10)
    html = response.text
    selector = parsel.Selector(html)
    title = selector.css('.chapter__list-box li a::text').getall()
    href = selector.css('.j-chapter-link::attr(data-hreflink)').getall()
    img = selector.css('.lazy::attr(data-src)').get()
    name = selector.css('.comic-title.j-comic-title::text').get()
    info = selector.css('.intro::text').get().strip()
    er=selector.css('.comic-author name a::text').get()
    title.reverse()
    href.reverse()
    for i in reversed(range(len(title))):
        title[i]=title[i].strip()
        if not title[i]:
            del title[i]
    return {
        "漫画名": name,
        "介绍": info,
        "作者名":er,
        "目录":title[0:len(href)],
        "漫画链接":href ,
        "封面":img
    }

def mh(keyword):
    indexurl='https://comic.mkzcdn.com/chapter/content/v1/'
    keyword=keyword.split('/')
    id=keyword[2].split('.')[0]
    data={
        'chapter_id':id,
        'comic_id':keyword[1],
        'format':'one',
        'quality':'one',
        'type':'one'
    }
    json_data=requests.get(indexurl,params=data,headers=headers).json()
    imgs=json_data['data']['page']
    page=0
    img_url=[]
    for img in imgs:
        img_url.append(img['image'])
        page+=1
    return {
        'data':img_url,
    }

def gzjson(name, info, id,img,jsda_list):
    comic_info = {
        "漫画名": name,
        "介绍": info,
        "编号":id,
        "封面":img
    }
    jsda_list.append(comic_info)


def downmh(keyword,sta,end):
    url='https://www.mkzhan.com'+keyword
    keyword=keyword.replace('/','')
    try:
        response=requests.get(url=url,headers=headers,timeout=10)
        html=response.text
        selector=parsel.Selector(html)
        title=selector.css('.chapter__list-box li a::text').getall()
        href=selector.css('.j-chapter-link::attr(data-hreflink)').getall()
        img=selector.css('.de-info__cover img::attr(src)').get()
        name=selector.css('.comic-title.j-comic-title::text').get()
        info=selector.css('.intro::text').get().strip()
        title.reverse()
        href.reverse()
        indexurl='https://comic.mkzcdn.com/chapter/content/v1/'
        for i in reversed(range(len(title))):
            title[i]=title[i].strip()
            if not title[i]:
                del title[i]
        for i in range(sta,end+1):
            te=href[i].split('/')[2]
            te=te.split('.')[0]
            data={
                'chapter_id':te,
                'comic_id':keyword,
                'format':'one',
                'quality':'one',
                'type':'one'
            }
            json_data=requests.get(indexurl,params=data,headers=headers).json()
            imgs=json_data['data']['page']
            page=0
            for img in imgs:
                img_url=img['image']
                img_content=requests.get(img_url,headers=headers).content
                page+=1
                temp='./mhdown/'+title[i]+str(page)+'.jpg'
                with open(temp,'wb') as f:
                    f.write(img_content)
    except Exception:
                    return {
                        'success': 0
                        , 'message': '漫画下载失败'
                    }
    finally:
                return {
                    'success': 1
                    , 'message': '漫画下载成功'
                }