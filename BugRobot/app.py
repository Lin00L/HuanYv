import logging
import random
from novel import search as search_novel
from novel import ymzs
from novel import noveljt
from novel import xswz
from novel import downxs
import pymysql
from flask import Flask, jsonify,request
from flask_cors import CORS
from manh import search as search_comic
from manh import cymzs
from manh import comicjt
from manh import mh
from manh import downmh
from music import search as search_music
from music import musicjt
from music import yy
from music import downyy
from movie import search as search_movie
from movie import yymzs
from movie import moviejt
from movie import ys
from sparkAPI import dmx

conn = pymysql.connect(host='localhost', user='root', passwd='258036', db='news', port=3306, charset='utf8')
cur = conn.cursor()
app = Flask(__name__)
CORS(app)  # 解决跨域问题


@app.route('/api/welcome', methods=['GET'])
def get_data():
    return jsonify({
        'phone':''
    })
@app.route('/api/loginstatuscx', methods=['POST'])
def loginstatuscx():
    id=request.get_json().get('id')
    phone=request.get_json().get('phone')
    sql = f"SELECT * FROM loginstatus WHERE phone='{phone}' AND id='{id}'"
    cur.execute(sql)
    if cur.rowcount == 0:
        return jsonify({
            'success':0
        })
    else:
        return jsonify({
            'success': 1
        })

@app.route('/api/loginstatus', methods=['POST'])
def loginstatus():
    phone = request.get_json().get('phone')
    id=''
    for i in range(6):
        id+=random.choice('0123456789')
    id=id+phone
    sql = f"INSERT INTO loginstatus (phone,id) VALUES ('{phone}', '{id}') ON DUPLICATE KEY UPDATE id = VALUES(id);"
    cur.execute(sql)
    conn.commit()
    if cur.rowcount != 0:
        return jsonify({
            'success': 1,
            'id': id
        }), 200
    else:
        return jsonify({
            'success': 0,
            'id': ''
        }), 200

@app.route('/api/cap', methods=['GET'])
def cap():
    return jsonify({
        "success": 1,
        "message": "验证码发送成功!",
    }), 200

@app.route('/api/czmm', methods=['POST'])
def czmm():
    request_data = request.get_json()
    phone = request_data.get('phone')
    yzm = request_data.get('captcha')
    if yzm == "5566":
        try:
            sql = f"UPDATE users SET password = '123456' WHERE phone = {phone}"
            cur.execute(sql)
            conn.commit()
            if cur.rowcount == 1:

                return jsonify({
                    "success": 1,
                    "message": "密码重置成功!",
                }), 200
            else:

                return jsonify({
                    "success": 0,
                    "message": "密码重置失败或已经重置过密码!",
                }), 200
        except Exception as e:
            conn.rollback()

            return jsonify({
                "success": 0,
                "message": "重置密码失败!",
            }), 200
    else:
        return jsonify({
            "success": 0,
            "message": "验证码错误，请联系开发者获取!",
        }), 200

@app.route('/api/novel', methods=['POST'])
def novel():
    request_data = request.get_json()
    type = request_data.get('type')
    keyword = request_data.get('keyword')
    if type=='0':
        return search_novel(keyword)
    elif type=='one':
        return ymzs(keyword)
    elif type=="two":
        return noveljt(keyword)
    elif type=="3":
        return xswz(keyword)
    elif type=="4":
        sta = request_data.get('sta')
        end = request_data.get('end')
        return downxs(keyword,sta,end)

@app.route('/api/ai', methods=['POST'])
def ai():
    request_data = request.get_json()
    keyword = request_data.get('keyword')
    res=dmx(appid='1562f943',api_secret='YTNkYTE3MjkyMWMyODA3MTBkNTkyM2Zm',api_key='2cdbcc531505a58d8ce79bd2fb86d416',Spark_url ='wss://spark-api.xf-yun.com/v4.0/chat',domain = "4.0Ultra",query=keyword)
    res=res.replace('#','')
    res = res.replace('*', '')
    res = res.replace('-', '')
    return res
