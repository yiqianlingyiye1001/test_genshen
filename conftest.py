import os
import sys
import yaml
import pytest

"""
数据驱动
"""

# 获取data
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)          # 保证 import commons 可用

DATA_DIR = os.path.join(ROOT_DIR, "data")


# ---------- 自定义命令行参数 ----------
def pytest_addoption(parser):
    parser.addoption(
        "--env", action="store", default=None, help="测试环境: test / prod"
    )

def pytest_configure(config):
    env = config.getoption("--env")
    if env:
        os.environ["TEST_ENV"] = env     # 让 settings 能读到


def _load_cases():
    """加载 data/ 下所有 YAML 里的 cases，拍平成一个列表。"""
    cases = []
    for filename in os.listdir(DATA_DIR):
        if filename.endswith(".yaml") or filename.endswith(".yml"):
            path = os.path.join(DATA_DIR, filename)
            with open(path, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
            cases.extend(data.get("cases", []))
    return cases

# print(_load_cases())

def pytest_generate_tests(metafunc):
    """数据驱动：把每条 YAML case 注入到声明了 case 参数的测试函数。"""
    if "case" in metafunc.fixturenames:
        cases = _load_cases()
        ids = [c.get("name", f"case{i}") for i, c in enumerate(cases)]
        metafunc.parametrize("case", cases, ids=ids)

pytest_plugins = ["fixtures.client_fixture"]
