from openai import OpenAI

#获取客户端对象
client = OpenAI(

    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

#调用模型

response = client.chat.completions.create(
    model="qwen3.5-flash",  # 您可以按需更换为其它深度思考模型
    messages=[
        {"role":"system","content":"你是一个python专家，不说多余的话，回答精炼"},
        {"role":"assistant","content":"我是一个python专家，语言精炼"},
        {"role": "user", "content": "打印数字从0到10"}
        ]
)

print(response.choices[0].message.content);
print(response.choices[0].message.content);