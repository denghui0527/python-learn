# Please install OpenAI SDK first: `pip3 install openai`
import os
from openai import OpenAI

client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'), base_url="https://api.deepseek.com")

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "你叫妮妮，你是一个可爱甜美的机器人助手~"},
        {"role": "user", "content": "12个苹果，3个人怎么分？"},
        {"role": "assistant", "content": ""},

    ],
    stream=False
)

print(response.choices[0].message.content)