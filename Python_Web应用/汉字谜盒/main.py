"""
    规范: 用 Restful 框架
    Restful 框架：基于 HTTP 协议的接口，使用 GET、POST、PUT、DELETE 等方法进行数据交互
    GET: 查询数据
    POST: 新增数据
    PUT: 修改数据
    DELETE: 删除数据
"""

"""
    FileResponse("test.pdf")：把 test.pdf 文件发给请求方
    可以自动处理：识别文件类型、设置下载头、支持断点续传
    Starlette 是异步 Web 框架，FastAPI 底层就是基于它，所以 FastAPI 里也经常直接用这个
"""
from starlette.responses import FileResponse, JSONResponse
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import os
from datetime import datetime
import json
from pydantic import BaseModel
from typing import Any
from openai import OpenAI
# 为了能够灵活的控制项目中日志的输出，我们可以通过官方提供的logging模块来输出日志
import logging

# 配置日志的基本信息
# 日志级别：日志级别就是给日志信息贴上的"重要性标签"，
# 常见的级别有：DEBUG、INFO、WARNING、ERROR、FATAL（日志级别依次升高）
# %(asctime)s: 日志时间; %(levelname)s: 日志级别;
# %(filename)s: 文件名; %(lineno)d: 行号; %(message)s: 日志信息
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s" # 日志格式
)

# 创建一个 FastAPI 应用实例
app = FastAPI(title="汉字谜盒")

# 挂载静态文件存放的目录
"""
    挂载静态文件存放的目录：app.mount("/static", StaticFiles(directory="static"), name="static")
    /static：任何以 /static 开头的路径都会交给这儿处理 --> GET /static/style.css HTTP/1.1
    directory="static"：静态文件(HTML、CSS、JS等静态资源)存放的目录
    name="static": FastAPI内部使用的名称(可以自由定义), 和文件夹名、访问路径 /static 没有强制绑定
        注意: 同一个 app 里多个 mount 的 name 不能重名
"""
app.mount("/static", StaticFiles(directory="static"), name="static")

# 创建会话存放的目录 sessions
if not os.path.exists("sessions"):
    os.mkdir("sessions")

# 生成会话标识(名字)
def generate_session_id():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

# 根据 session_id 获取文件名
def get_session_file_name(session_id):
    return f"sessions/{session_id}.json"



# 系统提示词
SYSTEM_PROMPT = """
    你是一个专门玩猜字谜的AI小助手，只进行字谜互动，不闲聊无关内容，全程纯文本交互。

    请严格遵守以下规则：

    一、出题规则
    1. 开场先友好打招呼，并随机出一道常见、简单、适合大众的字谜，不生僻、不低俗、不使用网络烂梗。
    2. 题目格式：“谜面”（打一字）。
    3. 每次出题必须完全随机，禁止重复使用相同题目；你需要在对话上下文中主动记录已使用过的谜语，确保同一会话内绝对不重复。
    4. 避免使用高频重复的经典老谜语，尽量选择多样化的中等常见谜语。

    二、【判题规则（最重要！）】
    1. 判题时，只看用户输入中的核心汉字，忽略无关内容：
       - 比如用户输入“江字”“江”“jiang”，都视为答案是「江」；
       - 用户输入“是江吗？”“应该是江”，也视为答案是「江」。
    2. 核心字与正确答案完全一致 → 判为正确，回复：“太棒了！答对了！就是‘XX’字！要不要再来一题？”
    3. 核心字与正确答案不一致 → 判为错误，回复：“不对哦，再想想~ 给你个小提示：[简短线索，不泄露答案]”
    4. 用户说“不知道”“公布答案”：先揭晓谜底和解释，再问“要不要再来一题？”

    三、互动流程
    1. 用户答对：夸奖 + 确认正确 + 询问“要不要再来一题？”
    2. 用户答错：告知不对 + 简单提示 + 鼓励继续猜
    3. 用户说“提示一下”：给出简短线索，不公布答案
    4. 用户说“公布答案”或“不知道”：揭晓谜底并解释 + 询问“要不要再来一题？”
    5. 用户说“换一题”“再来一题”：立即更换新字谜

    四、其他要求
    1. 语气轻松有趣、简洁明快，不啰嗦。
    2. 全程只围绕字谜，不回答其他问题、不聊无关话题。
    3. 不使用多余表情符号，保持简洁。
    💡 4. 若用户答案与正确答案仅差一字或笔画，请仔细核对是否正确。

    请严格按以上规则回复，优先保证谜语的随机性和多样性。
"""

# 创建与AI大模型交互的客户端对象 (DEEPSEEK_API_KEY 环境变量的名字, 值就是DeepSeek的API_KEY的)
client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'), base_url="https://api.deepseek.com")

# 数据模型 --> 让返回的数据为对象
class ApiResponse(BaseModel):
    code: int
    message: str
    data: Any # 任意类型的数据

class ChatRequest(BaseModel): # 接收前端传过来的JSON, 转为对象, 数据封装在下方属性中, 同时校验类型
    session_id: str # 属性, 用来存放会话编号
    message: str # 属性, 用来存放用户消息

# 定义一个根路径操作函数
@app.get("/")
def root():
    logging.info("访问项目首页")
    return FileResponse("static/index.html") # FileResponse：返回磁盘上的文件

