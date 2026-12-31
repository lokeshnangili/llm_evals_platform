import os
import time
import pandas as pd
from dotenv import load_dotenv
from groq import Groq

load_dotenv(override=True)
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

df = pd.read_csv("data/answers.csv")
verdicts, source_checks = [], []

for _, row in df.iterrows():
    prompt = f"""You are grading an AI answer.
Question: {row['question']}
Expected answer: {row['expected']}
AI answer: {row['answer']}

Does the AI answer agree with the expected answer?
Reply with one word only: PASS or FAIL."""

    reply = client.chat.completions.create(
        model=os.getenv("JUDGE_MODEL"),
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    text = reply.choices[0].message.content.strip().upper()
    verdicts.append("PASS" if text.startswith("PASS") else "FAIL")

    wanted = str(row["expected_source"]).lower()
    if wanted in ("none", "nan"):
        source_checks.append("not needed")
    else:
        found = wanted in str(row["sources"]).lower()
        source_checks.append("found" if found else "missing")

    time.sleep(2)

df["verdict"] = verdicts
df["source_check"] = source_checks
df.to_csv("data/scored.csv", index=False)

print(df[["expected", "verdict", "source_check"]].to_string())
passed = verdicts.count("PASS")
print(f"Score: {passed}/{len(df)}")
print(f"Average time: {df['seconds'].mean():.2f}s")