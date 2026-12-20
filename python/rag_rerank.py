import os
import requests

BASE = "https://api.dinalabs.ir/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['DINALABS_API_KEY']}"}

# 1. Create embeddings for documents
emb_res = requests.post(
    f"{BASE}/embeddings",
    headers=HEADERS,
    json={
        "model": "openai/text-embedding-3-small",
        "input": [
            "دینا لبز یک API سازگار با OpenAI با پرداخت تومانی است.",
            "با /rerank می‌توانید نتایج جست‌وجو را دوباره مرتب کنید.",
            "اعتبار دینا لبز تاریخ انقضا ندارد.",
        ],
    },
    timeout=30,
)
emb_res.raise_for_status()
print("Embeddings count:", len(emb_res.json()["data"]))

# 2. Rerank candidate documents against a user query
rerank_res = requests.post(
    f"{BASE}/rerank",
    headers=HEADERS,
    json={
        "model": "cohere/rerank-v3.5",
        "query": "آیا اعتبار منقضی می‌شود؟",
        "documents": [
            "دینا لبز یک API سازگار با OpenAI با پرداخت تومانی است.",
            "با /rerank می‌توانید نتایج جست‌وجو را دوباره مرتب کنید.",
            "اعتبار دینا لبز تاریخ انقضا ندارد.",
        ],
        "top_n": 2,
    },
    timeout=30,
)
rerank_res.raise_for_status()
print("Top reranked results:", rerank_res.json()["results"])
