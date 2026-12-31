# LLM Evaluation and Monitoring Platform

Tests a RAG app for answer accuracy, expected source and response time.

## How it works
1. `runner.py` sends test questions to the app.
2. `scorer.py` grades answers with an LLM judge and checks sources.
3. `save_run.py` stores each run in SQLite.
4. `dashboard.py` shows results in Streamlit.

## Results (10 questions)
| Chunks sent | Pause between tests | Accuracy | Avg response time |
|---|---|---|---|
| 5 | 2s | 90% | 0.63s |
| 10 | 2s | 100% | 6.65s |
| 8 | 15s | 100% | 0.93s |

A failed question was traced to a chunk ranked 8th. The slowdown at 10 chunks
is likely due to API rate limits (not confirmed).

## Setup
    pip install -r requirements.txt
Add `GROQ_API_KEY` and `JUDGE_MODEL` to `.env`, then start the app being tested
on port 8010.

## Limitations
Small test set. The LLM judge can make mistakes.
## Automated testing (CI)
A GitHub Actions workflow in the
[knowledge-assistant](https://github.com/lokeshnangili/knowledge-assistant)
repository runs this platform against the app on each push. It rebuilds the
document index, starts the API, scores the answers and fails below 90% accuracy.
**Live dashboard:** YOUR_LINK
(shows saved evaluation results)