import pandas as pd
import pytest
import utils


def test_status_calc():
    """
    Test the status_calc function which generates training labels
    """
    assert utils.status_calc(50, 20, 12.2) == 1
    assert utils.status_calc(12.003, 10, 15) == 0
    assert utils.status_calc(-10, -30, 5) == 1
    assert utils.status_calc(-31, -30, 15) == 0
    assert utils.status_calc(15, 5, 10) == 1

    with pytest.raises(ValueError):
        utils.status_calc(12, 10, -3)


def test_data_string_to_float():
    """
    data_string_to_float() is a function that needs to meet lots of empirical requirements
    owing to the idiosyncrasies of Yahoo Finance's HTML. The main jobs are parsing negatives and
    abbreviations of big numbers.
    """
    assert utils.data_string_to_float("asdfNaN") == "N/A"
    assert utils.data_string_to_float(">N/A\n</") == "N/A"
    assert utils.data_string_to_float(">0") == 0
    assert utils.data_string_to_float("-3") == -3
    assert utils.data_string_to_float("4K") == 4000
    assert utils.data_string_to_float("2M") == 2000000
    assert utils.data_string_to_float("0.07B") == 70000000
    assert utils.data_string_to_float("-100.1K") == -100100
    assert utils.data_string_to_float("-0.1M") == -100000
    assert utils.data_string_to_float("-0.02B") == -20000000
    assert utils.data_string_to_float("-0.00") == 0
    assert utils.data_string_to_float("0.00") == 0
    assert utils.data_string_to_float("0M") == 0
    assert utils.data_string_to_float("010K") == 10000

    with pytest.raises(ValueError):
        utils.data_string_to_float(">0x")
    with pytest.raises(ValueError):
        utils.data_string_to_float("10k")
    with pytest.raises(ValueError):
        utils.data_string_to_float("2KB")


def test_duplicate_error_check(capsys):
    """
    duplicate_error_check() should print rows with consecutive duplicate values, ignoring
    duplicate zeroes and the columns which often (correctly) match their neighbours.
    """
    ignored_columns = ["Unix", "Price", "stock_p_change", "SP500", "SP500_p_change", "Float",
                       "200-Day Moving Average", "Short Ratio", "Operating Margin"]
    clean_row = dict.fromkeys(ignored_columns, 7)
    clean_row.update({"Market Cap": 1.5, "Revenue": 2.5, "EBITDA": 3.5})

    utils.duplicate_error_check(pd.DataFrame([clean_row]))
    assert capsys.readouterr().out == ""

    zeroes_row = dict(clean_row, Revenue=0, EBITDA=0)
    utils.duplicate_error_check(pd.DataFrame([zeroes_row]))
    assert capsys.readouterr().out == ""

    duplicate_row = dict(clean_row, Revenue=1.5)
    utils.duplicate_error_check(pd.DataFrame([duplicate_row]))
    assert "{1.5}" in capsys.readouterr().out


def test_duplicate_error_check_keeps_dataframe():
    """
    duplicate_error_check() should only inspect the dataframe, not change it
    """
    columns = ["Unix", "Price", "stock_p_change", "SP500", "SP500_p_change", "Float",
               "200-Day Moving Average", "Short Ratio", "Operating Margin", "Market Cap"]
    df = pd.DataFrame([range(len(columns))], columns=columns)
    original = df.copy()

    utils.duplicate_error_check(df)
    pd.testing.assert_frame_equal(df, original)
