import pandas as pd
import pytest

from analyzer.loader import DataError
from analyzer.stats import summarize


def test_summarize_values():
    result = summarize(pd.DataFrame({"v": [10, 20, 60]}), "v")
    assert result == {"count": 3, "mean": 30.0, "min": 10.0, "max": 60.0}


@pytest.mark.parametrize("column", ["absent", "word"])
def test_summarize_bad_column(column):
    with pytest.raises(DataError):
        summarize(pd.DataFrame({"word": ["a", "b"]}), column)
