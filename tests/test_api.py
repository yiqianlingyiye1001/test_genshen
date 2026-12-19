from commons.assertion import assert_that

def test_api(case, client):
    resp = client.send(
        case["method"],
        case["path"],
        params=case.get("params"),
        json=case.get("json"),
    )
    checks = case.get("check", {})
    if "status_code" in checks:
        assert_that.status_code(resp, checks["status_code"])
    for expr, expected in checks.get("field_equal", []):
        assert_that.field_equal(resp, expr, expected)
    for expr in checks.get("field_exists", []):
        assert_that.field_exists(resp, expr)
    if checks.get("field_type") == "list":
        assert isinstance(resp.json_data, list), "期望返回数组类型"