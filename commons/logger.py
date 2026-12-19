import logging


def get_logger(name="auto_test"):
    """只负责取 logger 对象，不自己加 handler、不设格式。
    格式/级别/输出目标统一交给 pytest.ini 的 logging 插件管理。
    """
    return logging.getLogger(name)


logger = get_logger()