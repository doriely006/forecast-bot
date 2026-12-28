import json
from datetime import datetime, timezone
from pathlib import Path

import standings

FIX = json.loads((Path(__file__).parent / "fixtures" / "standings.json").read_text())
ME = "fixture-forecast-bot"


POSTS: dict = {}


def post(pid, last_fc, score, resolved="2026-11-20T00:00:00Z", history=True, extra=None):
    sd = {"spot_peer_score": score, "baseline_score": 1.0, "coverage": 1.0} if score is not None else {}
    mine = {"history": [{"start_time": last_fc}] if history else [], "latest": {"start_time": last_fc}, "score_data": sd}
    return {"id": pid, "question": {"type": "binary", "resolution": "yes", "actual_resolve_time": resolved,
                                    "my_forecasts": mine, **(extra or {})}}


def fake_get(url, headers=None, timeout=30):
    if url.endswith("/users/me"):
        return {"username": ME}
    if url.endswith("/projects/tournaments/minibench/"):
        return FIX["minibench_project"]
    if "/projects/tournaments/market-pulse-" in url:
        return FIX["minibench_project"]
    if url.endswith("/leaderboards/project/33121/"):
        return FIX["main"]
    if url.endswith(("/leaderboards/project/33999/", "/leaderboards/project/33228/", "/leaderboards/project/33016/")):
        return FIX["minibench"]
    if "/posts/?" in url:
        return POSTS.get(("main" if "tournaments=33121" in url else "other"), {"results": []})
    raise AssertionError(url)


def test_rank_among_everyone():  # v0.4.14: official rank, humans count, excluded entries do not
    entries = standings.parse_entries(FIX["main"])
    rank, total, mine = standings.full_standing(entries, ME)
    assert (rank, total) == (6, 7) and mine.questions == 44
    assert standings.full_standing(entries, "nobody") is None
    row = lambda n, bot, r, ex: {"user": {"username": n, "is_bot": bot}, "rank": r, "score": 1.0, "exclusion_status": ex}
    board = [{"is_primary_leaderboard": True, "entries": [
        row("human-a", False, 1, 0), row("metac-x", True, 2, 3), row("human-b", False, 2, 0), row(ME, True, 3, 0)]}]
    assert standings.full_standing(standings.parse_entries(board), ME)[:2] == (3, 3)


def test_stop_loss_rule():  # v0.4.10: Claude-era resolved count and mean peer score, not rank
    assert "未滿 40" in standings.stop_loss_verdict(39, -50.0)
    assert "觸發停損" in standings.stop_loss_verdict(40, -0.01)
    assert "繼續" in standings.stop_loss_verdict(40, 0.0)
    assert "繼續" in standings.stop_loss_verdict(55, 2.5)
    assert "觸發停損" in standings.stop_loss_verdict(40, 3.0, min_avg=5.0)  # STOP_LOSS_MIN_AVG override


def test_score_data_and_era_split():
    cut = standings._iso("2026-11-12T13:55:00Z")
    posts = [post(1, "2026-11-10T00:00:00Z", -40.0), post(2, "2026-11-12T13:55:00Z", 4.0),
             post(3, 1794700800, 2.0),  # unix seconds, after the cutoff
             post(4, "2026-11-13T00:00:00Z", None),  # no score yet: not counted
             post(5, "2026-11-13T00:00:00Z", 9.0, history=False),  # never forecast: skipped
             post(6, "2026-11-13T00:00:00Z", 9.0, resolved=None, extra={"resolution": None})]  # unresolved
    rows, keys = [], set()
    for p in posts:
        r, k = standings.scored_questions(p)
        rows += r
        keys |= k
    assert keys == {"spot_peer_score", "baseline_score", "coverage"} and len(rows) == 4
    (cn, ca), (on, oa) = standings.era_stats(rows, cut)
    assert (cn, ca) == (2, 3.0) and (on, oa) == (1, -40.0)
    lines = "\n".join(standings.score_lines("正賽", rows, keys, cut)[0])
    assert "Claude 時代" in lines and "n=2，每題平均 peer score +3.00" in lines and "舊時代 n=1" in lines
    assert "post 1｜binary｜" in lines and "peer -40.00" in lines


def _main_with(n_new, score_new, n_old=3):
    POSTS["main"] = {"results": [post(i, "2026-11-10T00:00:00Z", -20.0) for i in range(n_old)]
                     + [post(100 + i, "2026-11-15T00:00:00Z", score_new) for i in range(n_new)]}


