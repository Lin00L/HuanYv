# 幻娱聚能站

> 一站式数字娱乐聚合平台 -- 集小说、漫画、音乐、影视资源搜索与 AI 智能推荐于一体

<p align="center">
  <img src="xm-pro - 副本/vue/src/assets/First/img1.png" alt="幻娱聚能站" width="600">
</p>

---

## 项目简介

**幻娱聚能站**（BugRobot）是一个基于 **Flask + Vue 3** 架构的全栈 Web 应用，旨在为用户提供一个统一的数字娱乐资源聚合入口。平台通过爬虫技术从多个公开资源站点采集数据，整合**网络小说、漫画、音乐、影视**四大娱乐内容模块，并接入 **讯飞星火大模型（Spark 4.0 Ultra）** 实现智能对话与个性化内容推荐。

### 核心亮点

- **四大资源模块**：小说、漫画、音乐、影视一站式搜索与浏览
- **AI 智能助手**：集成讯飞星火大模型，支持自由对话与基于用户行为的个性化推荐分析
- **用户系统**：完整的注册、登录、收藏、浏览记录管理功能
- **在线阅读/观看**：支持小说在线阅读、漫画在线浏览、影视在线播放、音乐在线收听
- **资源下载**：支持小说章节批量下载（TXT）、漫画章节下载（图片）

---

## 技术栈

| 层级 | 技术 | 说明 |
|:---:|------|------|
| **前端** | Vue 3 + Vite | 渐进式 JavaScript 框架，快速构建 |
| **UI 组件** | Element Plus | 基于 Vue 3 的桌面端组件库 |
| **前端路由** | Vue Router 4 | 单页应用路由管理 |
| **HTTP 请求** | Axios | 前后端通信 |
| **视频播放** | Video.js / HLS.js | 影视在线播放支持 |
| **后端框架** | Flask | Python 轻量级 Web 框架 |
| **跨域处理** | Flask-CORS | 前后端分离跨域支持 |
| **数据库** | MySQL (PyMySQL) | 用户数据、收藏、浏览记录存储 |
| **数据采集** | Requests + Parsel | HTTP 请求 + CSS/XPath 解析 |
| **AI 模型** | 讯飞星火 Spark 4.0 Ultra | 智能对话与推荐分析（WebSocket 接入） |
| **图标** | Element Plus Icons / FontAwesome | UI 图标库 |

---

## 项目结构

```
Bugjvneng/
├── BugRobot/                    # 后端 - Flask 应用
│   ├── app.py                   # 主应用入口，路由定义与业务逻辑
│   ├── novel.py                 # 小说模块：搜索、分类浏览、章节详情、在线阅读、下载
│   ├── novelxz.py               # 小说下载辅助模块
│   ├── manh.py                  # 漫画模块：搜索、分类浏览、章节详情、在线阅读、下载
│   ├── kkmanh.py                # 漫画辅助模块
│   ├── movie.py                 # 影视模块：搜索、分类浏览、详情解析、在线播放
│   ├── music.py                 # 音乐模块：搜索、在线播放、下载
│   └── sparkAPI.py              # 讯飞星火大模型 WebSocket 接口封装
│
├── xm-pro - 副本/               # 前端 - Vue 3 应用
│   └── vue/
│       ├── package.json          # 前端依赖配置
│       ├── vite.config.js        # Vite 构建配置（端口 7777）
│       └── src/
│           ├── App.vue           # 应用根组件
│           ├── main.js           # 应用入口（Element Plus + Vue Router）
│           ├── router/
│           │   └── index.js      # 路由配置（嵌套路由 + 路由守卫）
│           ├── assets/           # 静态资源（图片、全局样式）
│           ├── components/
│           │   └── MusicPlayer.vue  # 音乐播放器组件
│           └── views/            # 页面视图组件
│               ├── Login.vue         # 登录页
│               ├── Register.vue      # 注册页
│               ├── ForgetPassword.vue # 忘记密码页
│               ├── Home.vue          # 主布局（导航栏 + 路由出口）
│               ├── First.vue         # 首页（平台介绍与功能展示）
│               ├── Novel.vue         # 小说搜索与分类页
│               ├── NovelDetail.vue   # 小说详情页
│               ├── NovelChapter.vue  # 小说章节阅读页
│               ├── Comic.vue         # 漫画搜索与分类页
│               ├── comicDetail.vue   # 漫画详情页
│               ├── comicChapter.vue  # 漫画章节阅读页
│               ├── Movie.vue         # 影视搜索与分类页
│               ├── movieDetail.vue   # 影视详情页
│               ├── Show.vue          # 影视播放页
│               ├── Music.vue         # 音乐搜索与播放页
│               ├── AI.vue            # AI 智能助手页
│               ├── User.vue          # 个人中心（收藏 + 浏览记录）
│               ├── Admin.vue         # 管理员页
│               ├── Homee.vue         # 辅助主页
│               └── Anime.vue         # 动漫页
│
└── README.md                   # 本文件
```

