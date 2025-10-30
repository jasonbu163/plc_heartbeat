# tests/test_heartbeat.py
from path_set import setup_path
setup_path()

import asyncio
from contextlib import suppress
from app.utils.logger import setup_logging
setup_logging()

from app.snap7 import Connection
from app.heartbeat_manager.async_plc_heartbeat import AsyncHeartbeatSystem

async def test_async_plc_heartbeat() -> None:
    plc = Connection("192.168.103.188")
    plc.connect()
    heartbeat_system = AsyncHeartbeatSystem(plc_connector=plc)
    
    hs_task = asyncio.create_task(heartbeat_system.main_loop())

    await asyncio.sleep(5)

    plc.write_int(db_number=2, start=6, value=123)

    await asyncio.sleep(5)

    update_msg = plc.read_int(db_number=2, start=6)
    await heartbeat_system.update_message(f"{str(update_msg)}")
    
    await asyncio.sleep(5)

    update_msg = plc.read_int(db_number=2, start=8)
    await heartbeat_system.update_message(f"{str(update_msg)}")
    
    await asyncio.sleep(30)

    plc.write_int(db_number=2, start=6, value=789)
    
    await asyncio.sleep(300)

    plc.write_int(db_number=2, start=6, value=8888)
    
    await asyncio.sleep(5)

    plc.disconnect()
    hs_task.cancel()
    with suppress(asyncio.CancelledError):
        await hs_task

async def main() -> None:
    await test_async_plc_heartbeat()
    
if __name__ == "__main__":
    asyncio.run(main())