def test_stop_loss_three_states_in_summary():
    env = {"METACULUS_TOKEN": "t"}
    _main_with(39, -3.0)
    assert "停損：Claude 時代已結算 39 題，未滿 40" in "\n".join(standings.standings_lines(env, fake_get))
    _main_with(40, -3.0)
    out = "\n".join(standings.standings_lines(env, fake_get))
    assert "觸發停損" in out and "n=40，每題平均 peer score -3.00" in out and "舊時代 n=3，每題平均 peer score -20.00" in out
    _main_with(40, 3.0)
    out = "\n".join(standings.standings_lines(env, fake_get))
    assert "觸發停損" not in out and "停損：Claude 時代已結算 40 題" in out and "繼續" in out
    POSTS.clear()


def test_summary_lines_from_fixture():
    lines = "\n".join(standings.standings_lines({"METACULUS_TOKEN": "t"}, fake_get))
    POSTS.clear()
    assert "正賽：第 6/7（不參與停損）" in lines and "未滿 40" in lines and "觸發停損" not in lines
    assert "MiniBench：第 2/3，獎金欄 $120" in lines
    assert "Market Pulse 26Q4：第 2/3，獎金欄 $120" in lines  # v0.4.9: third board, no stop-loss line
    assert "Market Pulse 27Q1：第 2/3" in lines and "Animal Futures：第 2/3" in lines  # v0.4.14
    assert lines.count("停損：") == 1


def test_unreadable_leaderboard_is_reported_not_raised():
    def broken(url, headers=None, timeout=30):
        if url.endswith("/users/me"):
            return {"username": ME}
        raise ValueError("bad payload")

    lines = "\n".join(standings.standings_lines({"BOT_USERNAME": ME}, broken))
    assert lines.count("讀不到排行榜") == 6


def test_runs_once_a_day_or_manually(tmp_path):
    env = {"STATE_DIR": str(tmp_path / "st")}
    d1 = datetime(2026, 11, 1, 3, 7, tzinfo=timezone.utc)
    assert standings.due(env, d1)  # nothing stored: fail-open
    standings.mark_done(env, d1)
    assert (tmp_path / "st" / "changed").exists()  # makes the workflow save the cache
    assert not standings.due(env, datetime(2026, 11, 1, 13, 7, tzinfo=timezone.utc))
    assert standings.due(env, datetime(2026, 11, 2, 2, 47, tzinfo=timezone.utc))
    assert standings.due({**env, "GITHUB_EVENT_NAME": "workflow_dispatch"}, d1)


def test_due_fails_open_on_unreadable_state(tmp_path):
    (tmp_path / "standings_day").write_bytes(b"\xff\xfe\x00")
    assert standings.due({"STATE_DIR": str(tmp_path)}, datetime(2026, 11, 1, 5, 0, tzinfo=timezone.utc))


def test_username_line():
    lines = standings.standings_lines({"METACULUS_TOKEN": "t"}, fake_get)
    assert f"- bot 帳號：{ME}" in lines


def test_bad_payload_dumps_shape_without_values():
    secret = "SECRET-VALUE-123"

    def odd(url, headers=None, timeout=30):
        if url.endswith("/users/me"):
            return {"username": ME, "email": secret}
        if "/projects/tournaments/" in url:
            return {"id": 5, "note": secret}
        return {"results": [secret, secret], "meta": {"x": secret}}  # strings, not dicts -> AttributeError

    lines = "\n".join(standings.standings_lines({"METACULUS_TOKEN": "t"}, odd))
    assert lines.count("讀不到排行榜（EntryShapeError: AttributeError") == 6
    assert "first entry type=str" in lines
    assert secret not in lines and "email" not in lines
    assert all(len(x) <= 400 for x in lines.splitlines())
    assert "top=list" in standings.shape_of([{"a": secret}]) and secret not in standings.shape_of([{"a": secret}])


def test_list_payload_picks_primary_then_first():
    e = lambda n: {"entries": [{"user": {"username": n}, "rank": 1}]}
    assert standings.parse_entries([e("a"), {**e("b"), "is_primary_leaderboard": True}])[0].username == "b"
    assert standings.parse_entries([e("a"), e("b")])[0].username == "a"
    assert standings.parse_entries([{"entries": []}]) == []
    assert standings.parse_entries([]) == []


def test_empty_board_is_clean_and_unusable_entries_dump_entry_shape():
    secret = "SECRET-VALUE-123"

    def get(url, headers=None, timeout=30):
        if url.endswith("/users/me"):
            return {"username": ME}
        if "/projects/tournaments/" in url:
            return {"id": 7}
        if url.endswith("/leaderboards/project/33121/"):
            return [{"is_primary_leaderboard": True, "entries": []}]
        return [{"entries": [{"who": {"name": secret}, "pos": secret}]}]

    lines = "\n".join(standings.standings_lines({"METACULUS_TOKEN": "t"}, get))
    assert "正賽：榜上 0 筆" in lines
    assert "first entry keys=who->{name},pos" in lines and secret not in lines


