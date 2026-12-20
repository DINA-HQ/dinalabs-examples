import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.dinalabs.ir/v1",
    api_key=os.environ["DINALABS_API_KEY"],
)

reply = client.chat.completions.create(
    model="dinalabs/auto",
    messages=[
        {"role": "system", "content": "پاسخ‌ها را کوتاه، دقیق و به فارسی بنویس."},
        {"role": "user", "content": "سه کاربرد مهم API هوش مصنوعی در نرم‌افزار چیست؟"},
    ],
)

print(reply.choices[0].message.content)
print("Usage:", reply.usage)
