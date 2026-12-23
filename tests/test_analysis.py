import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from analysis import correlation, mean, stdev

def test_mean():
    assert mean([2, 4, 6]) == 4

def test_stdev_zero_for_constant():
    assert stdev([5, 5, 5]) == 0

def test_correlation_perfect():
    assert abs(correlation([1, 2, 3], [2, 4, 6]) - 1.0) < 1e-9

def test_sample_data_exists():
    path = os.path.join(os.path.dirname(__file__), "..", "data", "sample_data.csv")
    with open(path) as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 36
