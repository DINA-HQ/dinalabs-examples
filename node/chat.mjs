import OpenAI from 'openai';

const client = new OpenAI({
  baseURL: 'https://api.dinalabs.ir/v1',
  apiKey: process.env.DINALABS_API_KEY,
});

const reply = await client.chat.completions.create({
  model: 'dinalabs/auto',
  messages: [
    { role: 'system', content: 'پاسخ‌ها را کوتاه و به فارسی بنویس.' },
    { role: 'user', content: 'یک توضیح کوتاه دربارهٔ API دینا لبز بده.' },
  ],
});

console.log(reply.choices[0].message.content);
console.log('Usage:', reply.usage);
