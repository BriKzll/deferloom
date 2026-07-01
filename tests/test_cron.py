import time

import pytest

from deferloom.cron import Cron, _field


def test_parse():
    c = Cron.parse("0 7 * * *")
    assert c.minute == "0" and c.hour == "7"


def test_parse_bad():
    with pytest.raises(ValueError):
        Cron.parse("* * *")


def test_field_star():
    assert _field("*", 13, 0, 59)


def test_field_list_range_step():
    assert _field("1,5,9", 5, 0, 59)
    assert _field("10-20", 15, 0, 59)
    assert not _field("10-20", 21, 0, 59)
    assert _field("*/15", 30, 0, 59)
    assert not _field("*/15", 31, 0, 59)


def test_matches():
    c = Cron.parse("30 6 * * 1")  # Mondays 06:30
    t = time.strptime("2026-06-15 06:30:00", "%Y-%m-%d %H:%M:%S")  # a Monday
    assert c.matches(t)
    t2 = time.strptime("2026-06-16 06:30:00", "%Y-%m-%d %H:%M:%S")
    assert not c.matches(t2)
