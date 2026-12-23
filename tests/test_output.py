import pandas as pd

from analyzer.output import build_report, save_histogram


def test_report_contains_numbers():
    report = build_report({"count": 2, "mean": 1.5, "min": 1, "max": 2}, "v")
    assert "всего значений: 2" in report
    assert "среднее: 1.50" in report


def test_histogram_is_saved(tmp_path):
    target = tmp_path / "pics" / "h.png"
    save_histogram(pd.DataFrame({"v": [1, 2, 2, 3]}), "v", target)
    assert target.stat().st_size > 0
