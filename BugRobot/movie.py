import json

import requests
import parsel
from urllib.parse import urlparse, urljoin
import os
headers={
    'Cookie':'_ga=GA1.one.1201885345.1750860239; _pk_ref.11.55a7=%5B%22%22%2C%22%22%2C1750860240%2C%22https%3A%2F%2Fwww.baidu.com%2Flink%3Furl%3Dio2bx09JBw_G2puQ9C1zqHyipZpcu9xJjJE8BU0X113q8UThvxSApkGApgsG4kj_fA4cAj_0EWjL3l9DdrGeq_%26wd%3D%26eqid%3Df1570fac00a7aaf600000006685c01be%22%5D; _pk_id.11.55a7=3cff9b685e9b6699.1750860240.; _pk_ses.11.55a7=one; history=%5B%7B%22name%22%3A%22%E6%88%91%E6%98%AF%E5%93%AA%E5%90%922%E4%B9%8B%E8%8B%B1%E9%9B%84%E5%BD%92%E6%9D%A5%22%2C%22pic%22%3A%22https%3A%2F%2Fpic.youkupic.com%2Fupload%2Fvod%2F20231217-one%2Fe232850f9aa3babe841d3a0c6aaf78fd.jpg%22%2C%22link%22%3A%22%2Fplay%2F48918-3-one.html%22%2C%22part%22%3A%22%E6%AD%A3%E7%89%87%22%7D%5D; _ga_5HK5Z03R8V=GS2.one.s1750860239$o1$g1$t1750860255$j44$l0$h0'
    ,'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 Edg/137.0.0.0'
}

def search(keyword,page):
    headers = {
        'Cookie': 'Hm_lvt_9c5f07b6ce20e3782eac91ed47d1421c=1750777149,1750835247,1750941390; HMACCOUNT=1092D0E4B8BC1F33; hm=c5ec761b8ed90259bbc8d63c927a2d43; Hm_lpvt_9c5f07b6ce20e3782eac91ed47d1421c=1750941467',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 Edg/137.0.0.0'
    }
    seaurl='https://www.ncxcyxx.com/search/-------------.html?wd='+keyword+'&submit='
    if page!=1:
        seaurl='https://www.ncxcyxx.com/search/'+keyword+'----------'+str(page)+'---.html'
    response=requests.get(url=seaurl,headers=headers,timeout=10)
    html=response.text
    selector=parsel.Selector(html)
    title=selector.css('.hl-lc-two a::text').getall()
    href=selector.css('.hl-lc-two a::attr(href)').getall()
    img=selector.css('.hl-item-pic a::attr(data-original)').getall()
    # for i in range(len(href)):
    #     href[i]='https://www.ncxcyxx.com'+href[i]
    info=selector.css('.hl-item-content p::text').getall()
    data=[s.replace('\xa0','') for s in info]
    jsda = []
    result = []
    current_entry = []
    for item in data:
        if item.startswith('·'):
            if current_entry:
                result.append("\n".join(current_entry))
                current_entry = []
            current_entry.append(item)
        else:
            current_entry.append(item)
    if current_entry:
        result.append("".join(current_entry))
    for i in range(len(title)):
        gzjson(title[i],result[i][:21],href[i],img[i],jsda)
    return json.dumps(jsda, ensure_ascii=False, indent=2)

def yymzs(keyword,page):
    url1='https://www.ncxcyxx.com/'
    if page != 1:
        page=str(page)
        leibwz = {'电影': 'type/20-' + page + '.html', '电视剧': 'type/21-' + page + '.html',
                  '动漫': 'type/22-' + page + '.html', '综艺': 'type/23-' + page + '.html',
                  '短剧': 'type/24-' + page + '.html'}
    else :
        leibwz = {'电影': 'type/20.html', '电视剧': 'type/21.html',
                  '动漫': 'type/22.html', '综艺': 'type/23.html',
                  '短剧': 'type/24.html'}
    page=str(page)
    leibwz={'电影':'type/20-'+page+'.html', '电视剧':'type/21-'+page+'.html', '动漫':'type/22-'+page+'.html', '综艺':'type/23-'+page+'.html', '短剧':'type/24-'+page+'.html'}
    xhresponse=requests.get(url=url1+leibwz[keyword],headers=headers,timeout=10)
    xhhtml=xhresponse.text
    xhselector=parsel.Selector(xhhtml)
    jsda = []
    xhtitle=xhselector.css('.hl-item-text a::text').getall()
    xhworker=xhselector.css('.hl-item-sub.hl-text-muted.hl-lc-one::text').getall()
    xhhref=xhselector.css('.hl-item-text a::attr(href)').getall()
    xhimg=xhselector.css('.hl-item-thumb::attr(data-original)').getall()
    for i in range(len(xhtitle)):
        gzjson(xhtitle[i], xhworker[i][0:21],xhhref[i], xhimg[i],jsda)
    return json.dumps(jsda, ensure_ascii=False, indent=2)

def moviejt(keyword):
    response=requests.get(url='https://www.ncxcyxx.com'+keyword,headers=headers,timeout=10)
    html=response.text
    selector=parsel.Selector(html)
    playhref =selector.css('.hl-from-list li::attr(data-href)').getall()
    for i in range(len(playhref)):
        playhref[i]='https://www.ncxcyxx.com'+playhref[i]
        response=requests.get(url=playhref[i],headers=headers,timeout=10)
        html=response.text
        import re
        pattern =r"url\":\"https:[^\"]*\",\"url_next\":\"[^\"]*\",\"from\":\"[^\"]*"
        match = re.findall(pattern, html)
        playurl=[]
        if match:

            matchlist=match[0].split(',')
            matchlist[0]=matchlist[0].replace('url":','').strip('"').replace('\\','')
            matchlist[2] = matchlist[2].replace('"from":', '').strip('"')
            if matchlist[2]=='hnm3u8':
                playurl.append('https://www.hnjiexi.com/m3u8/?url='+matchlist[0])
            elif matchlist[2]=='wjm3u8':
                playurl.append('https://jx.wuvodbf.com/dplayer/?url=' + matchlist[0])
            elif matchlist[2]=='snm3u8':
                playurl.append('https://www.snplayer.com/?url=' + matchlist[0])
    return {'url':playurl}

def ys(keyword):
    url = 'https://www.ncxcyxx.com'
    response = requests.get(url=url+keyword, headers=headers, timeout=10)
    html = response.text
    selector = parsel.Selector(html)
    name=selector.css('.hl-dc-headwrap h2::text').get()
    img = selector.css('.hl-item-thumb::attr(data-original)').get()
    info = selector.css('.hl-col-xs-12.blurb::text').get()
    ml=selector.css('.hl-col-xs-4.hl-col-sm-two a::text').getall()
    link=selector.css('.hl-col-xs-4.hl-col-sm-two a::attr(href)').getall()
    for i in range(len(link) - 1, -1, -1):
        if 'javascript' in link[i]:
            del link[i]
    link.reverse()
    ml.reverse()
    return {
        'name':name,
        'img':img,
        'info':info,
        'ml':ml,
        'link':link
    }
def gzjson(name, author,id,img,jsda_list):
    novel_info = {
        "影视名": name,
        "出演": author,
        "编号":id,
        "封面":img
    }
    jsda_list.append(novel_info)
