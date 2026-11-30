#-------------------------------------------------Web-------------------------------------------------
"""
    # Web：全球广域网，也称为万维网（wwwWorldWideWeb），能够通过浏览器访问到的网站。
    # Web网站由三个核心部分组成：前端程序、服务端程序(后端)、数据库。
    # 前端程序：负责前端页面的展示，网页由HTML(负责网页的结构)、CSS(负责网页的表现)、JavaScript(负责网页的动作)三个部分组成。
    # 服务端程序：可以基于Python中的Django、Flask或FastAPI来进行开发。
"""


#-----------------------------------------------FastAPI基础--------------------------------------------
"""
    # FastAPI是一个现代、快速、高性能的Web框架，用于基于标准的Python类型提示构建API接口服务。
    # 官网：https://fastapi.org.cn
    # API接口：应用程序编程接口(Application Programming Interface)，
    # 就是对外提供的功能入口，供别人来调用（比如：天气查询的API接口）
"""

"""
    使用步骤：
        1.导入FastAPI
        2.创建FastAPI实例对象
        3.创建路径操作函数，定义访问路径
        4.运行FastAPI服务 --> 第一和第二个命令需要在终端中运行, 不推荐
            fastapi dev "xxxx.py" --> 需要 pip install "fastapi[standard]"
            uvicorn xxxx:app --reload --> 需要 pip install "uvicorn"
            
            pip install "fastapi[standard]"会一次性装好：
            fastapi、uvicorn、fastapi-cli（fastapi dev 命令等全套依赖
            
            推荐:
            import uvicorn
            uvicorn.run(app, host="127.0.0.1", port=8001)
"""

from fastapi import FastAPI

# 创建 FastAPI 实例对象
app = FastAPI()

# 定义 API 接口(定义路径操作函数) --> 该函数返回值表示 API接口 的返回数据
@app.get("/") # --> app 为 FastAPI 实例对象，get 表示 HTTP 请求方式， "/" 表示路径
# 127.0.0.1:8000 --> 浏览器中显示
# http://127.0.0.1:8000/ --> 访问路径，根路径，返回数据为 JSON 格式
def root():
    return {"message": "Hello World"}

# 定义 API 接口
@app.get("/users")
def get_users():
    return [
        {"name": "Alice", "age": 18},
        {"name": "Bob", "age": 20},
        {"name": "Charlie", "age": 22}
    ]

# 运行 FastAPI 服务 --> uvicorn: Python 中的轻量级 Web 服务器
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001) # --> 只能本地访问，8001为端口号
    # uvicorn.run(app, host="0.0.0.0", port=8000) # --> IP地址不做限制, 所有人都可以访问，8000为端口号