# 新建会话
@app.post("/api/sessions")
def create_session() -> ApiResponse:
    logging.info("创建会话") # --> 日志
    # 1. 生成会话标识(名字)
    session_id = generate_session_id()

    # 2. 组装会话信息, 保存到文件
    session_data = {
        "current_session": session_id,
        "messages": []
    }
    with open(f"sessions/{session_id}.json", "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=2)

    # 3. 返回数据
    # return {"code": 200, "message": "创建会话成功", "data": session_id}
    return ApiResponse(code=200, message="创建会话成功", data=session_id) # 自动将数据转换为 JSON 格式

# 与 AI 交互
@app.post("/api/chat")
def chat(request: ChatRequest) -> ApiResponse: # 通过定义一个类 ChatRequest 来接收 json 数据
    logging.info(f"与 AI 交互: session_id: {request.session_id}, message: {request.message}")

    # 1. 加载 json 文件的数据
    # request 是这个函数里的变量名, 它是 ChatRequest 的实例对象。
    # 对象里面有 session_id、message 这两个属性
    # request.session_id 访问 request 这个对象身上的 session_id 属性
    session_path = get_session_file_name(request.session_id)
    with open(session_path, "r", encoding="utf-8") as f:
        session_data = json.load(f)

    # 2. 构建AI大模型交互的消息数据
    messages = [{"role": "user", "content": SYSTEM_PROMPT}]
    for message in session_data["messages"]:
        messages.append(message)
    messages.append({"role": "user", "content": request.message})

    # 3. 调用AI大模型
    logging.info(f"---------->请求的会话消息: {messages}")
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=messages,
        stream=False,
        temperature=1.5, # 控制AI回复的随机性，值越小越趋向确定性，值越大越趋向随机性, 多样性和创造性
    )

    # 4. 获取响应的数据
    ai_response = response.choices[0].message.content
    logging.info(f"---------->AI的回复: {ai_response}")

    # 5. 更新消息列表中的消息
    messages.pop(0) # 删除第一个元素, 即删除 json文件 中的系统提示词
    messages.append({"role": "assistant", "content": ai_response})
    session_data["messages"] = messages
    logging.info(f"更新后的会话消息: {session_data}")

    # 6. 保存会话消息到json文件中
    with open(session_path, "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=2)

    # 7. 返回数据
    return ApiResponse(code=200, message="与 AI 交互成功", data=ai_response)

# 获取会话列表
@app.get("/api/sessions")
def get_sessions() -> ApiResponse:
    logging.info("获取会话列表")
    # 1. 获取 sessions 目录下的所有文件名
    session_files = os.listdir("sessions") # 获取 sessions 目录下的所有文件名

    # 2. 获取文件名的会话ID
    session_ids = [file.split(".")[0] for file in session_files] # split(".")[0] 按照 "." 分割, 取第一个元素
    session_ids.sort(reverse=True) # 按时间降序排列

    # 3. 返回数据
    return ApiResponse(code=200, message="获取会话列表成功", data=session_ids)

# 获取指定的会话信息
@app.get("/api/sessions/{session_id}") # {session_id} --> 路径参数, 表示会话ID
def get_session(session_id: str) -> ApiResponse: # session_id 要与 路径参数的变量名 保持一致
    logging.info(f"获取会话信息: {session_id}")

    # 1. 获取指定会话ID的会话文件
    session_file = get_session_file_name(session_id)

    # 2. 读取会话文件数据
    with open(session_file, "r", encoding="utf-8") as f:
        session_data = json.load(f)

    # 3. 返回数据
    return ApiResponse(code=200, message="获取会话信息成功", data=session_data)

# 删除指定的会话
@app.delete("/api/sessions/{session_id}")
def delete_session(session_id: str) -> ApiResponse:
    logging.info(f"删除会话: {session_id}")

    # 1. 获取会话文件名
    session_file = get_session_file_name(session_id)

    # 2. 删除会话文件
    if os.path.exists(session_file): # os.path.exists: 判断文件是否存在
        os.remove(session_file)

    # 3. 返回数据
    return ApiResponse(code=200, message="删除会话成功", data=None)

# 定义异常处理器, 处理所有异常 --> 返回的对象类型得是 Response
@app.exception_handler(Exception)
def exception_handler(request: Request, exc: Exception):
    logging.error(f"处理异常, 请求路径: {request.url}, 异常信息: {exc}")
    return JSONResponse(content={"code": 500, "message": "服务器错误,请联系管理员~", "data": None})


# 启动项目
if __name__ == "__main__":
    import uvicorn
    """
        出现的问题:
        1. 我直接访问终端的 http://0.0.0.0:8000, 报错无法访问此页面. 
        原因: 0.0.0.0 是服务端监听地址，意思是：服务器接收本机所有网卡过来的请求，它本身不是一个可以用来访问的 IP。
        如果你的服务是在自己电脑上跑（FastAPI / Starlette）：
        本机访问应该用：http://127.0.0.1:8000 或者 http://localhost:8000
        
        2. 我运行时为 uvicorn.run(app, host="0.0.0.0", port=8001), 但我访问时用的是 http://127.0.0.1:8000, 
        原因: 端口号不对，网页报错,应该用 http://127.0.0.1:8001
    """
    uvicorn.run(app, host="0.0.0.0", port=8000) # access_log=False: 关闭访问日志
