from path_set import setup_path
setup_path()

from app.utils.logger import setup_logging
setup_logging()

import asyncio
import time
import struct

from app.snap7.connection import ConnectionBase

async def test_db(plc: ConnectionBase):

    # 读取DB块
    data = plc.read_db(2, 6, 2)
    print(f"读取DB块：{data}")
    
    # 写入DB块
    data = struct.pack('!H', 888)
    plc.write_db(2, 6, data)

    await asyncio.sleep(10)

    # 读取DB块
    data = plc.read_db(2, 6, 2)
    print(f"读取DB块：{data}")
    
    return data

async def test_int(plc: ConnectionBase):

    # 读取整数
    data = plc.read_int(2, 8)
    print(f"读取整数：{data}")
    
    # 写入整数
    plc.write_int(2, 8, 8765)

    await asyncio.sleep(10)
    
    # 读取整数
    data = plc.read_int(2, 8)
    print(f"读取整数：{data}")

    return data

async def test_bit(plc: ConnectionBase):

    # 读取布尔值
    data_0 = plc.read_bit(2, 38, 0)
    data_1 = plc.read_bit(2, 38, 1)
    print(f"读取布尔值：{data_0} - {data_1}")
    
    # 写入布尔值
    plc.write_bit(2, 38, 0, True)
    plc.write_bit(2, 38, 1, True)

    await asyncio.sleep(10)

    # 读取布尔值
    data_0 = plc.read_bit(2, 38, 0)
    data_1 = plc.read_bit(2, 38, 1)
    print(f"读取布尔值：{data_0} - {data_1}")

    # 等待布尔值改变
    # plc.wait_for_bit_change(2, 38, 0, True)

    return data_0

async def main():

    ip = '192.168.31.188'
    plc = ConnectionBase(ip)

    plc.connect()
    
    start = time.time()
    
    result = await asyncio.gather(
        test_bit(plc),
        test_int(plc),
        test_db(plc)
        )
    
    # result_1 = await test_bit(plc)
    # result_2 = await test_int(plc)
    # result_3 = await test_db(plc)
    # result = [result_1, result_2, result_3]

    plc.disconnect()

    elapsed = time.time() - start
    print(result)
    print(f"耗时：{elapsed}")

if __name__ == '__main__':
    asyncio.run(main())