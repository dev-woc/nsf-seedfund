from __future__ import annotations

import json
from pathlib import Path

import pytest
from fetch_awards import (
    build_url,
    fetch_all,
    main,
    normalize_award,
    parse_response,
    validate_date,
    validate_name,
)

FIXTURE_PATH = Path(__file__).parent / "fixtures" / "nsf_awards_response.json"


def _load_fixture() -> dict:
    return json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))


def _fixture_awards() -> list[dict]:
    return _load_fixture()["response"]["award"]


# --- parse_response ---------------------------------------------------------


def test_parse_response_returns_awards_and_total_count():
    awards, total_count = parse_response(_load_fixture())
    assert total_count == 2
    assert len(awards) == 2
    assert awards[0]["id"] == "0000001"


def test_parse_response_empty_result_is_valid():
    payload = {"response": {"award": [], "metadata": {"offset": 0, "rpp": 3, "totalCount": 0}}}
    awards, total_count = parse_response(payload)
    assert awards == []
    assert total_count == 0


def test_parse_response_service_notification_raises():
    payload = {
        "response": {
            "serviceNotification": [
                {
                    "notificationType": "FATAL",
                    "notificationCode": "AwardAPI-004",
                    "notificationMessage": "There was an error processing your request.",
                }
            ]
        }
    }
    with pytest.raises(ValueError, match="AwardAPI-004"):
        parse_response(payload)


def test_parse_response_missing_award_raises():
    with pytest.raises(ValueError):
        parse_response({"response": {"metadata": {"offset": 0, "rpp": 3, "totalCount": 0}}})


def test_parse_response_missing_metadata_raises():
    with pytest.raises(ValueError):
        parse_response({"response": {"award": []}})


def test_parse_response_missing_response_key_raises():
    with pytest.raises(ValueError):
        parse_response({})


# --- normalize_award ---------------------------------------------------------


def test_normalize_award_keeps_allowlist_and_converts_amounts():
    raw = _fixture_awards()[0]
    normalized = normalize_award(raw)
    assert normalized["id"] == "0000001"
    assert normalized["estimatedTotalAmt"] == 305000
    assert normalized["fundsObligatedAmt"] == 305000
    assert isinstance(normalized["estimatedTotalAmt"], int)
    assert normalized["fundProgramName"] == "SBIR Phase I"


def test_normalize_award_drops_contact_and_address_fields():
    raw = _fixture_awards()[0]
    normalized = normalize_award(raw)
    for dropped in (
        "piEmail",
        "pi",
        "poEmail",
        "poPhone",
        "awardeePhone",
        "awardeeAddress",
        "piFirstName",
        "piLastName",
        "poName",
        "awardeeZipCode",
    ):
        assert dropped not in normalized


def test_normalize_award_missing_fields_become_none():
    raw = _fixture_awards()[0]
    normalized = normalize_award(raw)
    assert normalized["abstractText"] is None


def test_normalize_award_null_amount_becomes_none():
    raw = _fixture_awards()[1]
    normalized = normalize_award(raw)
    assert normalized["estimatedTotalAmt"] is None
    assert normalized["fundsObligatedAmt"] == 0


# --- build_url ---------------------------------------------------------


def test_build_url_quotes_fund_program_name():
    url = build_url(fund_program_name="SBIR Phase I")
    assert "fundProgramName=%22SBIR+Phase+I%22" in url


def test_build_url_passes_keyword_unchanged_when_decoded():
    url = build_url(fund_program_name="SBIR Phase I", keyword='"artificial intelligence" OR "machine learning"')
    assert "keyword=" in url
    query = url.split("?", 1)[1]
    import urllib.parse

    params = urllib.parse.parse_qs(query)
    assert params["keyword"][0] == '"artificial intelligence" OR "machine learning"'


def test_build_url_encodes_dates_and_offset():
    url = build_url(fund_program_name="SBIR Phase I", date_start="01/01/2025", offset=25, rpp=25)
    assert "dateStart=01%2F01%2F2025" in url
    assert "offset=25" in url
    assert "rpp=25" in url


# --- fetch_all / pagination ---------------------------------------------------------


def _paged_fetcher(pages: list[dict]):
    calls = {"n": 0}

    def fetcher(url: str) -> dict:
        page = pages[calls["n"]]
        calls["n"] += 1
        return page

    return fetcher, calls


def test_fetch_all_pages_across_two_responses():
    page1 = {
        "response": {
            "award": [{"id": str(i), "title": f"t{i}", "fundProgramName": "SBIR Phase I"} for i in range(25)],
            "metadata": {"offset": 0, "rpp": 25, "totalCount": 27},
        }
    }
    page2 = {
        "response": {
            "award": [{"id": "25", "title": "t25", "fundProgramName": "SBIR Phase I"},
                      {"id": "26", "title": "t26", "fundProgramName": "SBIR Phase I"}],
            "metadata": {"offset": 25, "rpp": 25, "totalCount": 27},
        }
    }
    fetcher, calls = _paged_fetcher([page1, page2])
    awards, total_count = fetch_all(fund_program_name="SBIR Phase I", page_fetcher=fetcher)
    assert total_count == 27
    assert len(awards) == 27
    assert calls["n"] == 2
    assert {a["id"] for a in awards} == {str(i) for i in range(27)}


