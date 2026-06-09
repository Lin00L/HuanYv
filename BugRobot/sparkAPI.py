import threading
import websocket
import json
import ssl
import base64
import hashlib
import hmac
from datetime import datetime
from time import mktime
from urllib.parse import urlparse, urlencode
from wsgiref.handlers import format_date_time
import time


class Ws_Param(object):
    def __init__(self, APPID, APIKey, APISecret, gpt_url):
        self.APPID = APPID
        self.APIKey = APIKey
        self.APISecret = APISecret
        self.host = urlparse(gpt_url).netloc
        self.path = urlparse(gpt_url).path
        self.gpt_url = gpt_url

        # 添加实例变量存储结果和同步事件
        self.result = ""  # 存储API返回的最终结果
        self.completed = threading.Event()  # 线程同步事件
        self.error = None  # 存储错误信息

    def create_url(self):
        now = datetime.now()
        date = format_date_time(mktime(now.timetuple()))

        signature_origin = "host: " + self.host + "\n"
        signature_origin += "date: " + date + "\n"
        signature_origin += "GET " + self.path + " HTTP/one.one"

        signature_sha = hmac.new(
            self.APISecret.encode('utf-8'),
            signature_origin.encode('utf-8'),
            digestmod=hashlib.sha256
        ).digest()

        signature_sha_base64 = base64.b64encode(signature_sha).decode(encoding='utf-8')
        authorization_origin = f'api_key="{self.APIKey}", algorithm="hmac-sha256", headers="host date request-line", signature="{signature_sha_base64}"'
        authorization = base64.b64encode(authorization_origin.encode('utf-8')).decode(encoding='utf-8')

        v = {
            "authorization": authorization,
            "date": date,
            "host": self.host
        }
        return self.gpt_url + '?' + urlencode(v)


def on_message(ws, message):
    try:
        data = json.loads(message)
        code = data['header']['code']
        if code != 0:
            error_msg = f'API错误: {code}, 消息: {data["header"]["message"]}'
            ws.ws_param.error = error_msg
            ws.ws_param.completed.set()
        else:
            choices = data["payload"]["choices"]
            content = choices["text"][0]["content"]
            status = choices["status"]

            # 追加内容到结果
            ws.ws_param.result += content

            if status == 2:  # 会话结束
                ws.ws_param.completed.set()

    except Exception as e:
        ws.ws_param.error = f"处理消息时出错: {str(e)}"
        ws.ws_param.completed.set()


def on_error(ws, error):
    error_msg = f"WebSocket错误: {str(error)}"
    ws.ws_param.error = error_msg
    ws.ws_param.completed.set()


def on_close(ws, close_status_code, close_msg):
    # 确保在没有收到结束标志时也结束等待
    if not ws.ws_param.completed.is_set():
        ws.ws_param.completed.set()


def on_open(ws):
    def run(*args):
        try:
            data = json.dumps({
                "header": {"app_id": ws.ws_param.APPID, "uid": "1234"},
                "parameter": {
                    "chat": {
                        "domain": ws.domain,
                        "temperature": 0.5,
                        "max_tokens": 4096,
                        "auditing": "default",
                    }
                },
                "payload": {
                    "message": {
                        "text": [{"role": "user", "content": ws.query}]
                    }
                }
            })
            ws.send(data)
        except Exception as e:
            ws.ws_param.error = f"发送请求时出错: {str(e)}"
            ws.ws_param.completed.set()

    # 启动发送线程
    threading.Thread(target=run).start()


def dmx(appid, api_secret, api_key, Spark_url, domain, query, timeout=60):
    """
    调用星火大模型API
    参数:
    appid, api_secret, api_key - API凭证
    Spark_url - WebSocket URL
    domain - 领域设置
    query - 用户提问
    timeout - 最长等待时间(秒)
    """
    ws_param = Ws_Param(appid, api_key, api_secret, Spark_url)
    ws = websocket.WebSocketApp(
        ws_param.create_url(),
        on_message=on_message,
        on_error=on_error,
        on_close=on_close,
        on_open=on_open
    )

    # 绑定参数
    ws.ws_param = ws_param
    ws.query = query
    ws.domain = domain

    # 启动WebSocket线程
    ws_thread = threading.Thread(
        target=ws.run_forever,
        kwargs={"sslopt": {"cert_reqs": ssl.CERT_NONE}}
    )
    ws_thread.daemon = True
    ws_thread.start()

    # 等待完成事件，最多等待timeout秒
    completed = ws_param.completed.wait(timeout=timeout)

    # 检查是否正常完成
    if not completed:
        # 超时处理
        ws_param.error = f"请求超时({timeout}秒)"

        # 尝试关闭连接
        try:
            if ws.sock and ws.sock.connected:
                ws.close()
        except:
            pass

    # 确保线程结束
    if ws_thread.is_alive():
        try:
            ws.close()
        except:
            pass
        ws_thread.join(timeout=2)

    # 返回结果或错误
    if ws_param.error:
        raise Exception(ws_param.error)

    return ws_param.result




# if __name__ == "__main__":
#     dmx(
#         appid="1562f943",
#         api_secret="YTNkYTE3MjkyMWMyODA3MTBkNTkyM2Zm",
#         api_key="2cdbcc531505a58d8ce79bd2fb86d416",
#         #appid、api_secret、api_key三个服务认证信息请前往开放平台控制台查看（https://console.xfyun.cn/services/bm35）
#         #Spark_url="wss://spark-api.xf-yun.com/v3.5/chat",      # Max环境的地址
# 		# Spark_url = "wss://spark-api.xf-yun.com/v4.0/chat"  # 4.0Ultra环境的地址
#         # Spark_url = "wss://spark-api.xf-yun.com/v3.one/chat"  # Pro环境的地址
#         Spark_url = "wss://spark-api.xf-yun.com/v1.one/chat", # Lite环境的地址
#         #domain="generalv3.5",     # Max版本
# 		# domain = "4.0Ultra"     # 4.0Ultra 版本
#         # domain = "generalv3"    # Pro版本
#         domain = "lite",# Lite版本址
#         query="给我写一篇100字的作文，题材任意"
#     )

    #query=query