"""测试基类：把通用前置能力抽出来，用例继承它。"""
import pytest


class BaseTest:
    @pytest.fixture(autouse=True)
    def _setup(self, client):
        """每个用例自动注入 client，子类直接用 self.client。"""
        self.client = client
        yield
        # teardown 可加：清理测试数据