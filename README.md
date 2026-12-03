# Python-Learning-Journey
用来记录我的 Python 学习路程

## 项目结构
- **Python入门**：Python 入门练习
- **Python核心语法**：数据类型、流程控制、数据容器、函数、模块、包、面向对象、异常处理
- **AI应用**：文件操作、DeepSeek API 调用、Streamlit、JSON、AI 伙伴小项目
- **Python爬虫**：requests 抓网页、lxml/xpath 解析、CSV、正则表达式、电影榜单抓取案例
- **数据分析**：Jupyter Notebook、Pandas 数据处理、Matplotlib 可视化、电影榜单分析案例
- **Python_Web应用**：面向对象高级、图书管理系统综合案例、FastAPI 汉字谜盒项目

## 目录说明
### 1. Python入门
Python 入门练习，用来熟悉 PyCharm 的运行环境和 Python 的基本写法，完成了第一个 Python 程序和基础输入输出的练习

### 2. Python核心语法
- **数据存储与运算**：学习了 Python 中基本的数据类型、输入与输出、运算符、字符串的拼接与格式化、数据的基本运算
- **流程控制语句**：学习了 if 条件判断、match 模式匹配、for、while 循环
- **数据容器**：学习了 list（列表）、string（字符串）、tuple（元组）、dict（字典）、set（集合）
- **函数**：学习了函数基础、函数进阶
- **导入模块**：学习了怎么导入模块
- **自定义模块**：学习了怎么自定义模块，怎么导入自定义模块
- **utils**：存放通用工具函数的文件夹，把重复用到的小功能单独抽出来，方便别的代码调用和管理，有 `__init__.py` 作为标识
- **包**：学习怎么调用 utils 中的功能
- **面向对象编程**：学习了面向对象的基础知识，完成了一个教务管理系统的小项目案例，在此基础上完成了购物车管理系统的练习
- **异常处理**：学习了怎么处理异常，在此基础上处理了教务管理系统小项目案例出现的异常

### 3. AI应用
- 学习了文件的基本操作和扩展操作
- 学习了把 API_KEY 配置成环境变量，通过 os 模块读取，使用 `openai` 库调用 DeepSeek 官方模型，以及本地 Ollama 部署的 deepseek-r1:8b
- 学习了 Streamlit 网页界面的基础
- 学习了基于 json 模块对 JSON 数据的读写与解析
- 基于以上基础完成了 AI 伙伴小项目的练习，包括学习了怎么流式输出，使用 datetime 模块获得系统时间，最终实现了一个可以持续对话的 AI 伙伴

### 4. Python爬虫
- 了解爬虫的基本流程和 robots 协议，使用 requests 发送 HTTP 请求抓取网页
- 使用 lxml 配合 xpath 语法解析 HTML、提取数据，在 `resources/仙逆人物志.html` 上练习 xpath 的各种写法
- 学习到了什么是 CSV 文件，学会了怎么操作 CSV 文件，推荐方式是使用 csv 模块
- 学习了正则表达式基础和正则表达式基本语法，需要使用 re 模块
- 在这些基础上完成了爬取高分电影榜单 Top100 数据，并保存在 CSV 文件中的案例，最后利用正则表达式对这些数据进行数据清洗

### 5. 数据分析
- 学习了 Jupyter Notebook 的基本使用，在 Notebook 中边写边运行代码
- 学习了 Pandas 的 DataFrame 和 Series 两种数据结构，以及数据的读取、查看、筛选、排序、分组统计（groupby）、数据清洗等基础操作
- 学习了 Matplotlib 的基础绘图，使用折线图、柱状图、饼图对数据进行可视化展示
- 在这些基础上完成了 TMDB-TOP300 电影榜单分析案例，统计每年电影数量、不同语言和类型分布、评分占比，并生成对应的图表

### 6. Python_Web应用
- **面向对象高级**：在面向对象基础之上，进一步学习了封装（私有属性与私有方法）、继承、方法重写、多继承、多态以及鸭子类型，分别用单独的练习文件逐个验证
- **图书管理系统综合案例**：使用抽象类 `ABC` 和抽象方法 `@abstractmethod` 定义会员规范，普通会员和 VIP 会员作为子类实现不同的最大借阅数量；通过 json 文件加载图书和会员数据，实现会员登录、借书、还书、查看借阅列表等功能，综合运用了封装、继承、多态和 JSON 数据读写
- **汉字谜盒项目**：基于 FastAPI 搭建的猜字谜 AI 小游戏。使用 Pydantic 的 BaseModel 做请求与响应的数据校验（ChatRequest 接收前端 JSON，ApiResponse 统一返回格式），用 StaticFiles 挂载 static 目录下的静态页面（HTML、CSS、JS），通过 FileResponse 返回首页；会话数据以 json 文件持久化保存在 sessions 目录，调用 DeepSeek 的 deepseek-flash 模型完成出题与判题；提供新建会话（POST /api/sessions）、会话列表（GET /api/sessions）、会话详情（GET /api/sessions/{session_id}）、删除会话（DELETE /api/sessions/{session_id}）、与 AI 对话（POST /api/chat）等接口；使用 logging 模块记录运行日志，并定义了全局异常处理器统一返回错误信息

## 环境依赖
- Python 3.14.10
- 第三方库：`streamlit`、`openai`、`lxml`、`requests`、`pandas`、`matplotlib`、`jupyter`、`fastapi`、`uvicorn`
- DeepSeek 的 API_KEY 通过环境变量配置，**不要直接把密钥写在代码内**

## 运行方式
- 普通的 `.py` 练习文件：在 PyCharm 中右键直接运行，或在终端执行 `python 文件名.py`
- 汉字谜盒项目：进入 `Python_Web应用/汉字谜盒` 目录后执行 `python main.py`，启动后在浏览器访问 `http://127.0.0.1:8000`（代码中监听的是 0.0.0.0:8000，本机访问用 127.0.0.1）
