import OpenAI from 'openai';

const client = new OpenAI({
  baseURL: 'https://api.dinalabs.ir/v1',
  apiKey: process.env.DINALABS_API_KEY,
});

const stream = await client.chat.completions.create({
  model: 'dinalabs/fast',
  stream: true,
  messages: [{ role: 'user', content: 'از یک تا پنج به فارسی بشمار.' }],
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? '');
}
process.stdout.write('\n');
