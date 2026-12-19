"""
    读取config内容
"""
import os
import yaml
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_PATH = os.path.join(BASE_DIR, "config", "config.yaml")

def _load():
    with open(CONFIG_PATH,'r',encoding="utf-8") as f:
        return yaml.safe_load(f)

_DATA = _load()
# _ENV = _DATA["env"]
# print(_DATA)

def get(key,default=None):
    env = _current_env()
    node = _DATA.get(env,{})
    # print(node)
    for part in key.split("."):
        if not isinstance(node ,dict) or part not in node:
            return default
        node = node[part]
    return node

# print(get("base_url"))

def _current_env():
    env=os.getenv("TEST_ENV")
    return env or _DATA.get("env","test")