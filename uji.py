import time
import matplotlib.pyplot as plt
from algoritma import *

t = muat_data()["tempo"].tolist()
ukuran = [1, 10, 100, 1000, 10000, 50000, len(t)]
ulang = 50000
hasil_iter, hasil_rec = [], []

for n in ukuran:
    data = t[:n]
    a, b = data[0], data[-1]

    s = time.perf_counter()
    for _ in range(ulang):
        lower_iter(data, a)
        upper_iter(data, b)
    hasil_iter.append((time.perf_counter() - s) / ulang * 1e6)

    s = time.perf_counter()
    for _ in range(ulang):
        lower_rec(data, a)
        upper_rec(data, b)
    hasil_rec.append((time.perf_counter() - s) / ulang * 1e6)

    print(n, round(hasil_iter[-1], 3), round(hasil_rec[-1], 3))

plt.plot(ukuran, hasil_iter, marker="o", label="Iteratif")
plt.plot(ukuran, hasil_rec, marker="o", label="Rekursif")
plt.xscale("log")
plt.xlabel("Ukuran input (n)")
plt.ylabel("Waktu rata-rata (µs)")
plt.title("Perbandingan running time Binary Search")
plt.legend()
plt.tight_layout()
plt.savefig("grafik.png", dpi=200)
plt.show()