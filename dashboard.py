import sqlite3
import pandas as pd
import streamlit as st

st.title("LLM Evaluation Dashboard")

db = sqlite3.connect("eval.db")
df = pd.read_sql("SELECT * FROM results", db)
db.close()

run_id = st.selectbox("Choose a run", sorted(df["run_id"].unique(), reverse=True))
run = df[df["run_id"] == run_id]

col1, col2, col3 = st.columns(3)
col1.metric("Accuracy", f"{(run['verdict'] == 'PASS').mean():.0%}")
col2.metric("Failed", int((run["verdict"] == "FAIL").sum()))
col3.metric("Average time", f"{run['seconds'].mean():.2f}s")

st.subheader("Accuracy across runs")
accuracy = df.assign(passed=df["verdict"] == "PASS").groupby("run_id")["passed"].mean() * 100
st.bar_chart(accuracy)

st.subheader("Failed questions")
failed = run[run["verdict"] == "FAIL"]
if failed.empty:
    st.success("No failures in this run.")
else:
    st.dataframe(failed[["question", "expected", "answer", "sources"]])

st.subheader("All results")
st.dataframe(run[["question", "answer", "verdict", "seconds"]])