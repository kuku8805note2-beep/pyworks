import streamlit as st

COMPUTER_TERMS = {
    "변수": "데이터를 저장하는 이름이 있는 메모리 공간",
    "cpu": "컴퓨터의 중앙처리장치",
    "함수": "특정 작업을 수행하는 코드",
    "ram": "주기억 메모리",
}


st.set_page_config(page_title="컴퓨터 용어사전", page_icon="📖", layout="centered")

st.title("컴퓨터 용어사전")
st.caption("검색할 컴퓨터 용어를 입력하세요.")

word = st.text_input("검색어", placeholder="예: 변수, CPU, RAM")

if word:
    normalized_word = word.strip().casefold()

    for term, definition in COMPUTER_TERMS.items():
        if term.casefold() == normalized_word:
            st.success(term)
            st.write(definition)
            break
    else:
        st.warning(f"'{word.strip()}'에 대한 설명을 찾을 수 없습니다.")

st.divider()
st.subheader("등록된 용어")

for term, definition in COMPUTER_TERMS.items():
    with st.expander(term):
        st.write(definition)
