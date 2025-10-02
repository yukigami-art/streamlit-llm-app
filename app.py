import os
from dotenv import load_dotenv
import streamlit as st
from langchain.chat_models import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

# ----------------------------
# .env ファイルから APIキーを読み込む
# ----------------------------
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# ----------------------------
# ページ設定
# ----------------------------
st.set_page_config(page_title="専門家AI チャット", layout="wide")

# ----------------------------
# LLM からの回答を取得する関数
# ----------------------------
def get_llm_response(input_text, expert_type, api_key):
    expert_prompts = {
        "猫の専門家": "あなたは猫の専門家です。猫の行動、健康、飼育方法、品種などについて詳しく、優しく教えてください。",
        "赤ちゃんの専門家": "あなたは赤ちゃんの専門家です。赤ちゃんの成長・発達、育児方法、健康管理について詳しく、分かりやすく教えてください。"
    }

    llm = ChatOpenAI(
        model_name="gpt-4o-mini",
        temperature=0.7,
        openai_api_key=api_key
    )

    messages = [
        SystemMessage(content=expert_prompts[expert_type]),
        HumanMessage(content=input_text)
    ]

    result = llm(messages)
    return result.content

# ----------------------------
# アプリタイトルと概要
# ----------------------------
st.title("専門家AI チャット")
st.markdown("### Webアプリの概要")
st.write("このアプリは、猫の専門家または赤ちゃんの専門家として振る舞うAIチャットボットです。")
st.markdown("### 操作方法")
st.write("1. 専門家を選択\n2. 質問を入力\n3. 「質問を送信」をクリック")

st.markdown("---")

# ----------------------------
# 専門家選択
# ----------------------------
expert_type = st.radio(
    "専門家を選択してください:",
    ["猫の専門家", "赤ちゃんの専門家"],
    horizontal=True
)
st.info(f"{expert_type} が対応します。")

# ----------------------------
# 入力フォーム
# ----------------------------
with st.form("chat_form"):
    user_input = st.text_area("質問を入力してください:", height=100, placeholder="ここに質問を入力...")
    submitted = st.form_submit_button("質問を送信", use_container_width=True)

# ----------------------------
# フォーム送信時の処理
# ----------------------------
if submitted:
    if not user_input:
        st.warning("質問を入力してください。")
    elif not api_key:
        st.error(".env に OpenAI API Key が設定されていません。")
    else:
        with st.spinner("回答を生成中..."):
            try:
                response = get_llm_response(user_input, expert_type, api_key)
                st.markdown("### あなたの質問:")
                st.write(user_input)
                st.markdown("### 専門家からの回答:")
                st.write(response)
            except Exception as e:
                st.error(f"エラーが発生しました: {str(e)}")