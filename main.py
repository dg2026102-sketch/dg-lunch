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

import streamlit as st

# ==========================================
# 1. 페이지 설정
# ==========================================
st.set_page_config(
    page_title="오늘 뭐 특식?",
    page_icon="🍱",
    layout="centered"
)

# ==========================================
# 2. 오늘의 급식 정보
# ==========================================
날짜 = "12월 3일(목)"
특식 = "꿀호떡"

# 메뉴 이름과 이미지 주소
메뉴 = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
}

# ==========================================
# 3. 디자인 CSS
# ==========================================
st.markdown("""
<style>

/* 전체 배경 */
.stApp {
    background-color: #FFF8FA;
}

/* 기본 여백 */
.block-container {
    max-width: 760px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* 제목 */
.main-title {
    text-align: center;
    font-size: 36px;
    font-weight: 900;
    color: #E75480;
    letter-spacing: -1px;
}

.sub-title {
    text-align: center;
    font-size: 16px;
    color: #A58A94;
    margin-top: 8px;
    margin-bottom: 25px;
}

/* 구분선 */
hr {
    border-color: #F5DCE5;
}

/* 특식 카드 */
.special-box {
    background: linear-gradient(135deg, #FFD9E6, #FFF0F5);
    padding: 28px 20px;
    border-radius: 24px;
    text-align: center;
    border: 1px solid #FFC5D8;
    box-shadow: 0 5px 18px rgba(231, 84, 128, 0.12);
    margin-bottom: 15px;
}

.special-badge {
    background: #FFFFFF;
    color: #E75480;
    display: inline-block;
    padding: 7px 17px;
    border-radius: 30px;
    font-size: 13px;
    font-weight: bold;
}

.special-name {
    color: #C43D70;
    font-size: 30px;
    font-weight: 900;
    margin: 15px 0 8px 0;
}

.special-desc {
    color: #A65B78;
    font-size: 14px;
}

/* 섹션 제목 */
.section-title {
    font-size: 22px;
    font-weight: 900;
    color: #6B4655;
    margin-top: 25px;
    margin-bottom: 15px;
}

/* 메뉴 카드 */
div[data-testid="stHorizontalBlock"] {
    align-items: center;
}

/* 버튼 */
div.stButton > button {
    border-radius: 15px;
    border: 1px solid #F4C6D5;
    background: white;
    color: #E75480;
    font-weight: bold;
    transition: 0.2s;
}

div.stButton > button:hover {
    background: #FFE8F0;
    color: #D6336C;
    border-color: #EFA4BD;
}

/* 이미지 */
div[data-testid="stImage"] img {
    border-radius: 15px;
}

/* 인기 메뉴 안내 */
.rank-box {
    background: white;
    padding: 15px;
    border-radius: 16px;
    border: 1px solid #F5DCE5;
    margin-bottom: 10px;
}

/* 하단 문구 */
.footer {
    text-align: center;
    color: #D77C9B;
    font-size: 14px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 4. 하트 수 초기화
# ==========================================
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        name: 0 for name in 메뉴
    }

# ==========================================
# 5. 앱 제목
# ==========================================
st.markdown(
    '<div class="main-title">🍱 오늘 뭐 특식?</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="sub-title">💗 {날짜} · 오늘의 점심 메뉴 💗</div>',
    unsafe_allow_html=True
)

# ==========================================
# 6. 오늘의 특식 카드
# ==========================================
st.markdown(
    f"""
    <div class="special-box">
        <div class="special-badge">⭐ TODAY'S SPECIAL ⭐</div>
        <div class="special-name">💗 {특식} 💗</div>
        <div class="special-desc">
            오늘 가장 기대되는 특별한 메뉴!
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# 특식 하트 버튼
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    if st.button(
        f"💗 특식 좋아요! {st.session_state.hearts[특식]}",
        key="special_heart",
        use_container_width=True
    ):
        st.session_state.hearts[특식] += 1
        st.rerun()

# ==========================================
# 7. 오늘의 메뉴 목록
# ==========================================
st.markdown(
    '<div class="section-title">🍚 오늘의 급식 메뉴</div>',
    unsafe_allow_html=True
)

st.caption("마음에 드는 메뉴에 하트를 눌러주세요!")

for i, (name, image_url) in enumerate(메뉴.items()):

    # 메뉴마다 카드처럼 보이도록 구성합니다.
    with st.container(border=True):

        col1, col2, col3 = st.columns([1.1, 3.2, 1.2])

        # 메뉴 사진
        with col1:
            st.image(image_url, width=75)

        # 메뉴 이름
        with col2:
            st.markdown("<div style='height:8px'></div>",
                        unsafe_allow_html=True)

            st.markdown(
                f"**{name}**"
            )

            if name == 특식:
                st.markdown(
                    "<span style='color:#E75480; font-size:12px; font-weight:bold;'>"
                    "⭐ 오늘의 특식</span>",
                    unsafe_allow_html=True
                )

        # 하트 버튼
        with col3:
            if st.button(
                f"💗 {st.session_state.hearts[name]}",
                key=f"heart_{i}",
                use_container_width=True
            ):
                st.session_state.hearts[name] += 1
                st.rerun()

# ==========================================
# 8. 인기 메뉴 순위
# ==========================================
st.markdown(
    '<div class="section-title">🏆 오늘의 인기 메뉴</div>',
    unsafe_allow_html=True
)

순위 = sorted(
    st.session_state.hearts.items(),
    key=lambda x: x[1],
    reverse=True
)

if max(st.session_state.hearts.values()) == 0:
    st.info("아직 하트가 없어요! 첫 번째 투표자가 되어 보세요 💗")

else:
    for i, (name, count) in enumerate(순위[:3]):

        if count > 0:

            if i == 0:
                st.success(f"🥇 1위  {name}  ·  💗 {count}개")

            elif i == 1:
                st.info(f"🥈 2위  {name}  ·  💗 {count}개")

            elif i == 2:
                st.markdown(
                    f"🥉 3위  **{name}**  ·  💗 {count}개"
                )

# ==========================================
# 9. 하단 마무리
# ==========================================
st.divider()

st.markdown(
    """
    <div class="footer">
        <div style="font-size:25px;">💕 🍓 💕</div>
        <b>오늘도 맛있는 급식 먹고 행복한 하루!</b>
        <br>
        <span style="font-size:12px;">
            내일의 급식도 기대해 주세요 :)
        </span>
    </div>
    """,
    unsafe_allow_html=True
)
