import uuid

import requests
from config.settings import get
from commons.logger import logger



class Response:
    def __init__(self,raw):
        self.status_code = raw.status_code
        self.headers = raw.headers
        self.text = raw.text
        self.elapsed_ms = int(raw.elapsed.total_seconds() * 1000)  # 耗时(ms)
        try:
            self.json_data = raw.json()
        except ValueError:
            self.json_data = None

    def json_path(self, path):
        """按路径取 JSON 字段，如 "$.data.list[0].id" """
        return get_by_path(self.json_data, path)

def get_by_path(data, path):
    if path.startswith("$"):
        path = path[1:]
    cur = data
    for token in path.split("."):
        token = token.strip()
        if not token:
            continue
        if token.endswith("]") and "[" in token:   # 处理 list[0]
            name, idx = token.split("[", 1)
            idx = idx.rstrip("]")
            if name:
                cur = cur.get(name) if isinstance(cur, dict) else None
            cur = cur[int(idx)]
        else:
            if isinstance(cur, dict):
                cur = cur.get(token)
            else:
                return None
    return cur


class ApiClient:
    """统一 HTTP 客户端，对外只暴露 send()。"""

    def __init__(self, base_url=None, timeout=None, headers=None):
        self.base_url = (base_url or get("base_url", "")).rstrip("/")
        self.timeout = timeout or get("timeout", 10)
        self.headers = headers or get("headers", {}) or {}

    def send(self, method, path, **kwargs):
        url = self.base_url + path
        h = {**self.headers, **kwargs.pop("headers", {})}
        trace_id = str(uuid.uuid4())  # 每次请求一个 trace_id
        h.setdefault("X-Trace-Id", trace_id)  # 贯穿请求/响应，方便定位

        logger.info("[%s] >>> %s %s", trace_id, method.upper(), url)

        try:
            resp = requests.request(
                method.upper(), url, timeout=self.timeout, headers=h, **kwargs
            )
        except requests.RequestException as e:
            logger.error("[%s] 请求异常: %s", trace_id, e)
            raise

        logger.info("[%s] <<< %s status=%s", trace_id, url, resp.status_code)

        return Response(resp)