@app.route('/api/aifx', methods=['POST'])
def aifx():
    request_data = request.get_json()
    phone = request_data.get('phone')
    sql = "SELECT * FROM sc WHERE phone = %s"
    cur.execute(sql, (phone))
    sc_results = cur.fetchall()
    # for row in results:
    #     sc.append(row)
    # sql = "SELECT * FROM zj WHERE phone = %s"
    cur.execute(sql, (phone))
    zj_results = cur.fetchall()
    # for row in results:
    #     zj.append(row)
        # 处理查询结果，提取所需字段（假设表中有name字段）
    sc_names = [row[3] for row in sc_results] if sc_results else []
    zj_names = [row[3] for row in zj_results] if zj_results else []
    sc_lxs = [row[0] for row in sc_results] if sc_results else []
    zj_lxs = [row[0] for row in zj_results] if zj_results else []
    scxx=''
    zjxx=''
    for i in range(len(sc_names)):
        if (sc_lxs[i]==0):
            sc_lxs[i]='小说'
        elif (sc_lxs[i]==1):
            sc_lxs[i] = '漫画'
        elif (sc_lxs[i]==2):
            sc_lxs[i] = '影视'
        if (zj_lxs[i]==0):
            zj_lxs[i]='小说'
        elif (zj_lxs[i]==1):
            zj_lxs[i] = '漫画'
        elif (zj_lxs[i]==2):
            zj_lxs[i] = '影视'
        scxx+=sc_lxs[i]+':'+sc_names[i]
        zjxx+=zj_lxs[i]+':'+zj_names[i]
    # 构建查询关键词
    keyword = f'我的收藏:{scxx},我的最近浏览有:{zjxx},给出分析结果并给出一些相应推荐'
    res=dmx(appid='1562f943',api_secret='YTNkYTE3MjkyMWMyODA3MTBkNTkyM2Zm',api_key='2cdbcc531505a58d8ce79bd2fb86d416',Spark_url ='wss://spark-api.xf-yun.com/v4.0/chat',domain = "4.0Ultra",query=keyword)
    res=res.replace('#','')
    res = res.replace('*', '')
    res = res.replace('-', '')
    return res
@app.route('/api/movie', methods=['POST'])
def movie():
    request_data = request.get_json()
    type = request_data.get('type')
    keyword = request_data.get('keyword')
    page = request_data.get('page')

    if type=='0':
        return search_movie(keyword,page)
    elif type=='one':
        return yymzs(keyword,page)
    elif type=="two":
        return ys(keyword)
    elif type=="3":
        list=keyword.split('/')
        return moviejt('/detail/'+list[2])
@app.route('/api/comic', methods=['POST'])
def comic():
    request_data = request.get_json()
    type = request_data.get('type')
    keyword = request_data.get('keyword')

    if type=='0':
        return search_comic(keyword)
    elif type=='one':
        return cymzs(keyword)
    elif type=="two":
        return comicjt(keyword)
    elif type=="3":
        return mh(keyword)
    elif type=="4":
        sta = request_data.get('sta')
        end = request_data.get('end')
        return downmh(keyword,sta,end)
@app.route('/api/music', methods=['POST'])
def music():
    request_data = request.get_json()
    type = request_data.get('type')
    name = request_data.get('name')
    keyword = request_data.get('keyword')
    if type=='0':
        return search_music(keyword)
    elif type=='one':
        return search_music(keyword)
    elif type=="two":
        return musicjt(keyword)
    elif type=="3":
        return yy(keyword)
    elif type=="4":
        return downyy(keyword,name)
@app.route('/api/usersinfo', methods=['POST'])
def usersinfo():
    return
@app.route('/api/sc', methods=['POST'])
def sc():
    request_data = request.get_json()
    t=request_data.get('t')
    phone = request_data.get('phone')
    data = request_data.get('data')
    type = request_data.get('type')
    name = request_data.get('name')

    if type==0:
        values = (phone, t,data,name)
        sql = "INSERT INTO sc (phone,t,data,name) VALUES (%s, %s,%s,%s)"
        cur.execute(sql, values)
        conn.commit()
        if cur.rowcount == 1:

            return jsonify({
                "success": 1,
                "message": "收藏成功!",
            }), 200
    elif type==1:
        sql = "DELETE FROM sc WHERE phone = %s AND t = %s AND data = %s"
        cur.execute(sql, (phone, t, data))
        conn.commit()
        if cur.rowcount == 1:

            return jsonify({
                "success": 1,
                "message": "取消收藏成功!",
            }), 200
    elif type==2:
        sql = "SELECT * FROM sc WHERE phone = %s AND t = %s AND data = %s"
        cur.execute(sql, (phone, t, data))
        if cur.rowcount != 0:
            return jsonify({
                "success": 1,
                "message": "查询成功!",
            }), 200
        else:
            return jsonify({
                "success": 0,
                "message": "查询失败!",
            }), 200

@app.route('/api/sccx', methods=['POST'])
def sccx():
    request_data = request.get_json()
    phone = request_data.get('phone')
    type = request_data.get('type')
    if type==0:
        sql = "SELECT * FROM sc WHERE phone = %s"
        cur.execute(sql, (phone))
        results = cur.fetchall()
        data = []
        for row in results:
            data.append(row)
        return jsonify(data), 200
    elif type==1:
        t=request_data.get('t')
        data = request_data.get('data')
        sql = "DELETE FROM sc WHERE phone = %s AND t = %s AND data = %s"
        cur.execute(sql, (phone, t, data))
        conn.commit()
        if cur.rowcount == 1:

            return jsonify({
                "success": 1,
                "message": "取消收藏成功!",
            }), 200
        else :
            return jsonify({
                "success": 1,
                "message": "取消收藏失败!",
            }), 200
