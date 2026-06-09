import json

import parsel
import requests
from urllib.parse import urljoin, quote

def search(keyword):
    headers = {
        'Cookie': 'Hm_lvt_9c5f07b6ce20e3782eac91ed47d1421c=1761813732; HMACCOUNT=1092D0E4B8BC1F33; hm=f4bec778c7d075129e64038cfc1e3cfb; Hm_lpvt_9c5f07b6ce20e3782eac91ed47d1421c=1761814238',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 Edg/137.0.0.0'
        ,"Referer": f"https://www.7078f95a.lol/s?q={quote(keyword)}",
    }
    baseurl = 'https://www.7078f95a.lol'
    session = requests.Session()
    try:
        qqt = 'so=undefined'
        seaurl = f'{baseurl}/user/search.html?q={keyword}{qqt}'

        searesponse = session.get(url=seaurl, headers=headers, timeout=20)
        jsda = []
        if searesponse.status_code == 200:
            data = searesponse.json()
            if data:
                print(f"找到 {len(data)} 本相关小说：")
                for item in data:
                    # {'url_list': '/book/511/', 'url_img': 'https://www.bi65.cc/bookimg/0/708.jpg', 'articlename': '遮天', 'author': '辰东', 'intro': '\u3000\u3000冰冷与黑暗并存的宇宙深处，九具庞大的龙尸拉着一口青铜古棺，亘古长存。这是太空探测器在枯寂的宇宙中捕捉到的一幅极其震撼'}
                    gzjson(item['articlename'], item['author'], item['intro'], urljoin(baseurl, item['url_list']),
                           item['url_list'], item["url_img"], jsda)
        else:
            print(f"请求失败，状态码：{searesponse.status_code}")
    except Exception:
        qqt = 'so=on'
        seaurl = f'{baseurl}/user/search.html?q={keyword}{qqt}'
        searesponse = session.get(url=seaurl, headers=headers, timeout=20)
        jsda = []
        if searesponse.status_code == 200:
            data = searesponse.json()
            if data:
                print(f"找到 {len(data)} 本相关小说：")
                for item in data:
                    # {'url_list': '/book/511/', 'url_img': 'https://www.bi65.cc/bookimg/0/708.jpg', 'articlename': '遮天', 'author': '辰东', 'intro': '\u3000\u3000冰冷与黑暗并存的宇宙深处，九具庞大的龙尸拉着一口青铜古棺，亘古长存。这是太空探测器在枯寂的宇宙中捕捉到的一幅极其震撼'}
                    gzjson(item['articlename'], item['author'], item['intro'], urljoin(baseurl, item['url_list']),
                           item['url_list'], item["url_img"], jsda)
        else:
            print(f"请求失败，状态码：{searesponse.status_code}")
    return json.dumps(jsda, ensure_ascii=False, indent=2)
def ymzs(keyword):
    headers = {
        'Cookie': 'Hm_lvt_9c5f07b6ce20e3782eac91ed47d1421c=1761813732; HMACCOUNT=1092D0E4B8BC1F33; hm=f4bec778c7d075129e64038cfc1e3cfb; Hm_lpvt_9c5f07b6ce20e3782eac91ed47d1421c=1761814238',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 Edg/137.0.0.0'
    }
    url1='https://www.7078f95a.lol'
    leibwz={'首页':'/', '玄幻':'/xuanhuan/', '武侠':'/wuxia/', '都市':'/dushi/', '历史':'/lishi/', '网游':'/wangyou/', '科幻':'/kehuan/', '女生':'/mm/', '完本':'/finish/', '排行榜':'/top/'}
    xhresponse=requests.get(url=url1+leibwz[keyword],headers=headers,timeout=10)
    xhhtml=xhresponse.text
    xhselector=parsel.Selector(xhhtml)
    jsda = []
    if keyword == '排行榜':
        xhtitle = xhselector.css('.blocks ul li a::text').getall()
        xhinfo = xhselector.css('.blocks ul li::text').getall()
        xx = xhselector.css('.blocks h2::text').getall()
        xhworker=[]
        xhimg=[]
        xhhref = xhselector.css('.blocks ul li a::attr(href)').getall()
        j=0
        for i in range(len(xhtitle)):
            if j==len(xx)-1:
                xhworker.append(xx[j])
                xhimg.append("https://www.7078f95a.lol/bookimg/53/53977.jpg")
                j=0
            else :
                xhworker.append(xx[j])
                xhimg.append("https://www.7078f95a.lol/bookimg/53/53977.jpg")
                j+=1
    else:
        xhtitle=xhselector.css('.item dl dt a::text').getall()
        xhworker=xhselector.css('.item dl dt span::text').getall()
        xhinfo=xhselector.css('.item dl dd::text').getall()
        xhhref=xhselector.css('.item dl dt a::attr(href)').getall()
        xhimg=xhselector.css('.image a img::attr(src)').getall()
    for i in range(len(xhtitle)):
        gzjson(xhtitle[i], xhworker[i],xhinfo[i], 'https://www.7078f95a.lol'+xhhref[i],xhhref[i], xhimg[i],jsda)
    return json.dumps(jsda, ensure_ascii=False, indent=2)
