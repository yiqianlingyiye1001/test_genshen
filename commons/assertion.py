from jsonschema import validate, ValidationError

class Assertion:
    """
        断言每个状态，与期待是否相同
    """
    @staticmethod
    def status_code(resp, expected):
        assert resp.status_code == expected, (
            f"状态码断言失败：期望 {expected}，实际 {resp.status_code}，"
            f"响应体 {resp.text[:200]}"
        )

    @staticmethod
    def field_equal(resp, json_path, expected):
        actual = resp.json_path(json_path)
        assert actual == expected, (
            f"字段断言失败：{json_path} 期望 {expected!r}，实际 {actual!r}"
        )

    @staticmethod
    def field_exists(resp, json_path):
        actual = resp.json_path(json_path)
        assert actual is not None, f"字段不存在：{json_path}"

    @staticmethod
    def schema(resp, schema):
        """JSON Schema 校验，校验失败抛出可读错误。"""
        try:
            validate(instance=resp.json_data, schema=schema)
        except ValidationError as e:
            raise AssertionError(f"Schema 校验失败: {e.message}") from e

    @staticmethod
    def elapsed_lt(resp, max_ms):
        assert resp.elapsed_ms < max_ms, (
            f"响应耗时超限：{resp.elapsed_ms}ms >= {max_ms}ms"
        )

assert_that = Assertion()