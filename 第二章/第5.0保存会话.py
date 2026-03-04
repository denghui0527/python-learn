"""
会话需要保存：
    用户与ai的交互信息
    机器人的信息：昵称，性格
    会话标识（需要唯一）
"""
import json
import os

import streamlit as st
from datetime import datetime
# 会话标识
if "current_session" not in st.session_state:
    st.session_state["current_session"] = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

with st.sidebar:
    st.subheader("AI控制面板")
   if st.button("新建会话",icon="👽",width="stretch"):
       # 点击了新建会话
       # 1.先保存当前会话-->从session.state里获取所有的数据，序列化成json对象存储到文件中
       session_data = {
           "nick_name": st.session_state["nick_name"],
           "nature": st.session_state["nature"],
           "message": st.session_state["message"],
           "current_session": st.session_state["current_session"]
       }

       # 将所文件都存储在session目录下
       if not os.path.exists("session"):
           os.mkdir("session")

       with open(f"session/{st.session_state['current_session']}.json","w",encoding="utf-8") as f:
           json.dump(session_data,f,ensure_ascii=False,indent=2)


       # 2.创建新的会话