def noveljt(keyword):
    headers = {
        'Cookie': 'Hm_lvt_9c5f07b6ce20e3782eac91ed47d1421c=1761813732; HMACCOUNT=1092D0E4B8BC1F33; hm=f4bec778c7d075129e64038cfc1e3cfb; Hm_lpvt_9c5f07b6ce20e3782eac91ed47d1421c=1761814238',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 Edg/137.0.0.0'
    }
    url1 = 'https://www.7078f95a.lol'
    xhresponse = requests.get(url=url1 + keyword, headers=headers, timeout=10)
    xhhtml = xhresponse.text
    xhselector = parsel.Selector(xhhtml)
    jsda = []
    xhtitle = xhselector.css('.info h1::text').get()
    xhworker = xhselector.css('.small span::text').get()
    xhinfo = xhselector.css('.intro dl dd::text').get()
    xhhref = xhselector.css('.listmain dl dd a::attr(href)').getall()
    xhimg = xhselector.css('.cover img::attr(src)').get()
    mlu=xhselector.css('.listmain dl dd a::text').getall()
    if "<<---展开全部章节--->>" in mlu:
        mlu.remove('<<---展开全部章节--->>')
    if "javascript:dd_show()" in xhhref:
        xhhref.remove('javascript:dd_show()')
    # for i in range(len(xhhref)):
    #     xhhref[i]=url1 + xhhref[i]
    return {
        "小说名": xhtitle,
        "作者名":  xhworker ,
        "介绍": xhinfo,
        "目录":mlu,
        "小说链接":xhhref ,
        "封面":xhimg
    }
def xswz(keyword):
    headers = {
        'Cookie': 'Hm_lvt_9c5f07b6ce20e3782eac91ed47d1421c=1761813732; HMACCOUNT=1092D0E4B8BC1F33; hm=f4bec778c7d075129e64038cfc1e3cfb; Hm_lpvt_9c5f07b6ce20e3782eac91ed47d1421c=1761814238',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 Edg/137.0.0.0'
    }
    url1 = 'https://www.7078f95a.lol'
    xhresponse = requests.get(url=url1 + keyword, headers=headers, timeout=30)
    xhhtml = xhresponse.text
    xhselector = parsel.Selector(xhhtml)
    wz= xhselector.css('#chaptercontent.Readarea.ReadAjax_content::text').getall()[:-2]
    titile=xhselector.css('.title::text').get()
    data=""
    for i in range(len(wz)):
        wz[i]=wz[i].replace('\u3000','')
        data+=wz[i]
    return {
        'data':data,
        'titile':titile
    }
def gzjson(name, author, info, book_url,id,img,jsda_list):
    novel_info = {
        "小说名": name,
        "作者名": author,
        "介绍": info,
        "小说链接": book_url,
        "编号":id,
        "封面":img
    }
    jsda_list.append(novel_info)
'''
i=0
for imgurl in img:
    parsel_url=urlparse(imgurl)
    filename=title[i]+'.jpg'
    rep=requests.get(url=imgurl,stream=True,timeout=10)
    rep.raw.decode_content=True
    with open(filename,'wb') as f:
        for chunk in rep.iter_content(chunk_size=8192):
            f.write(chunk)
    i+=one
    if i==len(title):
        break
'''

'''
novel=''
a=0
for i,j in zip(title,href):
        if 'javascript' not in j:
            link_url='https://www.4bfe8.icu'+j
            link_data=requests.get(url=link_url,headers=headers).text
            link_selector=parsel.Selector(link_data)
            print(link_url)
            content_list=link_selector.css('#chaptercontent *::text').getall()
            content='\n'.join(content_list)
            novel+=i+'\n'+content+'\n'
            a=a+one
with open('novel.txt','w',encoding='utf-8') as f:
    f.write(novel)
'''

#
def downxs(keyword,sta,end):
    headers = {
        'Cookie': 'Hm_lvt_9c5f07b6ce20e3782eac91ed47d1421c=1751372722; HMACCOUNT=1092D0E4B8BC1F33; Hm_lpvt_9c5f07b6ce20e3782eac91ed47d1421c=1751372739; hm=c5ec761b8ed90259bbc8d63c927a2d43',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 Edg/137.0.0.0'
    }
    try:
        url = 'https://www.7078f95a.lol'+keyword
        response = requests.get(url=url, headers=headers, timeout=10)
        html = response.text
        selector = parsel.Selector(html)
        name = selector.css('.info h1::text').get()
        title = selector.css('.listmain dd a::text').getall()
        href = selector.css('.listmain dd a::attr(href)').getall()
        novel = ''
        a = 0
        for i, j in zip(title, href):
            if 'javascript' not in j:
                if (a<sta):
                    a+=1
                    continue
                if (a>end):
                    break
                link_url = 'https://www.7078f95a.lol' + j
                link_data = requests.get(url=link_url, headers=headers).text
                link_selector = parsel.Selector(link_data)
                content_list = link_selector.css('#chaptercontent *::text').getall()
                content = '\n'.join(content_list)
                novel += i + '\n' + content + '\n'
                a = a + 1
        with open('./xsdown/'+name+'.txt', 'w', encoding='utf-8') as f:
            f.write(novel)
        print('yes')
    except Exception:
        return {
            'success': 0
            , 'message': '小说下载失败'
        }
    finally:
        return {
            'success': 1
            , 'message': '小说下载成功'
        }


