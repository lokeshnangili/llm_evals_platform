import sqlite3
from datetime import datetime
import pandas as pd

df = pd.read_csv("data/scored.csv")

run_id = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
df["run_id"] = run_id

db = sqlite3.connect("eval.db")
df.to_sql("results", db, if_exists="append", index=False)

history = pd.read_sql(
    """SELECT run_id,
              COUNT(*) AS total,
              SUM(verdict = 'PASS') AS passed,
              ROUND(AVG(seconds), 2) AS avg_seconds
       FROM results
       GROUP BY run_id
       ORDER BY run_id""",
    db,
)
db.close()

print(history.to_string(index=False))