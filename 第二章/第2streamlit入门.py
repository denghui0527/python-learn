import streamlit as st
# 页面配置
st.set_page_config(
    page_title="streamlit 入门",
    page_icon="🧊",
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
st.title("streamlit 入门")
st.header("一级标题")
st.subheader("二级标题")

# 段落文字
st.write("如果已经关闭了运行 Streamlit 的命令提示符/PowerShell 窗口，服务会自动终止（Windows 会终止该窗口的所有子进程）。")
st.write("如果已经关闭了运行 Streamlit 的命令提示符/PowerShell 窗口，服务会自动终止（Windows 会终止该窗口的所有子进程）。")

#引入图片
st.image("resource/su7u.jpg")

# # 音频
# st.audio("resource/su7u.mp3")
# # 视频
# st.video("resource/su7u.mp4")
# logo
st.logo("resource/su7u.jpg")

# 表格
student_data = {
    "姓名":["dh","zzy","xty","nunu"],
    "性别":["男","女","女","男"]
}
st.table(student_data)
# 输入框
name = st.text_input("请输入姓名")
st.write(f"你输入的姓名{name}")

# 密码输入框
passwd = st.text_input("密码：",type="password")
st.write(f"偷看密码{passwd}")

# 单选按钮
st.radio("选择你的性别：",options=["男","女"])