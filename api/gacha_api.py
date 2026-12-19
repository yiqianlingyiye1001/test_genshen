"""业务封装层：把「发请求」包装成「业务动作」。"""


class GachaApi:
    def __init__(self, client):
        self.client = client

    def draw(self, uid, pool_id="character", times=1):
        """抽卡：业务语义，用例里只调这个方法。"""
        return self.client.send(
            "POST",
            "/gacha.draw",
            json={"uid": uid, "pool_id": pool_id, "times": times},
        )

    def ping(self):
        return self.client.send("POST", "/ping", json={})