import streamlit as st
import base64
from pathlib import Path

# 한글 폰트 설정
def load_korean_font():
    font_path = Path("fonts/NotoSansKR-Regular.ttf")
    with open(font_path, "rb") as f:
        font_data = base64.b64encode(f.read()).decode()
    st.markdown(f"""
        <style>
        @font-face {{
            font-family: 'NotoSansKR';
            src: url(data:application/octet-stream;base64,{font_data});
        }}
        * {{
            font-family: 'NotoSansKR', sans-serif !important;
        }}
        </style>
        """, unsafe_allow_html=True)

load_korean_font()

st.set_page_config(
    page_title="자기소개 페이지",
    page_icon="👋",
    layout="centered",
)

st.title("👋 안녕하세요, 저는 [이름]입니다")

st.header("간단 소개")
st.write(
    "여기는 나의 간단한 소개 페이지입니다.\n"
    "직업, 관심사, 기술 스택 등을 추가로 작성할 수 있어요."
)

st.subheader("기본 정보")
col1, col2 = st.columns(2)
with col1:
    st.write("- 이름: [이름]")
    st.write("- 직업: [직업]")
    st.write("- 지역: [지역]")
with col2:
    st.write("- 관심사: [관심사1], [관심사2]")
    st.write("- 사용하는 언어: [Python, JavaScript 등]")
    st.write("- 취미: [취미1], [취미2]")

st.subheader("연락처")
st.write("- 이메일: [your.email@example.com]")
st.write("- GitHub: [https://github.com/your-username]")

st.divider()
st.write("**세부 내용을 원하시면 편하게 수정해 주세요.**")
