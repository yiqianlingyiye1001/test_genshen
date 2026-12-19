from types import SimpleNamespace
import pytest
from commons.assertion import assert_that

def make_resp(json_data=None, elapsed_ms=0):
    return SimpleNamespace(json_data=json_data, elapsed_ms=elapsed_ms)

USER_SCHEMA = {
    "type": "object",
    "required": ["id", "name"],
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
    },
}

class TestSchema:
    def test_pass_when_valid(self):
        """合法响应：不抛异常即通过。"""
        resp = make_resp(json_data={"id": 1, "name": "可莉"})
        assert_that.schema(resp, USER_SCHEMA)   # 没抛就算过

    def test_fail_when_missing_required(self):
        """缺 required 字段：必须抛 AssertionError。"""
        resp = make_resp(json_data={"id": 1})   # 缺 name
        with pytest.raises(AssertionError, match="Schema 校验失败"):
            assert_that.schema(resp, USER_SCHEMA)

    def test_fail_when_wrong_type(self):
        """类型不符（id 是字符串）：必须抛 AssertionError。"""
        resp = make_resp(json_data={"id": "1", "name": "可莉"})
        with pytest.raises(AssertionError, match="Schema 校验失败"):
            assert_that.schema(resp, USER_SCHEMA)

    def test_fail_message_contains_reason(self):
        """失败消息里要带出 jsonschema 的原因，方便排查。"""
        resp = make_resp(json_data={"id": 1})
        with pytest.raises(AssertionError) as excinfo:
            assert_that.schema(resp, USER_SCHEMA)
        # 例如 "Schema 校验失败: 'name' is a required property"
        print(excinfo.value.args[0].lower())
        assert "required" in excinfo.value.args[0].lower() or "name" in excinfo.value.args[0]



# @pytest.mark.web
class TestElapsedLt:
    @pytest.mark.ut
    def test_pass_when_below(self):
        """低于上限：通过。"""
        assert_that.elapsed_lt(make_resp(elapsed_ms=99), 100)

    def test_fail_when_equal(self):
        """恰好等于上限：严格小于，所以必须失败。"""
        with pytest.raises(AssertionError, match="响应耗时超限"):
            assert_that.elapsed_lt(make_resp(elapsed_ms=100), 100)

    def test_fail_when_above(self):
        """高于上限：必须失败。"""
        with pytest.raises(AssertionError, match="响应耗时超限"):
            assert_that.elapsed_lt(make_resp(elapsed_ms=101), 100)

    def test_fail_message_contains_numbers(self):
        """失败消息里要同时出现实际值和上限，方便定位。"""
        with pytest.raises(AssertionError) as excinfo:
            assert_that.elapsed_lt(make_resp(elapsed_ms=101), 100)
        msg = excinfo.value.args[0]
        assert "101" in msg and "100" in msg