import ollama
import streamlit as st
import time

# 创建可访问ollama的客户端对象
client = ollama.Client(host="http://localhost:11434")

# 初始化消息记录
if 'message' not in st.session_state:
    st.session_state['message'] = []

# 添加标题
st.title("热爱诗词的ai聊天机器人")

# divider：分隔符
st.divider()

# 用户输入问题
prompt = st.chat_input("请输入你的问题：")

# 判断用户输入的问题
if prompt:
    # 将用户提问的问题加入到历史记录中
    st.session_state['message'].append({"role": "user", "content": prompt})
    # 遍历消息列表
    for message in st.session_state['message']:
        st.chat_message(message['role']).markdown(message['content'])

    with st.spinner("思考中..."):
        # 调用ollama调用api，并给出回答
        response = client.chat(
            model='deepseek-lora-q4',
            messages=[{"role": "user", "content": prompt}]
        )
        # 从response中取出message和content
        st.session_state['message'].append({"role": "assistant", "content": response['message']['content']})

        # 在页面中显示ai回答信息
        st.chat_message("assistant").markdown(response['message']['content'])

