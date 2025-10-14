import logging
from logging.handlers import RotatingFileHandler
import os
from pathlib import Path
from typing import Optional

class Logger(object):
    def __init__(self, logger_name: str, log_file: Optional[str] = None, max_bytes: int = 10*1024*1024, backup_count: int = 5):
        """初始化日志记录器

        Args:
            logger_name (str): 日志记录器的名称
            log_file (str, optional): 日志文件的路径。默认为None，表示使用默认日志文件名。
            max_bytes (int, optional): 单个日志文件的最大字节数。默认为10MB。
            backup_count (int, optional): 保留的日志文件数量。默认为5个。
        """

        self._name = logger_name
        self._log_file = log_file or f'src/logs/{logger_name}.log'
        self._max_bytes = max_bytes
        self._backup_count = backup_count
        self._logger = self._setup_logger()

    def _setup_logger(self):
        logger = logging.getLogger(self._name)
        logger.setLevel(logging.INFO)
        formatter = logging.Formatter('[%(asctime)s - %(name)s - %(levelname)s] %(message)s')

        if not logger.handlers:
            # 确保日志目录存在
            log_dir = os.path.dirname(self._log_file)
            if log_dir and not os.path.exists(log_dir):
                try:
                    os.makedirs(log_dir)
                except OSError:
                    # 如果无法创建目录，则使用默认日志文件名
                    self._log_file = os.path.basename(self._log_file)

            # 创建一个轮转文件handler，指定UTF-8编码解决中文乱码问题
            try:
                fh = RotatingFileHandler(
                    self._log_file, 
                    maxBytes=self._max_bytes, 
                    backupCount=self._backup_count,
                    encoding='utf-8'  # 指定UTF-8编码，解决中文乱码问题
                )
                fh.setLevel(logging.INFO)
                fh.setFormatter(formatter)
                logger.addHandler(fh)
            except IOError:
                # 如果无法创建文件handler，则只输出到控制台
                pass

            # 创建控制台handler
            sh = logging.StreamHandler()
            sh.setLevel(logging.INFO)
            sh.setFormatter(formatter)
            logger.addHandler(sh)

        return logger

    def debug(self, message):
        self._logger.debug(message)

    def info(self, message):
        self._logger.info(message)

    def warning(self, message):
        self._logger.warning(message)

    def error(self, message):
        self._logger.error(message)

    def critical(self, message):
        self._logger.critical(message)


def setup_logging():
    """设置日志"""
    # 创建日志目录
    logs_dir = Path("src/logs")
    logs_dir.mkdir(parents=True, exist_ok=True)

    # 主logger配置
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter(
        fmt="[%(asctime)s - %(name)s - %(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    console_formatter = logging.Formatter(
        fmt="[%(asctime)s - %(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # 通用日志文件处理器（记录所有日志）
    all_handler = RotatingFileHandler(
        filename=os.path.join(logs_dir, "all.log"),
        maxBytes=1024 * 1024 * 10,
        backupCount=10,
        encoding="utf-8"
    )
    all_handler.setLevel(logging.DEBUG)
    all_handler.setFormatter(file_formatter)

    # 错误日志文件处理器（仅记录 ERROR 级别及以上的日志）
    error_handler = RotatingFileHandler(
        filename=os.path.join(logs_dir, "error.log"),
        maxBytes=1024 * 1024 * 5,
        backupCount=10,
        encoding="utf-8"
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(file_formatter)

    # 控制台处理器（仅显示 INFO 及以上级别的日志）
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(console_formatter)

    # 清除旧处理器
    logger.handlers.clear()

    # 添加处理器
    logger.addHandler(all_handler)
    logger.addHandler(error_handler)
    logger.addHandler(console_handler)