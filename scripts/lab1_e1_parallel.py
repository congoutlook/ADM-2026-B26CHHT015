import json
import os
import statistics
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = 3          # so lan do (sau 1 lan khoi dong/warm-up)
N_ROWS = 200_000_000


def worker(master: str) -> None:
    from pyspark.sql import SparkSession, functions as F
    os.environ["PYSPARK_PYTHON"] = sys.executable
    os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable
    spark = (SparkSession.builder.appName("E1-" + master).master(master)
             .config("spark.sql.shuffle.partitions", "4")
             .config("spark.driver.memory", "2g")
             .config("spark.ui.showConsoleProgress", "false")
             .getOrCreate())
    spark.sparkContext.setLogLevel("ERROR")
    try:
        def job():
            df = (spark.range(0, N_ROWS, 1, 4)           # 4 partition co dinh
                  .withColumn("g", F.col("id") % 100)
                  .withColumn("v", F.sqrt(F.col("id")) * F.sin(F.col("id")))
                  .groupBy("g").agg(F.sum("v").alias("s"), F.count("*").alias("n")))
            return df.count()
        job()                                            # warm-up, khong tinh
        times = []
        for _ in range(RUNS):
            t0 = time.perf_counter()
            job()
            times.append(time.perf_counter() - t0)
        parts = spark.range(0, N_ROWS, 1, 4).rdd.getNumPartitions()
        print("RESULT " + json.dumps({
            "master": master, "times_s": times,
            "median_s": statistics.median(times), "partitions": parts,
            "default_parallelism": spark.sparkContext.defaultParallelism}))
    finally:
        spark.stop()


def main() -> None:
    results = []
    for master in ("local[1]", "local[2]"):
        out = subprocess.run([sys.executable, __file__, "--worker", master],
                             capture_output=True, text=True, cwd=ROOT / "scripts")
        line = [l for l in out.stdout.splitlines() if l.startswith("RESULT ")]
        if not line:
            print(out.stdout, out.stderr)
            raise SystemExit("worker failed: " + master)
        results.append(json.loads(line[0][7:]))
        print(results[-1])
    outdir = ROOT / "reports" / "lab1"
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "e1_result.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        plt.bar([r["master"] for r in results], [r["median_s"] for r in results],
                color=["#4C78A8", "#F58518"])
        plt.ylabel("Median thoi gian (giay)")
        plt.title("E1: local[1] vs local[2] (%d lan do)" % RUNS)
        plt.savefig(outdir / "e1_bar.png", dpi=150, bbox_inches="tight")
    except ImportError:
        print("Chua cai matplotlib: pip install matplotlib de ve bieu do")
    speedup = results[0]["median_s"] / results[1]["median_s"]
    print("Speedup local[1]/local[2] = %.2fx" % speedup)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--worker":
        worker(sys.argv[2])
    else:
        main()
