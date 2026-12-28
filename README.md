# Python-Learning-Journey

记录 Python 学习过程的练习仓库，内容从基础语法开始，逐步覆盖 AI 应用、爬虫、数据分析和 Web 应用。

## 学习模块

| 模块 | 主要内容 |
|---|---|
| `Python入门` | PyCharm 环境、第一个 Python 程序、基础输入输出 |
| `Python核心语法` | 数据类型、流程控制、数据容器、函数、模块、包、面向对象、异常处理 |
| `AI应用` | 文件操作、DeepSeek API、Ollama、Streamlit、JSON、AI 伙伴 |
| `Python爬虫` | requests、lxml/xpath、CSV、正则表达式、电影榜单抓取 |
| `数据分析` | Jupyter Notebook、Pandas、Matplotlib、TMDB 电影榜单分析 |
| `Python_Web应用` | 面向对象高级、图书管理系统、FastAPI 汉字谜盒项目 |

## 各模块说明

### 1. Python入门

Python 入门练习，用来熟悉 PyCharm 的运行环境和 Python 的基本写法，完成第一个 Python 程序和基础输入输出练习。

### 2. Python核心语法

- **数据存储与运算**：Python 基本数据类型、输入输出、运算符、字符串拼接与格式化、基本运算
- **流程控制语句**：`if` 条件判断、`match` 模式匹配、`for` 循环、`while` 循环
- **数据容器**：`list`、`str`、`tuple`、`dict`、`set`
- **函数**：函数基础、函数进阶
- **导入模块**：学习导入模块的方式
- **自定义模块**：创建并导入自定义模块
- **utils**：存放通用工具函数，包含 `__init__.py` 作为包的标识
- **包**：调用 `utils` 中的功能
- **面向对象编程**：类与对象、封装、继承、多态等，完成教务管理系统和购物车管理系统练习
- **异常处理**：异常捕获与处理，并对教务管理系统案例进行异常处理改造

### 3. AI应用

- 文件基本操作与扩展操作
- 把 API Key 配置成环境变量，通过 `os` 模块读取
- 使用 `openai` 库调用 DeepSeek 官方模型
- 使用 Ollama 调用本地部署的 `deepseek-r1:8b`
- Streamlit 网页界面基础
- 使用 `json` 模块读写和解析 JSON 数据
- **AI 伙伴小项目**：结合流式输出、`datetime` 获取系统时间和多轮对话，实现可持续对话的 AI 伙伴

### 4. Python爬虫

- 爬虫基本流程和 robots 协议
- 使用 `requests` 发送 HTTP 请求抓取网页
- 使用 `lxml` + `xpath` 解析 HTML、提取数据，在 `resources/仙逆人物志.html` 上练习 XPath
- CSV 文件基础与 `csv` 模块读写
- 正则表达式基础与 `re` 模块
- **电影榜单案例**：爬取高分电影榜单 Top100 数据并保存为 CSV，再使用正则表达式清洗数据

### 5. 数据分析

- Jupyter Notebook 基本使用
- Pandas `DataFrame` 与 `Series`
- 数据读取、查看、筛选、排序、`groupby` 分组统计、数据清洗
- Matplotlib 折线图、柱状图、饼图可视化
- **TMDB-TOP300 电影榜单分析**：统计每年电影数量、不同语言和类型分布、评分占比，并生成可视化图表

### 6. Python_Web应用

- **面向对象高级**：封装、私有属性与私有方法、继承、方法重写、多继承、多态、鸭子类型
- **图书管理系统综合案例**：使用抽象类 `ABC` 和 `@abstractmethod` 定义会员规范，普通会员与 VIP 会员实现不同借阅数量；通过 JSON 文件加载图书和会员数据，实现会员登录、借书、还书和借阅列表查询
- **汉字谜盒项目**：基于 FastAPI 的猜字谜 AI 小游戏
  - 使用 Pydantic `BaseModel` 做请求与响应校验：`ChatRequest` 接收前端 JSON，`ApiResponse` 统一响应格式
  - 使用 `StaticFiles` 挂载 `static` 下的 HTML、CSS、JS，使用 `FileResponse` 返回首页
  - 会话数据以 JSON 文件持久化保存在 `sessions` 目录
  - 调用 DeepSeek 的 `deepseek-flash` 模型完成出题与判题
  - 提供 `POST /api/sessions`、`GET /api/sessions`、`GET /api/sessions/{session_id}`、`DELETE /api/sessions/{session_id}`、`POST /api/chat` 等接口
  - 使用 `logging` 记录运行日志，并定义全局异常处理器统一返回错误信息

## 环境依赖

- Python 3.14.10
- 第三方库：`streamlit`、`openai`、`lxml`、`requests`、`pandas`、`matplotlib`、`jupyter`、`fastapi`、`uvicorn`

DeepSeek 的 API Key 通过环境变量配置，**不要直接把密钥写在代码里**。

## 运行方式

- 普通 `.py` 练习文件：在 PyCharm 中右键运行，或在终端执行：

```bash
python 文件名.py
```

- 汉字谜盒项目：

```bash
cd Python_Web应用/汉字谜盒
python main.py
```

启动后在浏览器访问 `http://127.0.0.1:8000`。代码监听的是 `0.0.0.0:8000`，本机访问使用 `127.0.0.1:8000` 即可。
