import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.dinalabs.ir/v1",
    api_key=os.environ["DINALABS_API_KEY"],
)

stream = client.chat.completions.create(
    model="dinalabs/fast",
    messages=[{"role": "user", "content": "یک توضیح کوتاه دربارهٔ Streaming در API بده."}],
    stream=True,
)

for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
