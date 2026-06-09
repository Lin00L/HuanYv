import os

import parsel
import requests
import json
from urllib.parse import urlencode, urlparse

base_url="http://www.6002255.com/"
headers={
     'Cookie': 'UM_distinctid=197a621a35fe7d-002024edbd43b38-4c657b58-1bcab9-197a621a360c93; CNZZDATA1279348389=1373581573-1750838912-%7C1761816798',
     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
     'Referer': base_url,
      'X-Requested-With': 'XMLHttpRequest'
}
def search(keyword):
    page=1
    platform="netease"
    payload = {
        'input': keyword,
        'filter': 'name',
        'type': platform,
        'page': page
    }
    try:
        session = requests.Session()
        response=session.post( url=base_url,
            data=keyword,
            headers=headers,
            timeout=30
        )
        response.raise_for_status()
        resjson = response.json()
    except requests.exceptions.RequestException as e:
        print(f"搜索请求失败: {e}")
    jsda=[]
    print(resjson)
    for item in resjson.get('data', []):
        item.setdefault('title', '暂无')
        item.setdefault('author', '下载')
        item.setdefault('pic', 'https://ts1.tc.mm.bing.net/th/id/R-C.7b1a08b9cad671ec7cd3f40a937cf90c?rik=bscFCAJCax1ZJg&riu=http%3a%2f%2fbpic.588ku.com%2felement_pic%2f19%2f03%2f29%2f32fd5b5d10ca51980988fedeb9ecd694.jpg&ehk=EBfBi6AGEGxpmzZ4S6BvITM75dU67ZEekiA%2bh0bxbtc%3d&risl=&pid=ImgRaw&r=0')
        item.setdefault('lrc', '[00:00.00] 暂无歌词')
        item.setdefault('url', '')
        item.setdefault('songid', '')
        gzjson(item['title'], item['author'], item['songid'], item['pic'],item['url'], jsda)
    return json.dumps(jsda, ensure_ascii=False, indent=2)

# //{'type': 'netease', 'link': 'http://music.163.com/#/song?id=167827', 'songid': 167827, 'title': '素颜', 'author': '许嵩,何曼婷', 'lrc': '[00:00.000] 作词 : 许嵩\n[00:00.075] 作曲 : 许嵩\n[00:00.150] 编曲 : 夏侯哲\n[00:00.225] 制作人 : 许嵩\n[00:00.300]\n[00:00.300]\n[00:13.050]又是一个安静的晚上\n[00:15.900]一个人窝在摇椅里乘凉\n[00:18.840]我承认这样真的很安详\n[00:21.170]和楼下老爷爷一样\n[00:24.530]听说你还在搞什么原创\n[00:27.350]搞来搞去好像也就这样\n[00:30.210]不如花点时间想想\n[00:32.300]琢磨一下模样\n[00:35.630]今夜化了美美的妆\n[00:38.450](我相信是很美美的装)\n[00:41.480]我摇晃在舞池中央\n[00:44.310](那种体态可以想象)\n[00:47.450]我做我的改变 又何必纠结\n[00:51.510]那就拜托别和我碰面\n[00:57.160]如果再看你一眼\n[00:59.870]是否还会有感觉\n[01:02.590]当年素面朝天要多纯洁就有多纯洁\n[01:08.310]不画扮熟的眼线\n[01:11.040]不用抹匀粉底液\n[01:14.069]暴雨天 照逛街\n[01:16.860]偷笑别人花了脸\n[01:19.590]如果再看你一眼\n[01:22.489]是否还会有感觉\n[01:25.360]最真实的喜怒哀乐全都埋葬在昨天\n[01:30.900]不掺任何的表演\n[01:33.580]轰轰烈烈那几年\n[01:36.540]我怀念 别怀念\n[01:39.430]怀念也回不到从前\n[02:00.620]又是一个安静的晚上\n[02:02.980]一个人窝在摇椅里乘凉\n[02:05.879]我承认这样真的很安详\n[02:08.370]和楼下老爷爷一样\n[02:11.650]听说你还在搞什么原创\n[02:14.740]搞来搞去好像也就这样\n[02:17.500]不如花点时间想想\n[02:19.490]琢磨一下模样\n[02:23.030]今夜化了美美的妆\n[02:25.580](我相信是很美美的装)\n[02:28.710]我摇晃在舞池中央\n[02:31.220](那种体态可以想象)\n[02:34.319]我做我的改变 又何必纠结\n[02:38.710]那就拜托别和我碰面\n[02:44.370]如果再看你一眼\n[02:47.110]是否还会有感觉\n[02:49.889]当年素面朝天要多纯洁就有多纯洁\n[02:55.620]不画扮熟的眼线\n[02:58.330]不用抹匀粉底液\n[03:01.229]暴雨天 照逛街\n[03:03.990]偷笑别人花了脸\n[03:06.849]如果再看你一眼\n[03:09.759]是否还会有感觉\n[03:12.569]最真实的喜怒哀乐全都埋葬在昨天\n[03:18.150]不掺任何的表演\n[03:20.819]轰轰烈烈那几年\n[03:23.800]我怀念 别怀念\n[03:26.439]怀念也回不到从前\n[03:30.870]曾经对上的瞬间\n[03:33.550]难道是一种错觉\n[03:36.090]那些流逝了的就永远不会复现\n[03:41.250]不掺任何的表演\n[03:43.530]轰轰烈烈那几年\n[03:46.389]有遗憾的感觉 为何感觉\n[03:50.490]那消失不见的素颜\n', 'url': 'http://music.163.com/song/media/outer/url?id=167827.mp3', 'pic': 'http://p2.music.126.net/t3ogpTd1bIJpwokhkpBtwQ==/109951169829246225.jpg?param=300x300'}
#
# //{'type': 'kuake', 'title': '334.许嵩-有何不可.mp3', 'url': 'https://x.hook3.com/null.mp3', 'lrc': 'data:text/plain,[00:00.00]暂无歌词', 'url_kk': 'https://pan.quark.cn/s/deb18f869a7e'}

def musicjt():
    return None


def yy():
    return None

def gzjson(name, er, id,img,url,jsda_list):
    comic_info = {
        "音乐名": name,
        "歌手": er,
        "编号":id,
        "封面":img,
        "链接":url
    }
    jsda_list.append(comic_info)


import os
import requests
from urllib.parse import urlparse


def downyy(url,name,save_dir='./musicdownloads'):
    try:
        print(name)
        if not os.path.exists(save_dir):
            os.makedirs(save_dir)

        parsed_url = urlparse(url)
        file_name = name+'.mp3'


        save_path = os.path.join(save_dir, file_name)


        response = requests.get(url, stream=True)
        response.raise_for_status()

        with open(save_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)


    except requests.exceptions.RequestException as e:
        print(f"下载错误: {e}")
        return {
            'success': 0
            , 'message': '下载失败'
        }
    except Exception as e:
        print(f"发生错误: {e}")
        return {
            'success': 0
            , 'message': '下载错误'
        }
    return {
        'success':1
        ,'message':'下载成功'
    }

