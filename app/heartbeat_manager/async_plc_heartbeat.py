# app/heartbeat_manager/async_plc_heartbeat.py
import asyncio
from asyncio import Queue, Event
from contextlib import suppress
import logging
logger = logging.getLogger(__name__)

from app.snap7 import Connection

class AsyncHeartbeatSystem:

    DEFAULT_MSG: str = "This is heartbeat!"

    def __init__(self, plc_connector: Connection, base_interval: float = 1.0) -> None:
        self.plc = plc_connector
        self._task_no = 1
        self._current_msg = str(self.plc.read_int(db_number=2, start=6))
        self._msg_lock = asyncio.Lock()
        self._base_interval = base_interval
        self._msg_queue = Queue()
        self._msg_event = Event()
        self._running = False

    async def update_message(self, msg: str) -> None:
        """Update message to message queue."""
        await self._msg_queue.put(msg)
        self._msg_event.set()

    async def do_send(self, msg: str) -> None:
        """实际消息发送逻辑"""
        # print(f"[Task-{self._task_no}] {msg}")
        logger.info(f"[Task-{self._task_no}] {msg}")

    async def main_loop(self) -> None:
        """Main loop function."""
        self._running = True

        try:
            while self._running:
                # Check for new messages
                with suppress(asyncio.QueueEmpty):
                    async with self._msg_lock:
                        self._current_msg = self._msg_queue.get_nowait()
                    
                    # Clear the event status for the next use
                    self._msg_event.clear()
                    
                    # Send the event, so the next loop can quickly resume the heartbeat (if needed)
                    # Here we choose to resume the heartbeat automatically in the next loop after sending the interrupt message
                    # You can design more complex logic according to your needs, such as delaying the resume or waiting for another command

                # Send the current message(heartbeat or new message)
                async with self._msg_lock:
                    msg_to_send = self._current_msg
                
                # Print the task_no and current_msg
                await self.do_send(msg_to_send)
                # print(f"[Task-{self._task_no}] {msg_to_send}")

                self._task_no = (self._task_no % 255) + 1

                # Wait for the interval time. Use wait_for to be interruptible by events
                try:
                    await asyncio.wait_for(
                        self._msg_event.wait(),
                        timeout=self._base_interval
                    )
                except asyncio.TimeoutError:
                    async with self._msg_lock:
                        if msg_to_send != self.DEFAULT_MSG:
                            self._current_msg = str(self.plc.read_int(db_number=2, start=6))
        finally:
            self._running = False