---

## 截图预览

### 小说模块

| 小说资源首页 | 小说详情页 | 小说阅读页 |
|:---:|:---:|:---:|
| ![小说资源首页](screenshots/novel-list.png) | ![小说详情页](screenshots/novel-detail.png) | ![小说阅读页](screenshots/novel-reader.png) |

### 漫画模块

| 漫画资源首页 | 漫画详情页 | 漫画阅读页 |
|:---:|:---:|:---:|
| ![漫画资源首页](screenshots/comic-list.png) | ![漫画详情页](screenshots/comic-detail.png) | ![漫画阅读页](screenshots/comic-reader.png) |

### 影视模块

| 影视资源页 | 电影详情页 | 在线播放 |
|:---:|:---:|:---:|
| ![影视资源页](screenshots/movie-list.png) | ![电影详情页](screenshots/movie-detail.png) | ![在线播放](screenshots/movie-player.png) |

### 音乐模块

| 音乐资源页 |
|:---:|
| ![音乐资源页](screenshots/music-player.png) |

## 功能模块

### 1. 用户系统

| 功能 | API 路由 | 说明 |
|------|---------|------|
| 注册 | `POST /api/register` | 手机号 + 密码 + 验证码注册 |
| 登录 | `POST /api/login` | 手机号 + 密码登录，返回登录凭证 |
| 登录状态校验 | `POST /api/loginstatuscx` | 基于 phone + id 校验登录态 |
| 登录状态生成 | `POST /api/loginstatus` | 生成随机 6 位数 + 手机号作为登录令牌 |
| 忘记密码 | `POST /api/czmm` | 验证码校验后重置密码 |
| 收藏管理 | `POST /api/sc` / `POST /api/sccx` | 添加/取消/查询收藏 |
| 浏览记录 | `POST /api/zj` / `POST /api/zjcx` | 添加/删除/查询浏览记录 |

### 2. 小说模块

- **关键字搜索**：通过关键字搜索全网小说资源，返回书名、作者、简介、封面等信息
- **分类浏览**：支持玄幻、武侠、都市、历史、网游、科幻、女生、完本、排行榜等分类
- **小说详情**：展示书名、作者、简介、封面及完整章节目录
- **在线阅读**：支持逐章节在线阅读小说内容
- **批量下载**：支持按章节范围批量下载小说为 TXT 文件

### 3. 漫画模块

- **关键字搜索**：搜索漫画资源，返回漫画名、简介、封面
- **分类浏览**：支持修真、恋爱、校园、搞笑、悬疑、恐怖、灵异、穿越、古风等分类
- **漫画详情**：展示漫画名、作者、简介、封面及完整章节目录
- **在线阅读**：支持逐章节在线浏览漫画图片
- **批量下载**：支持按章节范围批量下载漫画图片

### 4. 影视模块

- **关键字搜索**：搜索影视资源，返回片名、出演信息、封面
- **分类浏览**：支持电影、电视剧、动漫、综艺、短剧五大分类，支持分页
- **影视详情**：展示影片封面、简介及完整选集列表
- **在线播放**：通过第三方解析接口实现在线视频播放，支持多线路切换

