import csv
from pathlib import Path
from common import ROOT, spark_session
from pyspark.sql import functions as F

CSV = ROOT / "data/raw/hour.csv"
OUT = ROOT / "reports" / "lab1"
OUT.mkdir(parents=True, exist_ok=True)

spark = spark_session("Lab1-E2-Query")
try:
    df = spark.read.csv(str(CSV), header=True, inferSchema=True)
    res = (df.filter(F.col("workingday") == 1)
             .groupBy("hr")
             .agg(F.round(F.avg("cnt"), 2).alias("avg_cnt"),
                  F.count("*").alias("n"))
             .orderBy("hr"))
    res.show(24, truncate=False)
    rows = [r.asDict() for r in res.collect()]
finally:
    spark.stop()

with open(OUT / "e2_result.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["hr", "avg_cnt", "n"])
    w.writeheader()
    w.writerows(rows)

# --- Kiem chung doc lap (Python thuan) cho hr = 8 va hr = 17 va hr = 3 ---
spark_by_hr = {r["hr"]: r for r in rows}
with open(CSV, encoding="utf-8") as f:
    data = [r for r in csv.DictReader(f) if r["workingday"] == "1"]
for hr in (3, 8, 17):
    vals = [int(r["cnt"]) for r in data if int(r["hr"]) == hr]
    py_avg = round(sum(vals) / len(vals), 2)
    ok = abs(py_avg - spark_by_hr[hr]["avg_cnt"]) < 0.01 and len(vals) == spark_by_hr[hr]["n"]
    print(f"hr={hr}: Python avg={py_avg}, n={len(vals)} | Spark avg={spark_by_hr[hr]['avg_cnt']}, "
          f"n={spark_by_hr[hr]['n']} -> {'KHOP' if ok else 'LECH'}")

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.bar([r["hr"] for r in rows], [r["avg_cnt"] for r in rows], color="#4C78A8")
    plt.xlabel("Gio trong ngay (hr)")
    plt.ylabel("Luot thue trung binh (cnt)")
    plt.title("E2: nhu cau trung binh theo gio - ngay lam viec")
    plt.savefig(OUT / "e2_chart.png", dpi=150, bbox_inches="tight")
except ImportError:
    print("Chua cai matplotlib: pip install matplotlib de ve bieu do")
