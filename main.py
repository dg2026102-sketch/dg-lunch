import streamlit as st
st.title('강연우의 첫 웹앱!')
st.write('안녕하세요!🎉')


import streamlit as st

# ==========================================
# 1. 페이지 기본 설정
# ==========================================
st.set_page_config(
    page_title="오늘은 어떤 특식?",
    page_icon="🍱",
    layout="centered"
)

# ==========================================
# 2. 오늘의 급식 정보
# ==========================================
날짜 = "12월 3일(목)"

# 오늘의 특식 메뉴 두 가지
특식 = [
    "꿀호떡",
    "미트볼데리야끼볶음"
]

# 메뉴 이름과 사진 주소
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
# 3. 디자인 설정
# ==========================================
st.markdown("""
<style>

/* 전체 배경 */
.stApp {
    background-color: #FFF8FA;
}

/* 앱 전체 너비와 여백 */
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
    font-size: 15px;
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
    padding: 25px 20px;
    border-radius: 24px;
    text-align: center;
    border: 1px solid #FFC5D8;
    box-shadow: 0 5px 18px rgba(231, 84, 128, 0.13);
    margin-bottom: 15px;
}

/* 특식 배지 */
.special-badge {
    background: white;
    color: #E75480;
    display: inline-block;
    padding: 7px 18px;
    border-radius: 30px;
    font-size: 13px;
    font-weight: bold;
}

/* 특식 메뉴 이름 */
.special-name {
    color: #C43D70;
    font-size: 24px;
    font-weight: 900;
    margin: 13px 0;
}

/* 특식 설명 */
.special-desc {
    color: #A65B78;
    font-size: 14px;
    line-height: 1.8;
}

/* 섹션 제목 */
.section-title {
    font-size: 22px;
    font-weight: 900;
    color: #6B4655;
    margin-top: 25px;
    margin-bottom: 5px;
}

/* 메뉴 카드 */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #F6DFE7;
    border-radius: 18px;
    box-shadow: 0 3px 10px rgba(190, 120, 145, 0.06);
    padding: 5px;
    margin-bottom: 10px;
}

/* 메뉴 사진 */
div[data-testid="stImage"] img {
    border-radius: 14px;
    object-fit: cover;
}

/* 버튼 */
div.stButton > button {
    border-radius: 14px;
    border: 1px solid #F4C6D5;
    background-color: #FFF8FA;
    color: #E75480;
    font-weight: bold;
    transition: 0.2s;
}

div.stButton > button:hover {
    background-color: #FFE8F0;
    color: #D6336C;
    border-color: #EFA4BD;
}

/* 특식 표시 */
.special-label {
    color: #E75480;
    font-size: 12px;
    font-weight: bold;
}

/* 인기 메뉴 카드 */
.rank-card {
    background: white;
    padding: 14px 18px;
    border-radius: 15px;
    border: 1px solid #F5DCE5;
    margin-bottom: 9px;
    color: #704D5B;
    font-weight: bold;
}

/* 하단 문구 */
.footer {
    text-align: center;
    color: #D77C9B;
    font-size: 14px;
    padding: 20px 5px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 4. 하트 수 초기화
# ==========================================
# 각 메뉴의 하트 수를 0으로 설정합니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        name: 0 for name in 메뉴
    }

# ==========================================
# 5. 상단 제목
# ==========================================
st.markdown(
    '<div class="main-title">🍱 오늘은 어떤 특식?</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="sub-title">💗 {날짜} · 오늘의 점심 메뉴 💗</div>',
    unsafe_allow_html=True
)

st.divider()

# ==========================================
# 6. 오늘의 특식 소개
# ==========================================

# 첫 번째 특식: 꿀호떡
st.markdown("""
<div class="special-box">
    <div class="special-badge">⭐ 오늘의 특별한 메뉴 ⭐</div>
    <div class="special-name">💗 꿀호떡 💗</div>
    <div class="special-desc">
        🍯 달콤하고 따뜻한 꿀호떡!<br>
        오늘 급식에서 놓치면 아쉬운 메뉴!
    </div>
</div>
""", unsafe_allow_html=True)

# 두 번째 특식: 미트볼데리야끼볶음
st.markdown("""
<div class="special-box">
    <div class="special-badge">⭐ 오늘의 특별한 메뉴 ⭐</div>
    <div class="special-name">💗 미트볼데리야끼볶음 💗</div>
    <div class="special-desc">
        🍖 달콤짭짤한 데리야끼 소스와 미트볼!<br>
        오늘의 또 다른 기대 메뉴!
    </div>
</div>
""", unsafe_allow_html=True)

# 특식별 하트 버튼
col1, col2 = st.columns(2)

with col1:
    if st.button(
        f"💗 꿀호떡 {st.session_state.hearts['꿀호떡']}",
        key="special_heart_1",
        use_container_width=True
    ):
        st.session_state.hearts["꿀호떡"] += 1
        st.rerun()

with col2:
    if st.button(
        f"💗 미트볼 {st.session_state.hearts['미트볼데리야끼볶음']}",
        key="special_heart_2",
        use_container_width=True
    ):
        st.session_state.hearts["미트볼데리야끼볶음"] += 1
        st.rerun()

st.divider()

# ==========================================
# 7. 오늘의 급식 메뉴
# ==========================================
st.markdown(
    '<div class="section-title">🍚 오늘의 급식 메뉴</div>',
    unsafe_allow_html=True
)

st.caption("마음에 드는 메뉴에 하트를 눌러주세요! 💕")

# 메뉴를 하나씩 카드 형태로 보여줍니다.
for i, (name, image_url) in enumerate(메뉴.items()):

    with st.container(border=True):

        # 사진, 메뉴 이름, 하트 버튼을 가로로 배치합니다.
        col1, col2, col3 = st.columns([1.2, 3.5, 1.3])

        # 메뉴 사진
        with col1:
            st.image(image_url, width=75)

        # 메뉴 이름
        with col2:
            st.markdown(
                "<div style='height:8px;'></div>",
                unsafe_allow_html=True
            )

            st.markdown(f"**{name}**")

            # 특식 메뉴에는 별표를 표시합니다.
            if name in 특식:
                st.markdown(
                    '<div class="special-label">⭐ 오늘의 특식!</div>',
                    unsafe_allow_html=True
                )

        # 메뉴별 하트 버튼
        with col3:
            if st.button(
                f"💗 {st.session_state.hearts[name]}",
                key=f"heart_{i}",
                use_container_width=True
            ):
                st.session_state.hearts[name] += 1
                st.rerun()

# ==========================================
# 8. 오늘의 인기 메뉴 순위
# ==========================================
st.divider()

st.markdown(
    '<div class="section-title">🏆 오늘의 인기 메뉴</div>',
    unsafe_allow_html=True
)

st.caption("친구들이 가장 좋아하는 메뉴는 무엇일까요?")

# 하트가 많은 순서대로 정렬합니다.
순위 = sorted(
    st.session_state.hearts.items(),
    key=lambda x: x[1],
    reverse=True
)

if max(st.session_state.hearts.values()) == 0:

    st.info(
        "아직 하트가 없어요! 💗\n\n"
        "가장 좋아하는 메뉴에 첫 번째 하트를 눌러주세요!"
    )

else:

    # 하트를 받은 메뉴 중 상위 3개를 표시합니다.
    인기메뉴 = [
        (name, count)
        for name, count in 순위
        if count > 0
    ][:3]

    for i, (name, count) in enumerate(인기메뉴):

        if i == 0:
            아이콘 = "🥇"
            순위이름 = "1위"
        elif i == 1:
            아이콘 = "🥈"
            순위이름 = "2위"
        else:
            아이콘 = "🥉"
            순위이름 = "3위"

        st.markdown(
            f"""
            <div class="rank-card">
                {아이콘} {순위이름}
                &nbsp;&nbsp; {name}
                <span style="float:right; color:#E75480;">
                    💗 {count}개
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )

