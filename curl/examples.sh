#!/usr/bin/env bash
set -euo pipefail

# Export your key before running:
#   export DINALABS_API_KEY="sk-dina-..."
BASE="https://api.dinalabs.ir/v1"

echo "=== 1. List models ==="
curl -sS "$BASE/models" \
  -H "Authorization: Bearer $DINALABS_API_KEY" | head -c 500
echo ""

echo "=== 2. Chat completion (auto router) ==="
curl -sS "$BASE/chat/completions" \
  -H "Authorization: Bearer $DINALABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "dinalabs/auto",
    "messages": [{"role": "user", "content": "Say hello in Persian in one sentence."}]
  }'
echo ""

echo "=== 3. Streaming chat ==="
curl -sS -N "$BASE/chat/completions" \
  -H "Authorization: Bearer $DINALABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "dinalabs/fast",
    "stream": true,
    "messages": [{"role": "user", "content": "Count from 1 to 5."}]
  }'
echo ""

echo "=== 4. Embeddings ==="
curl -sS "$BASE/embeddings" \
  -H "Authorization: Bearer $DINALABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/text-embedding-3-small",
    "input": ["تهران پایتخت ایران است.", "اصفهان نصف جهان است."]
  }' | head -c 400
echo ""

echo "=== 5. Rerank documents ==="
curl -sS "$BASE/rerank" \
  -H "Authorization: Bearer $DINALABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "cohere/rerank-v3.5",
    "query": "پایتخت فرانسه کجاست؟",
    "documents": ["پاریس پایتخت فرانسه است.", "برلین پایتخت آلمان است.", "رم پایتخت ایتالیا است."],
    "top_n": 2
  }'
echo ""

echo "=== 6. Image generation ==="
curl -sS "$BASE/images" \
  -H "Authorization: Bearer $DINALABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-image-1",
    "prompt": "A minimalist watercolor of a Persian garden at dawn"
  }' | head -c 300
echo ""
