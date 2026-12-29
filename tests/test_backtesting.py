import numpy as np
import backtesting


class NoBuyClassifier:
    """
    A stand-in for RandomForestClassifier which never predicts that a stock will outperform
    """

    def __init__(self, **kwargs):
        pass

    def fit(self, X, y):
        return self

    def predict(self, X):
        return np.zeros(len(X), dtype=bool)

    def score(self, X, y):
        return 0.5


def test_backtest_no_stocks_predicted(monkeypatch, capsys):
    """
    With no predicted stocks there are no trades to average, so backtest() should say so and stop
    """
    monkeypatch.setattr(backtesting, "RandomForestClassifier", NoBuyClassifier)
    backtesting.backtest()

    output = capsys.readouterr().out
    assert "No stocks predicted!" in output
    assert "Stock prediction performance report" not in output
