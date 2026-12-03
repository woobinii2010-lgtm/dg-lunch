Python
import streamlit as st

# 1. 웹 페이지 기본 설정 (가장 위에서 한 번만 실행되어야 합니다)
# page_title: 브라우저 탭에 표시될 제목, page_icon: 탭 옆에 표시될 아이콘
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 앱 상단 제목 및 날짜 안내 표시
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("마음에 드는 반찬 옆의 하트 버튼을 눌러 응원해 주세요!")
st.divider()  # 화면을 깔끔하게 나누는 가로선 추가

# 3. 점심 메뉴 목록(리스트) 정의
menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 4. 하트(좋아요) 개수를 기억할 저장 공간(session_state) 초기화
# 스트림릿은 버튼을 누를 때마다 코드가 처음부터 다시 실행되므로,
# 숫자가 0으로 돌아가지 않게 'session_state'라는 기억 공간에 저장해야 합니다.
if "likes" not in st.session_state:
    # 처음 앱을 열었을 때만 모든 메뉴의 하트 수를 0으로 세팅합니다.
    st.session_state.likes = {menu: 0 for menu in menu_list}

# 5. 메뉴를 한 줄씩 화면에 보여주고 하트 버튼 달기
for menu in menu_list:
    # 한 줄을 두 칸으로 나눕니다 (왼쪽 메뉴 이름 3 : 오른쪽 버튼 1 비율)
    col1, col2 = st.columns([3, 1])

    with col1:
        # 메뉴 이름을 글자로 크게 한 줄씩 표시
        st.markdown(f"#### 🍽️ {menu}")

    with col2:
        # 현재 메뉴에 쌓인 하트 개수 가져오기
        current_likes = st.session_state.likes[menu]

        # 하트 버튼 생성
        # key: 스트림릿이 각 메뉴의 버튼을 서로 다른 버튼으로 구분하기 위한 고유 이름입니다.
        if st.button(
            f"❤️ {current_likes}", key=f"btn_{menu}", use_container_width=True
        ):
            # 버튼을 누르면 해당 메뉴의 하트 수를 1 증가시킴
            st.session_state.likes[menu] += 1
            # 올라간 숫자가 버튼에 즉시 보이도록 화면을 새로고침
            st.rerun()

# 6. 하단 구분선 및 초기화 버튼
st.divider()
if st.button("🔄 하트 수 모두 초기화"):
    for menu in menu_list:
        st.session_state.likes[menu] = 0
    st.rerun()
