import pytest
from api.gacha_api import GachaApi


@pytest.mark.api
def test_gacha_draw(client):
    """业务层用例：语义清晰，不碰 HTTP 细节。"""
    api = GachaApi(client)
    resp = api.draw(uid=10001, pool_id="character", times=1)

    assert resp.status_code == 200
    assert resp.json_path("$.ok") is True
