
import streamlit as st

# =========================
# 기본 설정
# =========================
st.set_page_config(
    page_title="MEMORY FRAGMENTS",
    page_icon="✦",
    layout="centered"
)

# =========================
# 게임 데이터
# =========================
FRAGMENTS = [
    {
        "title": "FRAGMENT 01 : 첫 번째 기록",
        "subtitle": "기억의 시작",
        "content": """
        이곳에 첫 번째 기억의 내용을 적어.

        처음으로 발견한 기억의 파편.
        당시의 상황, 인물, 장소 등 원하는 설정을 넣으면 돼.
        """,
    },
    {
        "title": "FRAGMENT 02 : 두 번째 기록",
        "subtitle": "불완전한 기억",
        "content": """
        이곳에 두 번째 기억의 내용을 적어.

        첫 번째 기억과 연결되는 이야기나
        새로운 사실을 넣어도 좋겠지.
        """,
    },
    {
        "title": "FRAGMENT 03 : 세 번째 기록",
        "subtitle": "복원된 진실",
        "content": """
        이곳에 세 번째 기억의 내용을 적어.

        마지막 조각을 획득했을 때
        공개되는 중요한 설정을 넣을 수 있어.
        """,
    },
]

GAMES = [
    {
        "title": "기록 001 : 숫자의 규칙",
        "question": "2, 4, 8, 16, ?",
        "options": ["18", "24", "32", "30"],
        "answer": "32",
        "fragment": 0,
        "description": "수열의 규칙을 찾아 다음 숫자를 입력하라.",
    },
    {
        "title": "기록 002 : 거짓된 진술",
        "question": "다음 중 참인 진술은 무엇인가?",
        "options": [
            "모든 기억은 정확하다.",
            "기억은 언제나 변하지 않는다.",
            "기록은 기억과 다를 수 있다.",
            "기억은 존재하지 않는다.",
        ],
        "answer": "기록은 기억과 다를 수 있다.",
        "fragment": 1,
        "description": "제시된 진술 중 가장 타당한 것을 선택하라.",
    },
    {
        "title": "기록 003 : 마지막 선택",
        "question": "기록을 복원하기 위해 가장 먼저 필요한 것은?",
        "options": [
            "새로운 기록",
            "관찰",
            "추측",
            "망각",
        ],
        "answer": "관찰",
        "fragment": 2,
        "description": "기록의 복원 절차를 완료하라.",
    },
]

# =========================
# 세션 상태
# =========================
if "unlocked" not in st.session_state:
    st.session_state.unlocked = []

if "solved" not in st.session_state:
    st.session_state.solved = []

if "selected_game" not in st.session_state:
    st.session_state.selected_game = None

# =========================
# 스타일
# =========================
st.markdown("""
<style>
.stApp {
    background-color: #111116;
    color: #f2f2f2;
}

.block-container {
    max-width: 800px;
    padding-top: 3rem;
}

h1, h2, h3 {
    letter-spacing: 1px;
}

.fragment-card {
    padding: 20px;
    border: 1px solid #393943;
    border-radius: 12px;
    background: #1b1b23;
    margin-bottom: 12px;
}

.locked {
    color: #777780;
}

.unlocked {
    color: #e67ca0;
}

.small-text {
    font-size: 12px;
    color: #888891;
}
</style>
""", unsafe_allow_html=True)

# =========================
# 제목
# =========================
st.markdown(
    "<h1 style='text-align:center;'>MEMORY FRAGMENTS</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center; color:#e67ca0;'>"
    "ARCHIVE OF LOST MEMORIES"
    "</p>",
    unsafe_allow_html=True
)

st.divider()

# =========================
# 진행도
# =========================
total = len(FRAGMENTS)
obtained = len(st.session_state.unlocked)
progress = obtained / total

st.caption(f"MEMORY RESTORATION : {obtained} / {total}")
st.progress(progress)

st.divider()

# =========================
# 메뉴
# =========================
menu = st.radio(
    "SYSTEM MENU",
    ["메인", "미니게임", "기억의 파편"],
    horizontal=True,
    label_visibility="collapsed"
)

# =========================
# 메인 화면
# =========================
if menu == "메인":

    st.markdown("### SYSTEM MESSAGE")

    st.write(
        "손상된 기억 데이터가 발견되었습니다."
        " 복원 절차를 진행하시겠습니까?"
    )

    st.info(
        "각 미니게임을 완료하면 기억의 파편이 하나씩 복원됩니다."
    )

    st.markdown("#### RESTORATION STATUS")

    st.write(f"복원 완료 : {obtained} / {total}")

    if obtained == total:
        st.success("모든 기억 데이터가 복원되었습니다.")
    else:
        st.warning("일부 기억 데이터가 손상된 상태입니다.")

    st.markdown("#### 최근 기록")

    if st.session_state.solved:
        for game_index in st.session_state.solved:
            st.write(f"✓ {GAMES[game_index]['title']}")
    else:
        st.caption("아직 복원된 기록이 없습니다.")

# =========================
# 미니게임
# =========================
elif menu == "미니게임":

    st.markdown("### MEMORY TEST")

    for i, game in enumerate(GAMES):

        is_solved = i in st.session_state.solved

        with st.expander(
            f"{'✓' if is_solved else '▣'} {game['title']}"
        ):

            st.write(game["description"])
            st.markdown(f"**{game['question']}**")

            if is_solved:
                st.success("이미 완료된 기록입니다.")
                st.caption("해당 기억의 파편이 복원되었습니다.")

            elif game["fragment"] in st.session_state.unlocked:
                st.success("기억의 파편이 이미 해금되었습니다.")

            else:
                choice = st.radio(
                    "답을 선택하라.",
                    game["options"],
                    key=f"choice_{i}"
                )

                if st.button(
                    "답 제출",
                    key=f"submit_{i}"
                ):

                    if choice == game["answer"]:

                        st.session_state.solved.append(i)

                        st.session_state.unlocked.append(
                            game["fragment"]
                        )

                        st.success("정답입니다.")
                        st.toast(
                            "새로운 기억의 파편이 복원되었습니다!"
                        )

                        st.rerun()

                    else:
                        st.error("잘못된 응답입니다.")
                        st.caption(
                            "복원에 실패했습니다. 다시 시도하십시오."
                        )

# =========================
# 기억의 파편
# =========================
elif menu == "기억의 파편":

    st.markdown("### FRAGMENT ARCHIVE")

    st.caption(
        "복원된 기록만 열람할 수 있습니다."
    )

    for i, fragment in enumerate(FRAGMENTS):

        if i in st.session_state.unlocked:

            st.markdown(
                f"""
                <div class="fragment-card unlocked">
                    <b>✦ {fragment['title']}</b><br>
                    <span>{fragment['subtitle']}</span>
                </div>
                """,
                unsafe_allow_html=True
            )

            with st.expander("기록 열람"):

                st.markdown(fragment["content"])

        else:

            st.markdown(
                f"""
                <div class="fragment-card locked">
                    <b>▧ UNKNOWN DATA</b><br>
                    <span>기록 번호 : {i + 1}</span><br>
                    <span>STATUS : LOCKED</span>
                </div>
                """,
                unsafe_allow_html=True
            )

# =========================
# 하단
# =========================
st.divider()

st.markdown(
    "<p style='text-align:center; color:#666;'>"
    "MEMORY ARCHIVE SYSTEM ・ END OF RECORD"
    "</p>",
    unsafe_allow_html=True
)

