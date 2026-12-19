import uuid
import time


def gen_uid():
    """生成测试用的账号 id，避免多环境数据冲突。"""
    return str(uuid.uuid4())[:12]

def gen_trace_id():
    return str(uuid.uuid4())

def now_ms():
    return int(time.time() * 1000)