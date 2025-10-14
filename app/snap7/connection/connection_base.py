# app/snap7/connection/connection_base.py
import time

from snap7.client import Client
from snap7.util import get_bool,set_bool, get_int, set_int
# from src.utils import Logger
import logging
logger = logging.getLogger(__name__)

class ConnectionBase:
    """封装PLC连接"""

    def __init__(self, host):
        """初始化连接信息

        Args:
            host (str): PLC的IP地址
        """
        self._ip = host
        self._rack = 0
        self._slot = 1
        # self.logger = Logger(self.__class__.__name__)

        self._client = Client()
        self._connected = False

    def connect(self, retry_count: int = 3, retry_interval: float = 2.0) -> bool:
        """连接PLC
        
        Args:
            retry_count (int, optional): 重试次数. Defaults to 3.
            retry_interval (float, optional): 重试间隔. Defaults to 2.0.

        Returns:
            bool: 是否成功连接
        """
        # 检查连接状态
        if self._connected and self._client.get_connected():
            logger.info('连接已存在，无需重新连接')
            return True
        
        # 如果已有连接但是状态不一致，先断开
        if self._connected or self._client.get_connected():
            logger.info('断开已有连接')
            self._client.disconnect()

        for attempt in range(1, retry_count + 1):
            try:
                logger.info(f'正在连接到PLC - Host：{self._ip} Rack：{self._rack} Slot：{self._slot}')
                logger.debug(f'尝试连接：{attempt}/{retry_count} - {self._ip}')

                # 创建新的Client对象
                self._client = Client()

                # 尝试连接
                self._client.connect(self._ip, self._rack, self._slot)
                self._connected = self._client.get_connected()

                if not self._connected:
                    logger.error(f'PLC返回连接失败')
                    continue

                try:
                    # 读取cpu信息验证是否连接成功
                    data = self._client.get_cpu_info()
                    logger.debug(f'CPU信息 - {data}')
                except Exception as e:
                    logger.debug(f'CPU信息获取失败 - {e}')
                    self._connected = False
                    continue
                
                logger.info(f'PLC连接成功 - {self._ip}')
                return True

            except Exception as e:
                logger.error(f'PLC连接失败({attempt}/{retry_count}) - {str(e)}')
                self._connected = False

                # 清理（如果连接部分成功）
                try:
                    self._client.disconnect()
                except:
                    pass

                # 等待（最后一次尝试不等待）
                if attempt < retry_count:
                    logger.debug(f'等待 - {retry_interval} 秒')
                    time.sleep(retry_interval)

        self._connected = False
        return False

    def disconnect(self) -> bool:
        """断开连接

        Returns:
            bool: 是否成功断开
        """
        # 检查连接状态
        if not self._connected and not self._client.get_connected():
            logger.debug('连接不存在，无需断开')
            return True
        
        try:
            self._client.disconnect()
            logger.info(f'PLC已断开连接 - {self._ip}')
            return True
        except Exception as e:
            logger.error(f'PLC断开连接失败 - {e}')
            return False
        finally:
            self._connected = False
            self._client = Client()

    def read_db(
            self,
            db_number: int,
            start: int,
            size: int
    ) -> bytearray:
        """读取DB块数据

        Args:
            db_number (int): DB块编号
            start (int): 起始地址
            size (int): 读取长度

        Returns:
            bytes: 读取的数据
        """
        logger.debug(f"Read DB{db_number}@{start}, data is {size} bytes.")
        return self._client.db_read(db_number, start, size)
    
    def write_db(
            self,
            db_number: int,
            start: int,
            data: bytes
    ) -> bool:
        """写入DB块数据

        Args:
            db_number (int): DB块编号
            start (int): 起始地址
            data (bytes): 写入的数据
        """
        logger.debug(f'Write DB{db_number}@{start}, data is {len(data)} bytes.')
        self._client.db_write(db_number, start, data)

        size = len(data)
        flag = self._client.db_read(db_number, start, size)
        if flag == data:
            logger.info(f'写入 DB{db_number}@{start} 成功，长度：{size} bytes')
            return True
        else:
            logger.error(f'写入 DB{db_number}@{start} 失败')
            return False
    
    def read_bit(
            self,
            db_number: int,
            byte_address: int,
            bit_address: int
    ) -> bool:
        """读取DB块的位

        Args:
            db_number (int): DB块编号
            byte_address (int): 字节地址
            bit_address (int): 位地址

        Returns:
            bool: 位的值
        """
        logger.debug(f'Read DB{db_number}@{byte_address}.{bit_address}.')
        data = self._client.db_read(db_number, byte_address, 1)
        return get_bool(data, 0, bit_address)
    
    def write_bit(
            self,
            db_number: int,
            byte_address: int,
            bit_address: int,
            value: bool
    ) -> bool:
        """写入DB块的位

        Args:
            db_number (int): DB块编号
            byte_address (int): 字节地址
            bit_address (int): 位地址
            value (bool): 要写入的值

        Returns:
            bool: 是否成功写入
        """
        logger.debug(f'Write DB{db_number}@{byte_address}.{bit_address}, data is {value}')
        data = self._client.db_read(db_number, byte_address, 1)
        set_bool(data, 0, bit_address, value)
        self._client.db_write(db_number, byte_address, data)

        flag = self.read_bit(db_number, byte_address, bit_address)
        if flag == value:
            logger.info(f'写入DB块的位成功 - DB{db_number}@{byte_address}.{bit_address} = {value}')
            return True
        else:
            logger.error(f'写入DB块的位失败')
            return False

    def read_int(
            self,
            db_number: int,
            start: int
    ) -> int:
        """读取DB块的整数

        Args:
            db_number (int): DB块编号
            start (int): 起始地址

        Returns:
            int: 整数的值
        """
        logger.debug(f'Read DB{db_number}@{start}, data is an integer.')
        data = self._client.db_read(db_number, start, 2)
        return get_int(data, 0)

    def write_int(
            self,
            db_number: int,
            start: int,
            value: int
    ) -> bool:
        """写入DB块的整数

        Args:
            db_number (int): DB块编号
            start (int): 起始地址
            value (int): 要写入的值
        """
        logger.debug(f'Write DB{db_number}.{start}, data is {value}.')
        data = self._client.db_read(db_number, start, 2)
        set_int(data, 0, value)
        self._client.db_write(db_number, start, data)

        flag = self.read_int(db_number, start)
        if flag == value:
            logger.info(f'写入DB块的整数成功 - DB{db_number}@{start} = {value}')
            return True
        else:
            logger.error(f'写入DB块的整数失败')
            return False
        
    def wait_for_bit_change(
            self,
            db_number: int,
            byte_address: int,
            bit_address: int,
            target_value: bool,
            timeout: float = 10.0
    ) -> bool:
        """等待DB块的位改变

        Args:
            db_number (int): DB块编号
            byte_address (int): 字节地址
            bit_address (int): 位地址
            target_value (bool): 目标值
            timeout (float, optional): 超时时间. Defaults to 120.0.

        Returns:
            bool: 是否成功等待
        """
        start_time = time.time()

        while True:
            current_value = self.read_bit(db_number, byte_address, bit_address)
            if current_value == target_value:
                logger.info(f'等待DB块的位改变成功 - DB{db_number}@{byte_address}.{bit_address} = {current_value}')
                return True
            # 检查超时
            elapsed = time.time() - start_time
            if elapsed > timeout:
                logger.error(f'超时错误: 等待DB块的位改变超时({timeout}s)')
                return False
            
            time.sleep(0.5)
            logger.info(f'等待DB块的位改变中 - DB{db_number}@{byte_address}.{bit_address} = {current_value}')