### 5. 音乐模块

- **歌曲搜索**：搜索音乐资源，返回歌名、歌手、封面、播放链接
- **在线播放**：支持在线音乐播放（集成播放器组件）
- **歌词显示**：支持 LRC 歌词同步显示
- **音乐下载**：支持 MP3 格式下载

### 6. AI 智能助手

- **自由对话**：基于讯飞星火 Spark 4.0 Ultra 大模型的智能聊天
- **个性化推荐**：根据用户收藏记录和浏览历史，AI 自动分析偏好并生成个性化推荐
- **流式响应**：基于 WebSocket 实现流式输出，实时返回生成内容

---

## 快速开始

### 环境要求

- **Python** 3.8+
- **Node.js** 16+
- **MySQL** 5.7+

### 1. 数据库配置

创建 MySQL 数据库及所需表结构：

```sql
CREATE DATABASE news DEFAULT CHARACTER SET utf8mb4;

USE news;

-- 用户表
CREATE TABLE users (
    phone VARCHAR(20) PRIMARY KEY,
    password VARCHAR(100) NOT NULL
);

-- 登录状态表
CREATE TABLE loginstatus (
    phone VARCHAR(20),
    id VARCHAR(30) PRIMARY KEY
);

-- 收藏表 (t: 0-小说, 1-漫画, 2-影视)
CREATE TABLE sc (
    phone VARCHAR(20),
    t INT,
    data VARCHAR(255),
    name VARCHAR(255)
);

-- 浏览记录表
CREATE TABLE zj (
    phone VARCHAR(20),
    t INT,
    data VARCHAR(255),
    name VARCHAR(255)
);
```

### 2. 后端启动

```bash
# 进入后端目录
cd BugRobot

# 安装 Python 依赖
pip install flask flask-cors pymysql requests parsel websocket-client

# 修改数据库连接信息（app.py 中第 9 行）
# conn = pymysql.connect(host='localhost', user='root', passwd='你的密码', db='news', port=3306, charset='utf8')

# 启动 Flask 后端服务（默认端口 5000）
python app.py
```

> **注意**：AI 功能需要配置讯飞星火 API 凭证。在 `app.py` 和 `sparkAPI.py` 中替换 `appid`、`api_key`、`api_secret` 为你自己的讯飞开放平台凭证。

### 3. 前端启动

```bash
# 进入前端目录
cd "xm-pro - 副本/vue"

# 安装前端依赖
npm install

# 启动开发服务器（端口 7777）
npm run dev
```

