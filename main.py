Python
import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 앱 상단 제목 및 날짜 안내 표시
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write(
    "좋아하는 반찬에는 **❤️ 빨간 하트**, 아쉬운 반찬에는 **🖤 검정 하트**를 눌러주세요!"
)
st.divider()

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

# 4. 좋아요(likes)와 싫어요(dislikes) 수를 저장할 공간 초기화
if "likes" not in st.session_state:
    st.session_state.likes = {menu: 0 for menu in menu_list}

if "dislikes" not in st.session_state:
    st.session_state.dislikes = {menu: 0 for menu in menu_list}

# 5. 각 메뉴를 한 줄씩 화면에 출력하고 버튼 2개 달기
for menu in menu_list:
    # 한 줄을 세 칸으로 나눕니다 (메뉴 이름 3 : 좋아요 1 : 싫어요 1 비율)
    col1, col2, col3 = st.columns([3, 1, 1])

    with col1:
        st.markdown(f"#### 🍽️ {menu}")

    with col2:
        current_likes = st.session_state.likes[menu]
        # 빨간 하트 (좋아요) 버튼
        if st.button(
            f"❤️ {current_likes}",
            key=f"like_{menu}",
            use_container_width=True,
        ):
            st.session_state.likes[menu] += 1
            st.rerun()

    with col3:
        current_dislikes = st.session_state.dislikes[menu]
        # 검정 하트 (싫어요) 버튼 - 💙(파란 하트)나 💜(보라 하트)로 바꿔도 좋습니다!
        if st.button(
            f"🖤 {current_dislikes}",
            key=f"dislike_{menu}",
            use_container_width=True,
        ):
            st.session_state.dislikes[menu] += 1
            st.rerun()

# 6. 하단 초기화 버튼
st.divider()
if st.button("🔄 모든 하트 수 초기화"):
    for menu in menu_list:
        st.session_state.likes[menu] = 0
        st.session_state.dislikes[menu] = 0
    st.rerun()
