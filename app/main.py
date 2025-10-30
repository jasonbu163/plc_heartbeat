from contextlib import asynccontextmanager
from fastapi import FastAPI, BackgroundTasks
import asyncio
from typing import Optional
from app.snap7 import Connection

# 定义一个异步上下文管理器作为应用的lifespan
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    生命周期管理器：
    - yield 之前：应用启动，初始化资源并启动后台心跳任务。
    - yield 之后：应用关闭，安全地停止后台任务并清理资源。
    """
    # Startup: 应用启动阶段
    print("🚀 应用启动中...")
    
    # 初始化应用状态，用于在路由和后台任务间安全地共享数据
    app.state.current_message = "心跳"
    app.state.is_running = True
    app.state.plc = Connection(host="192.168.103.188")
    
    # 创建并启动后台心跳任务
    heartbeat_task = asyncio.create_task(heartbeat_printer(app))
    app.state.heartbeat_task = heartbeat_task
    print("✅ 心跳任务已启动")

    # 将控制权交给FastAPI，应用开始接收请求
    yield

    # Shutdown: 应用关闭阶段
    print("🛑 应用关闭中...")
    
    # 设置停止标志，并等待后台任务安全退出
    app.state.is_running = False
    heartbeat_task.cancel()
    try:
        await heartbeat_task
    except asyncio.CancelledError:
        print("✅ 心跳任务已安全取消")

# 创建FastAPI应用，并传入lifespan管理器
app = FastAPI(lifespan=lifespan)

async def heartbeat_printer(app: FastAPI):
    """
    后台任务：持续打印消息的核心循环。
    """
    while app.state.is_running:
        # 获取当前要打印的消息
        message_to_print = app.state.current_message
        print(message_to_print)
        
        # 如果刚刚打印的是自定义消息（非"心跳"），则在打印一次后恢复为心跳
        if message_to_print != "心跳":
            app.state.current_message = "心跳"
        
        # 异步等待，避免阻塞事件循环，同时允许响应取消操作
        try:
            await asyncio.sleep(1)  # 每秒打印一次
        except asyncio.CancelledError:
            # 当任务被取消时（如应用关闭），退出循环
            break

@app.post("/interrupt")
async def interrupt_message(data: dict):
    """
    POST接口：接收JSON数据，临时中断心跳并打印数据内容。
    请求体示例：{"data": "这是自定义消息"}
    """
    new_message = data.get("data", "默认消息")
    
    # 更新全局状态中的消息，后台任务会在下一次循环时打印它
    app.state.current_message = new_message
    
    return {"status": "success", "message": f"将立即打印: {new_message}"}

@app.get("/")
async def root():
    """一个简单的根路径端点，用于测试服务是否正常运行。"""
    return {"message": "服务正在运行，请观察控制台输出，并使用 POST /interrupt 接口进行测试。"}