def test_fetch_all_short_count_raises():
    page1 = {
        "response": {
            "award": [{"id": "0", "title": "t0", "fundProgramName": "SBIR Phase I"}],
            "metadata": {"offset": 0, "rpp": 25, "totalCount": 5},
        }
    }
    fetcher, _ = _paged_fetcher([page1])
    with pytest.raises(ValueError, match="short result"):
        fetch_all(fund_program_name="SBIR Phase I", page_fetcher=fetcher)


def test_fetch_all_empty_total_count_zero_is_valid():
    page1 = {"response": {"award": [], "metadata": {"offset": 0, "rpp": 25, "totalCount": 0}}}
    fetcher, _ = _paged_fetcher([page1])
    awards, total_count = fetch_all(fund_program_name="SBIR Phase I", page_fetcher=fetcher)
    assert awards == []
    assert total_count == 0


# --- main / CLI ---------------------------------------------------------


def test_main_writes_snapshot_with_header(tmp_path, monkeypatch):
    import fetch_awards

    monkeypatch.setattr(fetch_awards, "__file__", str(tmp_path / "scripts" / "fetch_awards.py"))
    (tmp_path / "docs" / "data").mkdir(parents=True)

    fixture_awards = _fixture_awards()
    page = {
        "response": {
            "award": fixture_awards,
            "metadata": {"offset": 0, "rpp": 25, "totalCount": len(fixture_awards)},
        }
    }
    monkeypatch.setattr(fetch_awards, "default_page_fetcher", lambda url: page)

    rc = main(["--name", "test-snapshot", "--date-start", "01/01/2025"])
    assert rc == 0

    out_path = tmp_path / "docs" / "data" / "test-snapshot.json"
    snapshot = json.loads(out_path.read_text(encoding="utf-8"))
    assert snapshot["award_count"] == 2
    assert snapshot["total_count"] == 2
    assert len(snapshot["awards"]) == 2
    assert "fetched_at" in snapshot
    assert snapshot["source"] == fetch_awards.API_URL
    assert snapshot["query"]["dateStart"] == "01/01/2025"
    assert "piEmail" not in snapshot["awards"][0]


def test_main_writes_nothing_on_zero_results(tmp_path, monkeypatch, capsys):
    import fetch_awards

    monkeypatch.setattr(fetch_awards, "__file__", str(tmp_path / "scripts" / "fetch_awards.py"))
    (tmp_path / "docs" / "data").mkdir(parents=True)

    empty_page = {"response": {"award": [], "metadata": {"offset": 0, "rpp": 25, "totalCount": 0}}}
    monkeypatch.setattr(fetch_awards, "default_page_fetcher", lambda url: empty_page)

    rc = main(["--name", "test-empty"])
    assert rc == 1
    assert not (tmp_path / "docs" / "data" / "test-empty.json").exists()
    assert "zero results" in capsys.readouterr().err


def test_main_writes_nothing_on_api_error(tmp_path, monkeypatch, capsys):
    import fetch_awards

    monkeypatch.setattr(fetch_awards, "__file__", str(tmp_path / "scripts" / "fetch_awards.py"))
    (tmp_path / "docs" / "data").mkdir(parents=True)

    error_payload = {
        "response": {
            "serviceNotification": [
                {"notificationType": "FATAL", "notificationCode": "AwardAPI-004", "notificationMessage": "boom"}
            ]
        }
    }
    monkeypatch.setattr(fetch_awards, "default_page_fetcher", lambda url: error_payload)

    rc = main(["--name", "test-error"])
    assert rc == 1
    assert not (tmp_path / "docs" / "data" / "test-error.json").exists()
    assert "boom" in capsys.readouterr().err


# --- validation ---------------------------------------------------------


def test_validate_date_rejects_bad_format():
    with pytest.raises(ValueError):
        validate_date("2025-01-01", "--date-start")
    with pytest.raises(ValueError):
        validate_date("13/40/2025", "--date-start")


def test_validate_date_accepts_good_format():
    assert validate_date("01/01/2025", "--date-start") == "01/01/2025"


def test_validate_name_rejects_unsafe_values():
    for bad in ("../escape", "/etc/passwd", "-leading-dash", ".leading-dot", "has space", "semi;colon"):
        with pytest.raises(ValueError):
            validate_name(bad)


def test_validate_name_accepts_safe_values():
    assert validate_name("sbir-phase1-ai-software-2025-2026") == "sbir-phase1-ai-software-2025-2026"


def test_main_rejects_bad_date(capsys):
    rc = main(["--name", "ok-name", "--date-start", "2025-01-01"])
    assert rc == 1
    assert "error" in capsys.readouterr().err.lower()


def test_main_rejects_unsafe_name(capsys):
    rc = main(["--name", "../escape"])
    assert rc == 1
    assert "error" in capsys.readouterr().err.lower()
