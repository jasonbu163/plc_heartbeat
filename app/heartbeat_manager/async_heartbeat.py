# app/heartbeat_manager/async_heartbeat.py
import asyncio
from asyncio import Queue, Event
from contextlib import suppress

class AsyncHeartbeatSystem:

    DEFAULT_MSG: str = "This is heartbeat!"

    def __init__(self, base_interval: float = 1.0) -> None:
        self._task_no = 1
        self._current_msg = self.DEFAULT_MSG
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
        print(f"[Task-{self._task_no}] {msg}")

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
                            self._current_msg = self.DEFAULT_MSG
        finally:
            self._running = False


async def main() -> None:
    
    heartbeat_system = AsyncHeartbeatSystem()
    
    hs_task = asyncio.create_task(heartbeat_system.main_loop())

    await asyncio.sleep(5)

    print("\n>>> Sending new message 'XX id 123'")
    await heartbeat_system.update_message("XX id 123")
    
    await asyncio.sleep(2)

    print("\n>>> Sending new message 'This is a big Good Day'")
    await heartbeat_system.update_message("This is a big Good Day")
    
    await asyncio.sleep(10)

    hs_task.cancel()
    with suppress(asyncio.CancelledError):
        await hs_task

if __name__ == "__main__":
    asyncio.run(main())