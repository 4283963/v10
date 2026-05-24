# 🎬 电影封面墙 - Movie Wall

一个可视化的老电影管理系统，前后端分离架构。

## 项目结构

```
v10/
├── backend/           # 后端服务 (Python Flask)
│   ├── app.py        # Flask 主应用
│   ├── scanner.py    # 电影文件夹扫描器
│   ├── generate_posters.py  # 海报生成脚本
│   ├── movies/       # 存放电影文件的文件夹
│   └── posters/      # 存放海报图片的文件夹
└── frontend/         # 前端应用 (React + Three.js)
    ├── src/
    │   ├── App.jsx        # 3D封面墙主组件
    │   ├── MovieDetail.jsx # 电影详情弹窗
    │   ├── api.js         # API 请求封装
    │   └── main.jsx       # 入口文件
    └── package.json
```

## 快速开始

### 1. 启动后端服务

```bash
cd backend
pip install -r requirements.txt
python app.py
```

后端将在 `http://localhost:5000` 启动

### 2. 启动前端服务 (新终端)

```bash
cd frontend
npm install
npm run dev
```

前端将在 `http://localhost:3000` 启动

### 3. 访问应用

在浏览器中打开 `http://localhost:3000`

## 功能特性

### 后端 (Flask)
- 📂 扫描电影文件夹，识别视频文件
- 🎯 根据文件名猜测电影片名 (支持代号匹配)
- 🌐 模拟豆瓣/IMDb API 抓取电影信息
- 🖼️ 提供海报图片服务
- 📡 RESTful API 接口

### 前端 (React + Three.js)
- 🎥 3D 旋转封面墙展示
- 🖱️ 鼠标拖拽旋转视角
- 🔍 滚轮缩放
- 👆 点击封面查看电影详情
- ✨ 精美的悬停动画效果

## API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/movies` | 获取所有电影列表 |
| GET | `/api/movies/<code>` | 获取指定电影详情 |
| POST | `/api/scan` | 重新扫描电影文件夹 |

## 电影文件命名规则

扫描器会根据文件名识别电影，支持以下格式:
- `A001_肖申克的救赎.mp4` (代号+中文名)
- `A002.avi` (仅代号)
- `The_Godfather.mkv` (英文名)

支持的视频格式: `.mp4`, `.avi`, `.mkv`, `.mov`, `.wmv`, `.flv`, `.rmvb`, `.webm`, `.m4v`

## 已内置的电影数据库

系统内置了18部经典电影的数据:
- A001-A003: 肖申克的救赎、教父、霸王别姬
- B001-B003: 阿甘正传、泰坦尼克号、美丽人生
- C001-C003: 这个杀手不太冷、千与千寻、盗梦空间
- D001-D003: 星际穿越、无间道、海上钢琴师
- E001-E003: 辛德勒的名单、楚门的世界、让子弹飞
- F001-F003: 蝙蝠侠、忠犬八公、狮子王

## 自定义

### 添加新电影

1. 在 `backend/scanner.py` 的 `MOVIE_DATABASE` 列表中添加新电影信息
2. 在 `backend/movies/` 文件夹中放入对应的视频文件
3. 在 `backend/posters/` 文件夹中放入对应的海报图片 (命名为 `代号.jpg`)

### 重新生成海报

```bash
cd backend
python generate_posters.py
```

### 使用真实 API

如需接入真实的豆瓣/IMDb API，修改 `scanner.py` 中的 `MOVIE_DATABASE` 获取逻辑即可。
