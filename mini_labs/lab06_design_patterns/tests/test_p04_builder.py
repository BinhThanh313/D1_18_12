from datetime import date

import pytest

from labkit import load

m = load(__file__, "p04_builder")


def test_build_step_by_step_with_chaining():
    report = (
        m.ReportBuilder()
        .title("Doanh thu")
        .columns("date", "total")
        .between(date(2026, 1, 1), date(2026, 3, 31))
        .limit(10)
        .build()
    )
    assert report == m.Report(
        "Doanh thu", ("date", "total"), date(2026, 1, 1), date(2026, 3, 31), 10
    )


def test_optional_parts_can_be_skipped():
    report = m.ReportBuilder().columns("total").build()
    assert report.title == "Report"
    assert report.date_from is None
    assert report.limit is None


def test_same_day_range_is_allowed():
    day = date(2026, 5, 1)
    assert m.ReportBuilder().columns("total").between(day, day).build().date_to == day


@pytest.mark.parametrize(
    "configure",
    [
        lambda b: b,  # không có cột
        lambda b: b.columns("total").between(date(2026, 2, 1), date(2026, 1, 1)),
        lambda b: b.columns("total").limit(0),
    ],
    ids=["no-columns", "reversed-dates", "zero-limit"],
)
def test_invalid_report_cannot_be_built(configure):
    with pytest.raises(ValueError):
        configure(m.ReportBuilder()).build()
