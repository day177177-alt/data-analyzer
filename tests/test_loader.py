import pandas as pd
import pytest

from analyzer.loader import DataError, drop_gaps, read_table


def test_drop_gaps_removes_rows_and_reindexes():
    result = drop_gaps(pd.DataFrame({"v": [5.0, None, 7.0]}))
    assert result["v"].tolist() == [5.0, 7.0]
    assert list(result.index) == [0, 1]


def test_read_table_missing_file(tmp_path):
    with pytest.raises(DataError):
        read_table(tmp_path / "none.csv")
