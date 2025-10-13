from .path_set import setup_path
setup_path()

import asyncio

from fastapi import FastAPI, BackgroundTasks, logger
from contextvars import ContextVar
from typing import Optional

from app.connection import ConnectionBase


app = FastAPI()

current_message: ContextVar[str] = ContextVar('current_message', default='心跳')

async def heartbeat_printer():
    """后台任务：持续打印当前信息"""
    while True:
        message = current_message.get()
        print(current_message.get())
        await asyncio.sleep(1)

@app.on_event