@app.route('/api/zj', methods=['POST'])
def zj():
    request_data = request.get_json()
    t=request_data.get('t')
    phone = request_data.get('phone')
    data = request_data.get('data')
    type = request_data.get('type')
    name = request_data.get('name')

    if type==0:
        values = (phone, t,data,name)
        sql = "INSERT INTO zj (phone,t,data,name) VALUES (%s, %s,%s,%s)"
        cur.execute(sql, values)
        conn.commit()
        if cur.rowcount == 1:

            return jsonify({
                "success": 1,
                "message": "插入成功!",
            }), 200
    elif type==1:
        sql = "DELETE FROM zj WHERE phone = %s AND t = %s AND data = %s"
        cur.execute(sql, (phone, t, data))
        conn.commit()
        if cur.rowcount == 1:

            return jsonify({
                "success": 1,
                "message": "删除成功!",
            }), 200
    elif type==2:
        sql = "SELECT * FROM zj WHERE phone = %s AND t = %s AND data = %s"
        cur.execute(sql, (phone, t, data))
        if cur.rowcount != 0:
            return jsonify({
                "success": 1,
                "message": "查询成功!",
            }), 200
        else:
            return jsonify({
                "success": 0,
                "message": "查询失败!",
            }), 200

@app.route('/api/zjcx', methods=['POST'])
def zjcx():
    request_data = request.get_json()
    phone = request_data.get('phone')
    type = request_data.get('type')
    if type==0:
        sql = "SELECT * FROM zj WHERE phone = %s"
        cur.execute(sql, (phone))
        results = cur.fetchall()
        data = []
        for row in results:
            data.append(row)
        return jsonify(data), 200
    elif type==1:
        t=request_data.get('t')
        data = request_data.get('data')
        sql = "DELETE FROM zj WHERE phone = %s AND t = %s AND data = %s"
        cur.execute(sql, (phone, t, data))
        conn.commit()
        if cur.rowcount == 1:

            return jsonify({
                "success": 1,
                "message": "删除成功!",
            }), 200
        else :
            return jsonify({
                "success": 1,
                "message": "删除失败!",
            }), 200


@app.route('/api/register', methods=['POST'])
def register():
    # 获取请求数据
    request_data = request.get_json()
    phone = request_data.get('phone')
    password = request_data.get('password')
    yzm=request_data.get('captcha')

    # 校验参数
    if not phone or not password or not yzm:
        return jsonify({
            "success": 0,
            "message": "手机号和密码或验证码不能为空!",
        }), 400
    if yzm=="3344":
        try:
            values = (phone, password)
            sql = "INSERT INTO users (phone,password) VALUES (%s, %s)"
            cur.execute(sql, values)
            conn.commit()

            if cur.rowcount == 1:

                return jsonify({
                    "success": 1,
                    "message": "注册成功!",
                }), 200
            else:

                return jsonify({
                    "success": 0,
                    "message": "注册失败!",
                }), 200

        except Exception as e:
            conn.rollback()

            return jsonify({
                "success": 0,
                "message": "注册失败!",
            }), 200
    else :
        return jsonify({
            "success": 0,
            "message": "验证码错误，请联系开发者获取!",
        }),200


@app.route('/api/login', methods=['POST'])
def login():
    try:
        # 获取请求数据
        request_data = request.get_json()
        phone = request_data.get('phone')
        password = request_data.get('password')
        # 校验参数
        if not phone or not password:
            return jsonify({
                "success": 0,
                "message": "手机号和密码不能为空!",
            }), 400

        sql = f"SELECT * FROM users WHERE phone='{phone}'"
        cur.execute(sql)
        if cur.rowcount == 0:
            return jsonify({
                "success": 0,
                "message": "此账号不存在，请先注册!",
            }), 200
        else:
            sql = f"SELECT * FROM users WHERE phone='{phone}' AND password='{password}'"
            cur.execute(sql)
            if cur.rowcount != 0:
                return jsonify({
                    "success": 1,
                    "message": "登录成功!",
                }), 200
            else:
                return jsonify({
                "success" : 0,
                "message": "密码错误!",
            }), 200

    except Exception as e:
        logging.error(f"登录处理错误: {str(e)}")
        return jsonify({
            "code": 500,
            "message": "服务器内部错误!"
        }), 500

if __name__ == '__main__':
    app.run(port=5000)
