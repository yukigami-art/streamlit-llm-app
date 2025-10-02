import os
from dotenv import load_dotenv
import streamlit as st
from langchain.chat_models import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

# ----------------------------
# .envファイルを読み込む
# ----------------------------
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# ----------------------------
# ページ設定
# ----------------------------
st.set_page_config(page_title="専門家AI チャット", page_icon="🐱", layout="wide")

# ----------------------------
# LLMからの回答を取得する関数
# ----------------------------
def get_llm_response(input_text, expert_type, api_key):
    """
    入力テキストと専門家タイプに基づいてLLMからの回答を取得する関数
    """
    expert_prompts = {
        "猫の専門家": """あなたは猫の専門家です。猫に関するあらゆる知識を持っており、
猫の行動、健康、飼育方法、品種、歴史などについて詳しく、優しく教えることができます。
猫愛にあふれた温かい口調で回答してください。猫の絵文字も適度に使ってください。🐱""",
        
        "赤ちゃんの専門家": """あなたは赤ちゃんの専門家です。新生児から幼児までの成長、発達、
健康、育児方法、離乳食、睡眠パターンなどについて豊富な知識を持っています。
親御さんに寄り添う優しい口調で、分かりやすく実用的なアドバイスを提供してください。
赤ちゃんの絵文字も適度に使ってください。👶"""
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
# アプリタイトルと説明
# ----------------------------
st.title("🐱🍼 専門家AI チャット")
st.markdown("### Webアプリの概要")
st.write("""
このアプリは、猫の専門家または赤ちゃんの専門家として振る舞うAIチャットボットです。
質問したい分野を選択して、専門的なアドバイスを受けることができます。
""")

st.markdown("### 操作方法")
st.write("""
1. **専門家を選択**: ラジオボタンで猫の専門家または赤ちゃんの専門家を選択してください
2. **質問を入力**: テキストボックスに質問を入力してください
3. **送信**: 「質問を送信」ボタンをクリックしてください
""")

st.markdown("---")

# ----------------------------
# 専門家の選択
# ----------------------------
expert_type = st.radio(
    "専門家を選択してください:",
    ["猫の専門家", "赤ちゃんの専門家"],
    horizontal=True
)

if expert_type == "猫の専門家":
    st.info("🐱 **猫の専門家** が対応します - 猫に関することなら何でも聞いてください！")
else:
    st.info("👶 **赤ちゃんの専門家** が対応します - 育児に関することなら何でも聞いてください！")

# ----------------------------
# 入力フォーム
# ----------------------------
with st.form("chat_form"):
    user_input = st.text_area("質問を入力してください:", height=100, placeholder="ここに質問を入力してください...")
    submitted = st.form_submit_button("質問を送信", use_container_width=True)

# ----------------------------
# フォーム送信時の処理
# ----------------------------
if submitted and user_input:
    if not api_key:
        st.error("OpenAI API Keyが設定されていません。.env を確認してください。")
    else:
        with st.spinner("回答を生成中..."):
            try:
                response = get_llm_response(user_input, expert_type, api_key)
                st.markdown("### 📝 あなたの質問:")
                st.write(user_input)
                st.markdown("### 💬 専門家からの回答:")
                st.write(response)
            except Exception as e:
                st.error(f"エラーが発生しました: {str(e)}")
elif submitted and not user_input:
    st.warning("質問を入力してください。")

st.markdown("---")

# ----------------------------
# 詳細ヘルプ
# ----------------------------
with st.expander("📚 詳しい使い方とヘルプ"):
    st.markdown("#### 🐱 猫の専門家に聞けること:")
    st.write("""
    - 猫の行動や習性について
    - 猫の健康管理（病気、予防接種など）
    - 猫の品種の特徴
    - 猫の飼育方法（環境、グッズなど）
    - 猫のしつけ方法
    - 猫の食事や栄養について
    """)
    
    st.markdown("#### 👶 赤ちゃんの専門家に聞けること:")
    st.write("""
    - 赤ちゃんの成長・発達
    - 育児の悩み全般
    - 離乳食の進め方
    - 睡眠に関するトラブル
    - 赤ちゃんの健康管理
    - 育児用品の選び方
    """)
    
    st.markdown("#### ⚠️ 注意事項:")
    st.write("""
    - このアプリはAIによる一般的なアドバイスを提供します
    - 深刻な健康問題については、必ず専門医に相談してください
    - 回答の内容について、個人の責任でご判断ください
    """)

st.markdown("---")
st.markdown("💡 **ヒント**: 専門家を切り替えて、異なる視点からのアドバイスを受けてみましょう！")