启动后访问 [http://localhost:7777](http://localhost:7777) 即可使用。

---

## API 接口一览

| 方法 | 路由 | 说明 |
|:----:|------|------|
| POST | `/api/login` | 用户登录 |
| POST | `/api/register` | 用户注册 |
| POST | `/api/loginstatus` | 生成登录状态令牌 |
| POST | `/api/loginstatuscx` | 校验登录状态 |
| POST | `/api/czmm` | 重置密码 |
| GET  | `/api/cap` | 发送验证码（模拟） |
| POST | `/api/novel` | 小说操作（type: 0-搜索, one-分类, two-详情, 3-阅读, 4-下载） |
| POST | `/api/comic` | 漫画操作（type: 0-搜索, one-分类, two-详情, 3-阅读, 4-下载） |
| POST | `/api/movie` | 影视操作（type: 0-搜索, one-分类, two-详情, 3-播放） |
| POST | `/api/music` | 音乐操作（type: 0-搜索, one-播放, two-详情, 3-资源, 4-下载） |
| POST | `/api/ai` | AI 对话 |
| POST | `/api/aifx` | AI 个性化分析推荐 |
| POST | `/api/sc` | 收藏操作（type: 0-添加, 1-取消, 2-查询） |
| POST | `/api/sccx` | 收藏查询/删除 |
| POST | `/api/zj` | 浏览记录操作（type: 0-添加, 1-删除, 2-查询） |
| POST | `/api/zjcx` | 浏览记录查询/删除 |

---

## 页面路由

| 页面 | 路径 | 说明 |
|------|------|------|
| 登录/注册 | `/login` `/register` | 用户认证入口 |
| 忘记密码 | `/password` | 密码重置页面 |
| 系统首页 | `/home/first` | 平台介绍与功能特性展示 |
| AI 助手 | `/home/ai` | AI 聊天界面（讯飞星火驱动） |
| 小说资源 | `/home/novel` | 小说搜索、分类、阅读 |
| 小说详情 | `/home/novel/:id` | 小说详情与章节列表 |
| 小说阅读 | `/home/novel/:id/read/:chapter` | 小说章节在线阅读 |
| 漫画资源 | `/home/comic` | 漫画搜索、分类、阅读 |
| 漫画详情 | `/home/comic/:id` | 漫画详情与章节列表 |
| 漫画阅读 | `/home/comic/:id/read/:chapter` | 漫画章节在线阅读 |
| 影视资源 | `/home/movie` | 影视搜索、分类、在线播放 |
| 影视详情 | `/home/movie/:id` | 影视详情与选集列表 |
| 影视播放 | `/home/movie/:id/:chapter` | 在线播放页面 |
| 音乐资源 | `/home/music` | 音乐搜索与播放 |
| 个人中心 | `/home/user` | 账号信息、收藏管理、浏览记录 |

---

## 架构设计

```
┌─────────────────────────────────────────────────────┐
│                    前端 (Vue 3)                       │
│   Element Plus UI  ·  Vue Router  ·  Axios          │
│   Video.js / HLS.js 播放器  ·  FontAwesome Icons     │
└────────────────────────┬────────────────────────────┘
                         │ HTTP (port 7777 → 5000)
┌────────────────────────▼────────────────────────────┐
│                  后端 (Flask)                         │
│   RESTful API  ·  Flask-CORS  ·  PyMySQL            │
├──────────────┬──────────────┬───────────────────────┤
│   爬虫模块    │   AI 模块    │     用户系统            │
│ Requests +   │  讯飞星火     │  登录/注册/收藏/记录    │
│ Parsel 解析   │  WebSocket   │  MySQL 持久化          │
└──────┬───────┴──────┬───────┴───────────┬───────────┘
       │              │                  │
       ▼              ▼                  ▼
  资源数据源     讯飞开放平台          MySQL 数据库
  (小说/漫画/     (Spark 4.0)         (用户/收藏/记录)
   影视/音乐)
```

---

## 数据库表结构

### users（用户表）

| 字段 | 类型 | 说明 |
|------|------|------|
| phone | VARCHAR(20) | 手机号（主键） |
| password | VARCHAR(100) | 密码 |

### loginstatus（登录状态表）

| 字段 | 类型 | 说明 |
|------|------|------|
| phone | VARCHAR(20) | 手机号 |
| id | VARCHAR(30) | 登录令牌（主键） |

### sc（收藏表）

| 字段 | 类型 | 说明 |
|------|------|------|
| phone | VARCHAR(20) | 用户手机号 |
| t | INT | 类型（0-小说, 1-漫画, 2-影视） |
| data | VARCHAR(255) | 资源标识 |
| name | VARCHAR(255) | 资源名称 |

### zj（浏览记录表）

| 字段 | 类型 | 说明 |
|------|------|------|
| phone | VARCHAR(20) | 用户手机号 |
| t | INT | 类型（0-小说, 1-漫画, 2-影视） |
| data | VARCHAR(255) | 资源标识 |
| name | VARCHAR(255) | 资源名称 |

---

## 许可证

本项目仅供学习交流使用，请勿用于商业用途。资源采集模块涉及的第三方站点数据版权归原作者所有。

---

## 致谢

- [Vue.js](https://vuejs.org/) - 渐进式 JavaScript 框架
- [Flask](https://flask.palletsprojects.com/) - Python Web 框架
- [Element Plus](https://element-plus.org/) - Vue 3 组件库
- [讯飞星火大模型](https://xinghuo.xfyun.cn/) - AI 智能对话
- [Video.js](https://videojs.com/) - 视频播放器
