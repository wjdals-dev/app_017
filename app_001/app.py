import streamlit as st

# 화면을 넓게 쓰지 않고 중앙으로 모으기 (wide 설정 제거)
st.set_page_config(page_title="모임 회비 관리 계산기")

# 제목과 설명을 가운데 정렬 (HTML 태그 사용)
st.markdown("<h1 style='text-align: center;'>모임 회비 관리 계산기</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.</p>", unsafe_allow_html=True)
st.write("") # 빈 줄 추가로 여백 만들기

# --- 상태 저장(Session State) 초기화 ---
if 'total_amount' not in st.session_state:
    st.session_state.total_amount = 100000
if 'people' not in st.session_state:
    st.session_state.people = 4
if 'tip_ratio' not in st.session_state:
    st.session_state.tip_ratio = 10
if 'per_person' not in st.session_state:
    st.session_state.per_person = 0
if 'total_with_tip' not in st.session_state:
    st.session_state.total_with_tip = 0

def clear_inputs():
    st.session_state.total_amount = 100000
    st.session_state.people = 4
    st.session_state.tip_ratio = 10
    st.session_state.per_person = 0
    st.session_state.total_with_tip = 0

# --- 화면 구성 (2단 레이아웃) ---
col1, col2 = st.columns(2)

with col1:
    # 두 번째 사진처럼 테두리(border) 박스 만들기
    with st.container(border=True):
        st.number_input("총 금액 (원)", step=1000, key='total_amount')
        st.number_input("인원 수 (명)", step=1, key='people')
        st.slider("팁/서비스 비율 (%)", 0, 20, key='tip_ratio')
        
        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            st.button("Clear", on_click=clear_inputs, use_container_width=True)
        with btn_col2:
            submit_btn = st.button("Submit", type="primary", use_container_width=True)

with col2:
    # 두 번째 사진처럼 테두리(border) 박스 만들기
    with st.container(border=True):
        # Submit 버튼이 눌렸을 때 계산 실행
        if submit_btn:
            if st.session_state.people > 0:
                st.session_state.total_with_tip = int(st.session_state.total_amount * (1 + st.session_state.tip_ratio / 100))
                st.session_state.per_person = int(st.session_state.total_with_tip / st.session_state.people)
        
        # 결과 출력
        st.text_input("1인당 금액 (원)", value=st.session_state.per_person, disabled=True)
        st.text_input("팁 포함 총 금액 (원)", value=st.session_state.total_with_tip, disabled=True)