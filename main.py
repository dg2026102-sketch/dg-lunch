import streamlit as st
st.title('강연우의 첫 웹앱!')
st.write('안녕하세요!🎉')

import streamlit as st

# =====================================
# 1. 페이지 기본 설정
# =====================================
st.set_page_config(
    page_title="오늘의 급식!",
    page_icon="💗",
    layout="centered"
)

# =====================================
# 2. 앱 제목과 소개
# =====================================
st.title("💗 오늘 급식, 심쿵 한입!")
st.subheader("🍚 12월 3일(목) 오늘의 점심")

st.markdown(
    "오늘 급식 메뉴 중 가장 좋아하는 음식은 무엇인가요?\n\n"
    "마음에 드는 메뉴에 하트를 눌러 인기 메뉴를 만들어 보세요! 💕"
)

st.divider()

# =====================================
# 3. 오늘의 급식 메뉴 목록
# =====================================
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# =====================================
# 4. 메뉴별 하트 수 초기화
# =====================================
# session_state를 이용하면 버튼을 눌러도
# 현재 접속한 사용자의 하트 수가 유지됩니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# =====================================
# 5. 메뉴별 하트 버튼 만들기
# =====================================
for i, menu in enumerate(menus):

    # 메뉴 이름과 하트 버튼을 한 줄에 배치합니다.
    col1, col2 = st.columns([4, 1])

    with col1:
        st.markdown(f"### 🍴 {menu}")

    with col2:
        # 버튼에 현재 하트 수를 표시합니다.
        if st.button(
            f"💗 {st.session_state.hearts[menu]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            # 버튼을 누르면 해당 메뉴의 하트가 1 증가합니다.
            st.session_state.hearts[menu] += 1

            # 변경된 하트 수를 화면에 바로 반영합니다.
            st.rerun()

    st.divider()

# =====================================
# 6. 가장 인기 있는 메뉴 확인
# =====================================
st.subheader("🏆 현재 인기 메뉴")

# 가장 많은 하트를 받은 메뉴를 찾습니다.
max_hearts = max(st.session_state.hearts.values())

if max_hearts == 0:
    st.info("아직 하트를 받은 메뉴가 없어요. 첫 번째 하트를 눌러 주세요! 💗")
else:
    # 공동 1위도 모두 표시합니다.
    winners = [
        menu for menu, count in st.session_state.hearts.items()
        if count == max_hearts
    ]

    for winner in winners:
        st.success(f"🥇 {winner} - 하트 {max_hearts}개!")

# =====================================
# 7. 마무리 문구
# =====================================
st.divider()

st.markdown(
    "<h3 style='text-align:center;'>"
    "맛있는 급식 먹고 행복한 하루 보내요! 💖"
    "</h3>",
    unsafe_allow_html=True
)
