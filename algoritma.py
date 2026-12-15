import pandas as pd

def lower_iter(a, x):
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo

def upper_iter(a, x):
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] <= x:
            lo = mid + 1
        else:
            hi = mid
    return lo

def lower_rec(a, x, lo=0, hi=None):
    if hi is None:
        hi = len(a)
    if lo >= hi:
        return lo
    mid = (lo + hi) // 2
    if a[mid] < x:
        return lower_rec(a, x, mid + 1, hi)
    return lower_rec(a, x, lo, mid)

def upper_rec(a, x, lo=0, hi=None):
    if hi is None:
        hi = len(a)
    if lo >= hi:
        return lo
    mid = (lo + hi) // 2
    if a[mid] <= x:
        return upper_rec(a, x, mid + 1, hi)
    return upper_rec(a, x, lo, mid)

def muat_data(path="spotify-tracks-dataset-detailed.csv"):
    df = pd.read_csv(path)
    df = df.dropna(subset=["tempo"])
    df = df[df["tempo"] > 0]
    return df.sort_values("tempo").reset_index(drop=True)