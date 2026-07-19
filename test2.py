import streamlit as st

st.title("간단한 스트림릿 앱")
st.write("이 코드는 GitHub에 업로드되어 Streamlit으로 배포하기 위한 기본 템플릿입니다.")

name = st.text_input("이름을 입력해 보세요:")
if name:
    st.success(f"환영합니다, {name}님!")