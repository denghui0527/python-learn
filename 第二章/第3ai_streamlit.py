import streamlit as st
import os
from openai import OpenAI

# 页面配置
st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="🤖",
    #布局
    layout="wide",
    # 侧边栏
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://www.extremelycoolapp.com/help',
        'Report a bug': "https://www.extremelycoolapp.com/bug",
        'About': "# This is a header. This is an *extremely* cool app!"
    }
)

# 大标题
st.title("AI智能伴侣")
# logo
st.logo("resource/su7u.jpg")

# streamlit 的默认行为，每次触发输入框都会重新加载整个python文件，所以页面的内容没有被保存
print("-------------------python文件从头开始加载执行-----------------")

# 使用session_state保存数据
if "message" not in st.session_state:
    st.session_state["message"] = []

# 渲染缓存里存储的消息
for msg in st.session_state["message"]: #[{"role": "user", "content": prompt}]
    st.chat_message(msg["role"]).write(f"用户: {msg['content']}")

#系统提示词
system_prompt = "你叫妮妮，你是一个可爱甜美的机器人助手~"
client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'), base_url="https://api.deepseek.com")

# 消息输入
prompt = st.chat_input("请输入你的问题")
# 容器类型会自动转换为布尔值，如果容器内为空，则返回False
if prompt:
    # st.write(f"用户: {prompt}")
    st.chat_message("user").write(f"用户: {prompt}") # user 用户 ai 大模型
    print("-------------> 调用AI大模型，提示词：",prompt) # 调式
    st.session_state["message"].append({"role": "user", "content": prompt}) # 保存用户输入

    # print("============滚雪球",[
    #         {"role": "system", "content": system_prompt},
    #        # {"role": "user", "content": prompt},
    #         #使用滚雪球，让大模型记住之前的对话
    #         *st.session_state["message"]
    #     ])

    # 调用大模型
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": system_prompt},
           # {"role": "user", "content": prompt},
            #使用滚雪球，让大模型记住之前的对话
            *st.session_state["message"]
        ],
        # stream=False
        stream=True
    )

    # 非流式输出
    # st.chat_message("assistant").write(f"AI: {response.choices[0].message.content}")
    # print("<---------------- 大模型返回的结果",response.choices[0].message.content)
    # st.session_state["message"].append({"role": "assistant", "content": response.choices[0].message.content})  # 保存大模型返回的结果

    # 流式输出
    full_content = ""
    response_message = st.empty() # 创建一个空的容器,每次输出都会更新这个容器
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            content = chunk.choices[0].delta.content
            full_content += content
        response_message.chat_message("assistant").write(f"AI: {full_content}")
    st.session_state["message"].append({"role": "assistant", "content": full_content}) # 保存大模型返回的结果
