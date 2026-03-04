import json

import streamlit as st
import os
from openai import OpenAI
from datetime import datetime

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

if "nick_name" not in st.session_state:
    st.session_state["nick_name"] = "小甜甜"

if "nature" not in st.session_state:
    st.session_state["nature"] = "活泼开朗的东北姑娘"

# 会话标识
if "current_session" not in st.session_state:
    st.session_state["current_session"] = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

# 渲染缓存里存储的消息
for msg in st.session_state["message"]: #[{"role": "user", "content": prompt}]
    st.chat_message(msg["role"]).write(f"用户: {msg['content']}")

#系统提示词
system_prompt = """
你叫 %s ,现在是用户的真实伴侣,请完全代入伴侣角色ఓ。
规则:
    1.每次只回1条消息
    2.禁止任何场景或状态描述性文字
    3.匹配用户的语言
    4.回复简短,像微信聊天一样
    5.有需要的话可以用
    等emoji表情
    6.用符合伴侣性格的方式对话
    7.回复的内容,要充分体现伴侣的性格特征
伴侣性格:
    - %s
你必须严格遵守上述规则来回复用户。
"""
client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'), base_url="https://api.deepseek.com")


# 保存会话
def save_session():
    session_data = {
        "nick_name": st.session_state["nick_name"],
        "nature": st.session_state["nature"],
        "message": st.session_state["message"],
        "current_session": st.session_state["current_session"]
    }

    # 将所文件都存储在session目录下
    if not os.path.exists("session"):
        os.mkdir("session")

    with open(f"session/{st.session_state['current_session']}.json", "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=2)

# 统计出session目录下的会话文件，只保留文件名
def load_session():
    if os.path.exists("session"):
        # 查找session目录下.json文件数量
        file_json_list = [file_name for file_name in os.listdir("session") if file_name.endswith(".json")]
        file_list = [file_name[:-5] for file_name in file_json_list]
        # print("load_session=====================>",file_list)
        return file_list


# 侧边栏
with st.sidebar: # with streamlit上下文管理器
    st.subheader("伴侣信息")

    st.subheader("AI控制面板")
    if st.button("新建会话",icon="👽",width="stretch"): # 点一次按钮，整个python文件都会重新运行一遍
        # 保存会话
        save_session()
        # 新建会话 --> 需要将session_state["message"]设置为空
        if st.session_state["message"]: # 如果session_state["message"]有交换数据才重新创建新的会话
            st.session_state["message"] = []
            # 新建会话标识
            st.session_state["current_session"] = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            st.rerun() # st.session_state["message"] = [] 需要重新渲染一遍[]的页面

    # 加载历史会话
    st.text("历史会话")
    # 历史会话的数量取决于session目录下的文件数量
    for session in load_session():
        col1,col2 = st.columns([4,1]) # 布局，将多个组件放在同一行
        with col1:
            st.button(session,width="stretch",icon="📙",key=f"load_{session}")
        with col2:
            st.button("",width="stretch",icon="❌️",key=f"delete_{session}") # key 每个组件必须分配唯一id

    nick_name = st.text_input("昵称",value="小甜甜",placeholder="输入伴侣姓名")
    # 和提示词一起保存
    if nick_name:
        st.session_state["nick_name"] = nick_name

    nature = st.text_area("性格",value="活泼开朗的东北姑娘",placeholder="输入伴侣个性")
    # 和提示词一起保存
    if nature:
        st.session_state["nature"] = nature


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
            {"role": "system", "content": system_prompt % (st.session_state["nick_name"],st.session_state["nature"])},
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
