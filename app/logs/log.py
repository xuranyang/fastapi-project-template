import logging

"""
%(levelno)s: 打印日志级别的数值
%(levelname)s: 打印日志级别名称
%(pathname)s: 打印当前执行程序的路径，其实就是sys.argv[0]
%(filename)s: 打印当前执行程序名，python如：login.py
%(funcName)s: 打印日志的当前函数
%(lineno)d: 打印日志的当前行号,在第几行打印的日志
%(asctime)s: 打印日志的时间
%(thread)d: 打印线程ID
%(threadName)s: 打印线程名称
%(process)d: 打印进程ID
%(message)s: 打印日志信息
"""

logging_level = {
    'debug': logging.DEBUG,
    'info': logging.INFO,
    'warning': logging.WARNING,
    'error': logging.ERROR,
    'critical': logging.CRITICAL
}


class LoggerConfig:
    def __init__(self, level=logging.INFO,
                 log_fmt='[%(asctime)s] %(levelname)-8s %(filename)s [Line:%(lineno)d]: %(message)s'
                 , date_fmt='%Y-%m-%d %H:%M:%S', **kwargs):
        self.level = level
        self.log_fmt = log_fmt
        self.date_fmt = date_fmt
        filename = kwargs['filename'] if 'filename' in kwargs else None
        filemode = kwargs['filemode'] if 'filemode' in kwargs else None
        logging.basicConfig(level=self.level, format=self.log_fmt, datefmt=self.date_fmt, filename=filename,
                            filemode=filemode)
        self.logger = logging.getLogger()

    def set_logger(self, log_level="info", **kwargs):
        level = logging_level.get(log_level.lower())
        log_fmt = '[%(asctime)s] %(levelname)-8s %(filename)s [Line:%(lineno)d]: %(message)s'
        date_fmt = '%Y-%m-%d %H:%M:%S'
        filename = kwargs['filename'] if 'filename' in kwargs else None
        filemode = kwargs['filemode'] if 'filemode' in kwargs else None
        logging.basicConfig(level=level, format=log_fmt, datefmt=date_fmt, filename=filename, filemode=filemode)

    def get_logger(self):
        return self.logger


# 全局日志配置实例
logger_config = LoggerConfig()
logger = logger_config.get_logger()
