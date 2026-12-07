import pytest
from week8.seasons import seasons
import datetime


def test_birth_date_check():
    with pytest.raises(SystemExit):
        seasons.birth_date_check("n")
    with pytest.raises(SystemExit):
        seasons.birth_date_check(f"jan,1999 ")
    with pytest.raises(SystemExit):
        seasons.birth_date_check("1000000")
    with pytest.raises(SystemExit):
        seasons.birth_date_check("100")


def test_minutes():
    assert seasons.minutes(datetime.date(1999, 1, 1)) == 14689440


def test_c0nvert():
    assert seasons.c0nvert("100") == "One hundred"
    assert seasons.c0nvert("00") == "Zero"
