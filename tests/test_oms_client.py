import httpx
from app.clients import oms_client


def test_invalid_json_on_200(monkeypatch):
    def fake_request(**kwargs):
        return httpx.Response(200, content=b"<html>oops</html>")

    monkeypatch.setattr(oms_client.httpx, "request", fake_request)
    monkeypatch.setitem(oms_client.config, "ROOT_URL", "http://test")

    result = oms_client.http_request("get", "/orders/1")

    assert result["success"] is False
    assert result["status_code"] == 200
    assert result["data"] is None
    assert result["error"] == "OMS returned an unreadable response"
