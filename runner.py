import time
import pandas as pd
import requests

URL = "http://127.0.0.1:8010/ask"

tests = pd.read_csv("data/questions.csv")
results = []

for _, row in tests.iterrows():
    question, expected, expected_source = row.iloc[0], row.iloc[1], row.iloc[2]

    start = time.time()
    reply = requests.get(URL, params={"question": question}, timeout=60)
    reply.raise_for_status()
    seconds = round(time.time() - start, 2)
    data = reply.json()

    results.append({
        "question": question,
        "expected": expected,
        "answer": data["answer"],
        "expected_source": expected_source,
        "sources": ", ".join(data["sources"]),
        "seconds": seconds,
    })
    print(f"Done in {seconds}s: {question}")
    time.sleep(15)

pd.DataFrame(results).to_csv("data/answers.csv", index=False)
print("Saved to data/answers.csv")