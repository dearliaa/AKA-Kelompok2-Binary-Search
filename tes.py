from algoritma import *

df = muat_data()
t = df["tempo"].tolist()

for a, b in [(100, 120), (60, 80), (150, 200)]:
    i = upper_iter(t, b) - lower_iter(t, a)
    r = upper_rec(t, b) - lower_rec(t, a)
    p = len(df[(df["tempo"] >= a) & (df["tempo"] <= b)])
    print(a, b, i, r, p)