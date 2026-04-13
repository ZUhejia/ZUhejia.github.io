#调用deepseek官方模型
#导入 库
import streamlit  as st
from openai import OpenAI
import os
import json
from datetime import datetime


#设置页面
st.set_page_config(
    page_title="ZU对话",
    page_icon="🤖",

    #布局
    layout="wide",
    #侧边栏状态
    initial_sidebar_state="expanded",
    menu_items={}
)
    #大标题
st.title("ZU的对话")
time=datetime.now().strftime("当前对话：%Y-%m-%d %H:%M:%S")
st.subheader(time)
print( time)
    #页面logo
st.logo("😗")


#定义保存会话函数
def save_chat():
    session_data = {
        "name": st.session_state.Ai_name,
        "xingge": st.session_state.Ai_xingge,
        "Ai_tiam": st.session_state.Ai_tiam,
        "messages": st.session_state.messages
    }
    # 如果chat 文件夹不存在，则创建
    if not os.path.exists("resource/chat"):
        os.makedirs("resource/chat")
    # 保存到 文件
    with open(f"resource/chat/{st.session_state.Ai_tiam}", "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False,  indent=2)


# 展示历史会话函数
def show_chat():
    chat_list=[]
    #加载chat目录下的会话
    if os.path.exists("resource/chat"):
        #列出指定目录下的文件名
        for file_name in os.listdir("resource/chat"):
            if file_name.endswith(".json"):

                chat_list.append(file_name[5:-5])
    return chat_list
# 加载历史会话
def load_chat(file_name):
    file_name.sort(reverse=True)
    for name in file_name:
        col1, col2 =st.columns([4,1])
        with col1:
            if st.button(f"💬 {name}",width="stretch",key=f"show_{name}",type="primary" if f"chat_{name}.json"==st.session_state.Ai_tiam else "secondary"):
                with open(f"resource/chat/chat_{name}.json","r",encoding="utf-8") as f:
                    session_data = json.load(f)
                        # 加载选中的会话
                    st.session_state.messages = session_data.get('messages')
                    st.session_state.Ai_name = session_data.get('name')
                    st.session_state.Ai_xingge = session_data.get('xingge')
                    st.session_state.Ai_tiam = session_data.get('Ai_tiam')
                    st.rerun()
            with col2:
                #删除会话
                if st.button("❌",width="stretch",key=f"d elete_{name}"):
                    os.remove(f"resource/chat/chat_{name}.json")
                    #如果删除当前会话则更新消息列表
                    if f"chat_{name}.json"==st.session_state.Ai_tiam:
                        st.session_state.messages = []
                        st.session_state.Ai_tiam = datetime.now().strftime("chat_%Y%m%d_%H%M%S.json")
                    st.rerun()

# 删除历史会话


# 初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []
# 初始化会话时间
if "Ai_tiam" not in st.session_state:
    st.session_state.Ai_tiam=datetime.now().strftime("chat_%Y%m%d_%H%M%S.json")

#初始AI姓名性格
#昵称
if "Ai_name" not in st.session_state:
    st.session_state.Ai_name = "小美"
#性格
if "Ai_xingge" not in st.session_state:
    st.session_state.Ai_xingge = """
温柔的长沙姑娘
    """

#侧边栏
with st.sidebar:
    # 侧边栏标题
    st.header("AI")
    # 新建会话控件
    if st.button("✨ 新建聊天", use_container_width=True):
        # 保存会话数据
        if st.session_state.messages:
            if st.session_state.Ai_name:
                save_chat()


                #创建新会话
                st.session_state.messages = []
                st.session_state.Ai_tiam = datetime.now().strftime("chat_%Y%m%d_%H%M%S.json")
                save_chat()


    #历史会话
    st.divider()#分割线
    st.subheader("📜 历史会话")


    #加载历史会话
    show=show_chat()
    load_chat(show)
    #展示历史会话


    #删除历史会话

    #侧边栏标题
    st.divider()  # 分割线
    st.header("⚙️ AI的身份")

    #用户设置姓名
    Ai_name = st.text_input("姓名",placeholder="是谁",value=st.session_state.Ai_name)
    if Ai_name :
        st.session_state.Ai_name = Ai_name
    #用户设置性格
    Ai_xingge = st.text_area("性格",placeholder="是什么性格",value=st.session_state.Ai_xingge)
    if Ai_xingge :
        st.session_state.Ai_xingge = Ai_xingge
    st.divider()
    st.info("💡 在会话前设置AI，否则使用默认，每次会话性格固定~")
    # 指定默认身份
    Ai_shenfen = f"你是:{st.session_state.Ai_name},你的性格是:{st.session_state.Ai_xingge}"
print(Ai_shenfen)
# 展示往期聊天信息
for message in st.session_state.messages:  # 形式:{"role": 角色, "content": 信息}
    if message["role"] == "user":#(保持自定义头像)
        avatar = "🐷"
    else:
        avatar = "👨"#(avatar是保存头像的)
    # if message["role"] == "🐟":
    #     st.chat_message("🐟").write(message["content"])
    # else:
    #     st.chat_message("👨‍💻").write(message["content"])
    st.chat_message(avatar).write(message["content"])#(不改变列表里面的值,让头保持自定义)
# 设置客户端对象
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com"
)

#输入框
#yhsr(用户输入)
yhsr=st.chat_input("你想说点什么~")
if yhsr:#字符串自动转化为bool值,非空=True,空=False
#显示用户输入
    st.chat_message("🐷").write(yhsr)
    #添加用户输入到会话历史
    st.session_state.messages.append({"role": "user", "content": yhsr})
    #生成回复
    #调用AI交互
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": Ai_shenfen},
            *st.session_state.messages
        ],
        stream=True
    )
    #显示AI回复
    # #非流式输出的解析方式
    # st.chat_message("👨‍💻").write(response.choices[0].message.content) #response.choices[0].message.content(大模型返回的消息)
    # 流式输出
    #创建空容器response_message
    response_message=st.empty ()
    all_response=""#保存所有回复
    for chunk in response:#遍历所有回复
        if chunk.choices[0].delta.content is not None:#判断是否有内容
            content=chunk.choices[0].delta.content#把内容保存在content中
            all_response+=content
    #流式展示
            response_message.chat_message("👨").write(all_response)
    #添加AI回复到会话历史
    st.session_state.messages.append({"role": "assistant", "content":all_response})
    #保存会话数据
    save_chat()
#测试
for i in st.session_state.messages:
    print( i)