def test_board_overview_finds_bot_in_non_primary_board_without_leaking_others():
    secret = "OTHER-USER-XYZ"

    def e(n, r):
        return {"user": {"username": n}, "rank": r, "score": 1.5}

    boards = [
        {"name": "Main", "is_primary_leaderboard": True, "bot_exclusion_status": "exclude", "entries": [e(secret, 1)]},
        {"name": "Bots", "is_primary_leaderboard": False, "bot_exclusion_status": "include", "entries": [e(secret, 1), e(ME, 7)]},
    ]

    def get(url, headers=None, timeout=30):
        if url.endswith("/users/me"):
            return {"username": ME}
        if "/projects/tournaments/" in url:
            return {"id": 7}
        return boards

    lines = "\n".join(standings.standings_lines({"METACULUS_TOKEN": "t"}, get))
    assert "榜上還沒有" in lines and "'Main'（primary，bot_exclusion=exclude，1 筆）" in lines
    assert "'Bots'（non-primary，bot_exclusion=include，2 筆）" in lines
    assert f"{ME} 在此 board：rank 7，score 1.5" in lines and secret not in lines


# ---- v0.4.9: 429 backoff ----
import urllib.error

import pytest


@pytest.fixture(autouse=True)
def _no_real_sleep(monkeypatch):
    monkeypatch.setattr(standings.time, "sleep", lambda s: None)


def _err429(retry_after=None):
    from email.message import Message
    h = Message()
    if retry_after is not None:
        h["Retry-After"] = str(retry_after)
    return urllib.error.HTTPError("http://x", 429, "Too Many Requests", h, None)


def test_429_is_retried_with_retry_after_then_read():
    calls = {"n": 0}
    naps = []

    def flaky(url, headers=None, timeout=30):
        if url.endswith("/leaderboards/project/33999/"):
            calls["n"] += 1
            if calls["n"] <= 2:
                raise _err429(7 if calls["n"] == 1 else None)
        return fake_get(url, headers, timeout)

    lines = "\n".join(standings.standings_lines({"METACULUS_TOKEN": "t"}, flaky, naps.append))
    assert "MiniBench：第 2/3" in lines and "讀不到" not in lines
    assert 7 in naps and standings.RETRY_429_BASE_S * 2 in naps  # Retry-After honoured, then incremental
    assert naps.count(standings.REQUEST_GAP_S) >= 5  # gap before every request but the first


def test_429_forever_gives_up_within_cap_and_prints_unreadable():
    naps = []

    def always(url, headers=None, timeout=30):
        if url.endswith("/users/me"):
            return {"username": ME}
        raise _err429()

    lines = "\n".join(standings.standings_lines({"METACULUS_TOKEN": "t"}, always, naps.append))
    assert lines.count("讀不到排行榜（HTTPError") == 6
    retry_waits = [n for n in naps if n != standings.REQUEST_GAP_S]
    assert sum(retry_waits) <= standings.TOTAL_WAIT_CAP_S
    assert max(retry_waits) <= standings.RETRY_WAIT_CAP_S


def test_non_429_http_error_is_not_retried():
    naps = []

    def boom(url, headers=None, timeout=30):
        if url.endswith("/users/me"):
            return {"username": ME}
        raise urllib.error.HTTPError("http://x", 500, "err", None, None)

    lines = "\n".join(standings.standings_lines({"METACULUS_TOKEN": "t"}, boom, naps.append))
    assert lines.count("讀不到排行榜") == 6
    assert all(n == standings.REQUEST_GAP_S for n in naps)


# ---- v0.4.12: past MiniBench rounds stay visible after the slug moves on ----
def test_past_minibench_round_printed_when_slug_has_moved():
    lines = "\n".join(standings.standings_lines({"METACULUS_TOKEN": "t"}, fake_get))  # slug -> 33999
    POSTS.clear()
    assert "MiniBench：第 2/3" in lines and "MiniBench 前輪 33228：第 2/3" in lines


def test_past_round_equal_to_current_slug_is_not_repeated():
    def get(url, headers=None, timeout=30):
        if url.endswith("/projects/tournaments/minibench/"):
            return {"id": 33228, "slug": "minibench"}
        return fake_get(url, headers, timeout)

    lines = "\n".join(standings.standings_lines({"METACULUS_TOKEN": "t"}, get))
    POSTS.clear()
    assert "MiniBench：第 2/3" in lines and "前輪" not in lines


def test_past_rounds_env_override_and_off():
    off = "\n".join(standings.standings_lines({"METACULUS_TOKEN": "t", "STANDINGS_MINIBENCH_PAST": "none"}, fake_get))
    blank = "\n".join(standings.standings_lines({"METACULUS_TOKEN": "t", "STANDINGS_MINIBENCH_PAST": ""}, fake_get))
    POSTS.clear()
    assert "前輪" not in off
    assert "MiniBench 前輪 33228" in blank  # an unset repo variable arrives as "": falls back to the default
