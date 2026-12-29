# TODO

- [ ] `backtesting.py`: stop cleanly when no stocks are predicted. The check is `num_positive_predictions < 0`, which is never true, so the code goes on to divide by zero.
- [ ] `utils.py`: make `duplicate_error_check()` work on a copy, so it no longer drops columns from the caller's dataframe.
- [ ] `tests/test_datasets.py`: rename `def_keystats_dimensions` to `test_keystats_dimensions` so pytest collects it, and fix anything it finds.
- [ ] `current_data.py`: add a timeout and a status code check to `requests.get()`, so error pages are not saved as ticker data.
- [ ] `download_historical_prices.py`: make `build_dataset_iteratively()` use `idx_start` and `idx_end`, which are currently ignored.
