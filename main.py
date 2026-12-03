import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목 및 아이콘 설정)
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 앱 상단 제목 및 날짜 안내 표시
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("마음에 드는 반찬 옆의 하트 버튼을 눌러 응원해 주세요!")
st.divider()  # 화면 구분선 추가

# 3. 점심 메뉴 리스트 정의
menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 4. 하트(좋아요) 수를 저장할 공간(session_state) 초기화
# 스트림릿은 버튼을 누를 때마다 코드가 처음부터 다시 실행되므로,
# 숫자가 초기화되지 않도록 session_state라는 기억 공간에 저장해야 합니다.
if "likes" not in st.session_state:
    st.session_state.likes = {menu: 0 for menu in menu_list}

# 5. 각 메뉴를 한 줄씩 화면에 출력하고 하트 버튼 달기
for menu in menu_list:
    # 한 줄을 두 칸으로 나눕니다 (왼쪽 메뉴 이름 3 : 오른쪽 버튼 1 비율)
    col1, col2 = st.columns([3, 1])

    with col1:
        # 메뉴 이름을 글자로 크게 표시
        st.markdown(f"#### 🍽️ {menu}")

    with col2:
        # 현재 메뉴의 하트 개수 가져오기
        current_likes = st.session_state.likes[menu]

        # 하트 버튼 생성 (key 값은 각 버튼이 서로 다른 버튼임을 구분하기 위해 필수)
        if st.button(f"❤️ {current_likes}", key=f"btn_{menu}"):
            # 버튼을 누르면 해당 메뉴의 하트 수를 1 증가시킴
            st.session_state.likes[menu] += 1
            # 변경된 숫자가 버튼에 즉시 반영되도록 화면 새로고침
            st.rerun()

# 6. 하단 안내 문구 및 초기화 버튼
st.divider()
if st.button("🔄 하트 수 모두 초기화"):
    for menu in menu_list:
        st.session_state.likes[menu] = 0
    st.rerun()
