import pytest
from commons.api_client import ApiClient
from commons.logger import logger


@pytest.fixture(scope="session")
def client():
    c = ApiClient()
    logger.info("ApiClient 已创建，base_url=%s", c.base_url)
    yield c
    # teardown：关闭连接池、清理临时数据
    logger.info("测试结束，清理资源")