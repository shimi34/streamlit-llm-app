import os
from dotenv import load_dotenv
from openai import OpenAI
import streamlit as st

def get_advice(mode: str, question: str) -> str:
    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": f"あなたは{mode}です。安全なアドバイスを提供してください。"},
            {"role": "user", "content": question}
        ],
        temperature=0.5
    )
    return response.choices[0].message.content

load_dotenv()

st.title("AIアドバイザー")
st.write("##### 動作モード1: 健康に関する専門家AI")
st.write("健康に関する質問を入力し、「実行」ボタンを押すことでアドバイスを表示できます。")
st.write("##### 動作モード2: 節約に関する専門家AI")
st.write("節約に関する質問を入力し、「実行」ボタンを押すことでアドバイスを表示できます。")

selected_item = st.radio(
    "動作モードを選択してください。",
    ["健康に関する専門家AI", "節約に関する専門家AI"]
)

st.divider()
input_message = st.text_input(label=f"{selected_item}への質問を入力してください。")

if st.button("実行"):
    st.write("##### 回答")
    st.divider()
    if input_message:
        advice = get_advice(selected_item, input_message)
        st.write(advice)
    else:
        st.error("質問を入力してから「実行」ボタンを押してください。")


