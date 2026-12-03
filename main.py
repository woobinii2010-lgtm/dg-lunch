Python
import streamlit as st

st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("마음에 드는 반찬 옆의 하트 버튼을 눌러 응원해 주세요!")

menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

if "likes" not in st.session_state:
    st.session_state.likes = {menu: 0 for menu in menu_list}

# [추가] 현재 1등 메뉴 계산 및 표시
max_likes = max(st.session_state.likes.values())
if max_likes > 0:
    # 동점자도 모두 표시되도록 리스트로 추출
    top_menus = [
        m for m, count in st.session_state.likes.items() if count == max_likes
    ]
    st.success(f"🏆 현재 인기 1위: **{', '.join(top_menus)}** (❤️ {max_likes}표)")

st.divider()

for menu in menu_list:
    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown(f"#### 🍽️ {menu}")

    with col2:
        current_likes = st.session_state.likes[menu]
        # use_container_width=True를 넣으면 버튼 크기가 일정하게 맞춰집니다
        if st.button(
            f"❤️ {current_likes}", key=f"btn_{menu}", use_container_width=True
        ):
            st.session_state.likes[menu] += 1
            st.toast(f"'{menu}'에 하트를 눌렀어요!", icon="❤️")
            st.rerun()

st.divider()
if st.button("🔄 하트 수 모두 초기화"):
    for menu in menu_list:
        st.session_state.likes[menu] = 0
    st.rerun()