# ==========================================
# 9. 하단 마무리
# ==========================================
st.divider()

st.markdown(
    """
    <div class="footer">
        <div style="font-size:27px;">💕 🍓 💕</div>
        <br>
        <b>오늘도 맛있는 급식 먹고 행복한 하루!</b>
        <br><br>
        <span style="font-size:12px;">
            내일의 급식도 기대해 주세요 :)
        </span>
    </div>
    """,
    unsafe_allow_html=True
)



# ==========================================
# ❄️ 크고 선명하게 눈 내리기
# ==========================================
st.markdown("""
<style>
.snowflake {
    position: fixed;
    top: -50px;
    color: #FFFFFF;
    font-size: 25px;
    font-weight: bold;
    text-shadow:
        0 0 4px #79CFFF,
        0 0 8px #79CFFF,
        0 0 12px #FFFFFF;
    pointer-events: none;
    z-index: 999999;
    animation: snowfall linear infinite;
}

@keyframes snowfall {
    0% {
        transform: translateY(-50px) rotate(0deg);
        opacity: 1;
    }
    100% {
        transform: translateY(110vh) rotate(360deg);
        opacity: 0.9;
    }
}
</style>

<div class="snowflake" style="left:3%; animation-duration:6s;">❄</div>
<div class="snowflake" style="left:10%; animation-duration:9s;">❅</div>
<div class="snowflake" style="left:18%; animation-duration:7s;">❄</div>
<div class="snowflake" style="left:26%; animation-duration:11s;">❅</div>
<div class="snowflake" style="left:34%; animation-duration:8s;">❄</div>
<div class="snowflake" style="left:42%; animation-duration:10s;">❅</div>
<div class="snowflake" style="left:50%; animation-duration:6s;">❄</div>
<div class="snowflake" style="left:58%; animation-duration:9s;">❅</div>
<div class="snowflake" style="left:66%; animation-duration:7s;">❄</div>
<div class="snowflake" style="left:74%; animation-duration:11s;">❅</div>
<div class="snowflake" style="left:82%; animation-duration:8s;">❄</div>
<div class="snowflake" style="left:90%; animation-duration:10s;">❅</div>
<div class="snowflake" style="left:97%; animation-duration:7s;">❄</div>
</div>
""", unsafe_allow_html=True)
