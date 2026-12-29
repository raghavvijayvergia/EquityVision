# TODO

- [x] `backtesting.py`: stop cleanly when no stocks are predicted. The check is `num_positive_predictions < 0`, which is never true, so the code goes on to divide by zero.
- [x] `utils.py`: make `duplicate_error_check()` work on a copy, so it no longer drops columns from the caller's dataframe.
- [x] `tests/test_datasets.py`: rename `def_keystats_dimensions` to `test_keystats_dimensions` so pytest collects it, and fix anything it finds.
- [x] `current_data.py`: add a timeout and a status code check to `requests.get()`, so error pages are not saved as ticker data.
- [ ] `download_historical_prices.py`: make `build_dataset_iteratively()` use `idx_start` and `idx_end`, which are currently ignored.
- [x] `tests/test_variables.py`: update the expected names in `test_features_same`, which fails because both feature lists now use `Shares Short (prior month`.
- [ ] `download_historical_prices.py`: make `build_sp500_dataset()` use its `start` and `end` arguments, which are currently ignored.
- [ ] `parsing_keystats.py` and `current_data.py`: collect rows in a list instead of calling `df.append()`, which is slow and was removed in pandas 2.0.
- [ ] `tests/`: skip `test_statspath` and `test_forward_sample_dimensions` with a clear reason when `intraQuarter/` or `forward/` has not been downloaded.
- [ ] `current_data.py`: close each html file after reading it in `forward()`, using a `with` block.
- [ ] `stock_prediction.py`: return an empty list from `predict_stocks()` when no stocks are predicted, instead of `None`.
