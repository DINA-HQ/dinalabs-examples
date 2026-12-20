# نمونه‌کدهای API دینا لبز | Dina Labs AI API Examples

نمونه‌کدهای آماده و سازگار با **OpenAI SDK** برای استفاده از [**دینا لبز (Dina Labs)**](https://dinalabs.ir) در زبان‌ها و ابزارهای مختلف.

با یک کلید API و یک نشانی پایه (`https://api.dinalabs.ir/v1`)، بدون تغییر در ساختار کد به صدها مدل هوش مصنوعی (Claude، GPT، Gemini، DeepSeek، Qwen، Grok و مدل‌های ساخت ایران، تصویر، ویدیو، صدا، بردار متن و رتبه‌بندی) با **پرداخت تومانی** و **دسترسی مستقیم از داخل ایران** متصل شوید.

> **OpenAI-compatible AI model gateway for Iran:** One API key for 600+ models, prepaid in Iranian Toman through local bank gateways, directly reachable from Iran. Change only `base_url` and `api_key`.

## شروع سریع | Quick Start

1. در [کنسول دینا لبز](https://dinalabs.ir/login) ثبت‌نام کنید و از بخش «کلیدها» یک کلید بسازید.
2. کلید را در متغیر محیطی بگذارید:

```bash
export DINALABS_API_KEY="sk-dina-..."
```

3. فقط `base_url` را روی `https://api.dinalabs.ir/v1` تنظیم کنید:

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.dinalabs.ir/v1",
    api_key=os.environ["DINALABS_API_KEY"],
)

reply = client.chat.completions.create(
    model="dinalabs/auto",
    messages=[{"role": "user", "content": "سلام! یک جملهٔ کوتاه دربارهٔ API بنویس."}],
)
print(reply.choices[0].message.content)
```

## محتویات این مخزن | What's Inside

| پوشه / فایل | توضیح |
|---|---|
| [`curl/examples.sh`](curl/examples.sh) | درخواست‌های cURL برای گفتگو، استریم، مسیریاب‌ها، ساخت تصویر، بردار متن، رتبه‌بندی (Rerank)، گفتار و رونویسی |
| [`python/chat.py`](python/chat.py) | گفتگو و فراخوانی مدل‌های مختلف با Python (`openai` SDK) |
| [`python/stream.py`](python/stream.py) | دریافت پاسخ جریانی (Streaming) |
| [`python/rag_rerank.py`](python/rag_rerank.py) | ساخت بردار متن (`/embeddings`) و رتبه‌بندی دوبارهٔ اسناد (`/rerank`) برای RAG |
| [`python/telegram_bot.py`](python/telegram_bot.py) | ربات تلگرام ساده متصل به API دینا لبز |
| [`node/chat.mjs`](node/chat.mjs) | گفتگو در Node.js / TypeScript با `openai` SDK |
| [`node/stream.mjs`](node/stream.mjs) | دریافت پاسخ جریانی در Node.js |
| [`php/chat.php`](php/chat.php) | درخواست ساده با PHP (مناسب برای پروژه‌های Laravel و WordPress) |
| [`integrations/README.md`](integrations/README.md) | تنظیم سریع Cursor، Cline، OpenCode، Continue، Aider، Open WebUI و n8n |

## مسیریاب‌های آماده | Built-in Routers

به‌جای نام یک مدل مشخص، می‌توانید از شناسه‌های مسیریاب دینا لبز استفاده کنید تا درخواست به‌صورت خودکار به بهترین مدل با جایگزین (Fallback) هدایت شود:

| شناسه | کاربرد |
|---|---|
| `dinalabs/auto` | انتخاب متوازن و قوی برای بیشتر کارها |
| `dinalabs/coding` | بهترین مدل‌های ابزارپذیر برای کدنویسی و عامل‌ها |
| `dinalabs/cheap` | ارزان‌ترین مدل توانا برای کارهای پرتعداد (زمینهٔ دست‌کم ۱۲۸K) |
| `dinalabs/fast` | سریع‌ترین پاسخ برای گفتگوی زنده |

جزئیات بیشتر: [مسیریاب‌های دینا لبز](https://dinalabs.ir/routers)

## مسیرهای API | Endpoints

پایه: `https://api.dinalabs.ir/v1`

- `POST /chat/completions` — گفتگو، استریم، tools، vision و مدل‌های موسیقی (مثل Google Lyria)
- `POST /images` — ساخت و ویرایش تصویر
- `POST /videos` — ساخت ویدیو
- `POST /audio/speech` — تبدیل متن به گفتار (TTS)
- `POST /audio/transcriptions` — تبدیل گفتار به متن (STT)
- `POST /embeddings` — بردار عددی متن برای جست‌وجوی معنایی و RAG
- `POST /rerank` — مرتب‌سازی دوبارهٔ اسناد بر اساس ارتباط با پرس‌وجو
- `POST /decisions` و `POST /classify` — تصمیم‌گیری و دسته‌بندی با احتمال کالیبره
- `GET /models` — فهرست کامل مدل‌ها و قیمت تومانی

## پیوندهای مفید | Useful Links

- وب‌سایت: [dinalabs.ir](https://dinalabs.ir)
- فهرست و قیمت روز مدل‌ها (به تومان): [dinalabs.ir/models](https://dinalabs.ir/models)
- بسته‌های اعتبار و ماشین‌حساب هزینه: [dinalabs.ir/pricing](https://dinalabs.ir/pricing) ([pricing.md](https://dinalabs.ir/pricing.md))
- مدل‌های با تخفیف: [dinalabs.ir/discount](https://dinalabs.ir/discount)
- مدل‌های هوش مصنوعی ساخت ایران: [dinalabs.ir/iranian-models](https://dinalabs.ir/iranian-models)
- مستندات کامل: [dinalabs.ir/docs](https://dinalabs.ir/docs) ([llms.txt](https://dinalabs.ir/llms.txt))
- مقایسهٔ مدل‌ها بر اساس سازنده:
  [OpenAI / GPT](https://dinalabs.ir/models/openai) ·
  [Anthropic / Claude](https://dinalabs.ir/models/anthropic) ·
  [Google / Gemini](https://dinalabs.ir/models/google) ·
  [DeepSeek](https://dinalabs.ir/models/deepseek) ·
  [xAI / Grok](https://dinalabs.ir/models/x-ai) ·
  [Qwen](https://dinalabs.ir/models/qwen)
- تماس: `hi@dinalabs.ir` | [پشتیبانی دینا](https://support.dinahq.ir/new?product=dinalabs)

## مجوز | License

[MIT](LICENSE)
