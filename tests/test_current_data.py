import requests
import current_data


def fake_response(status_code, text):
    response = requests.Response()
    response.status_code = status_code
    response._content = text.encode()
    return response


def test_check_yahoo_skips_error_pages(monkeypatch, tmp_path):
    """
    check_yahoo() should save good pages, skip error pages, and never wait forever for a reply
    """
    for ticker in ["good", "bad"]:
        (tmp_path / "stats" / ticker).mkdir(parents=True)
    timeouts = []

    def fake_get(link, timeout=None):
        timeouts.append(timeout)
        if "BAD" in link:
            return fake_response(404, "error page")
        return fake_response(200, "key statistics")

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(current_data, "statspath", "stats/")
    monkeypatch.setattr(current_data.requests, "get", fake_get)
    monkeypatch.setattr(current_data.time, "sleep", lambda seconds: None)
    current_data.check_yahoo()

    assert (tmp_path / "forward" / "good.html").read_text() == "key statistics"
    assert not (tmp_path / "forward" / "bad.html").exists()
    assert len(timeouts) == 2 and all(timeouts)
