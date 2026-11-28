
import streamlit as st

st.set_page_config(
    page_title="MEMORY / ARCHIVE",
    page_icon="✦",
    layout="wide"
)

# ==============================
# GAME DATA
# ==============================

FRAGMENTS = [
    {
        "title": "THE BEGINNING",
        "subtitle": "기록의 시작",
        "date": "RECORD 001",
        "content": "첫 번째 기억의 내용이 들어갈 자리.",
    },
    {
        "title": "THE FALSE MEMORY",
        "subtitle": "뒤틀린 기억",
        "date": "RECORD 002",
        "content": "두 번째 기억의 내용이 들어갈 자리.",
    },
    {
        "title": "THE LAST PIECE",
        "subtitle": "마지막 파편",
        "date": "RECORD 003",
        "content": "마지막 기억의 내용이 들어갈 자리.",
    }
]

GAMES = [
    {
        "name": "01 / NUMBER",
        "desc": "숫자의 규칙을 찾아 기록을 복원하라.",
        "question": "3, 6, 12, 24, ?",
        "options": ["36", "42", "48", "54"],
        "answer": "48",
    },
    {
        "name": "02 / OBSERVATION",
        "desc": "기록 속 모순을 찾아내라.",
        "question": "기록과 실제 기억이 다를 때, 무엇을 확인해야 하는가?",
        "options": [
            "기록을 무조건 믿는다",
            "다른 증거와 대조한다",
            "기록을 삭제한다",
            "아무것도 하지 않는다",
        ],
        "answer": "다른 증거와 대조한다",
    },
    {
        "name": "03 / PASSWORD",
        "desc": "마지막 데이터에 접근하라.",
        "question": "A=1, B=2, C=3일 때 CAB의 값은?",
        "options": ["312", "123", "321", "213"],
        "answer": "312",
    }
]

# ==============================
# STATE
# ==============================

if "unlocked" not in st.session_state:
    st.session_state.unlocked = []

if "solved" not in st.session_state:
    st.session_state.solved = []

if "page" not in st.session_state:
    st.session_state.page = "HOME"

# ==============================
# CSS
# ==============================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=IBM+Plex+Mono:wght@400;500;700&family=Noto+Sans+KR:wght@400;700;900&display=swap');

:root {
    --pink: #ff3d78;
    --black: #111111;
    --white: #f5f5f5;
    --yellow: #ffe84a;
    --gray: #888888;
}

.stApp {
    background:
        radial-gradient(circle at 80% 10%, #262028 0%, transparent 35%),
        #111111;
    color: var(--white);
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    display: none;
}

.block-container {
    max-width: 1250px;
    padding: 2rem 4rem 4rem 4rem;
}

html, body, [class*="css"] {
    font-family: 'Noto Sans KR', sans-serif;
}

h1, h2, h3, h4 {
    font-family: 'Black Han Sans', sans-serif !important;
}

div[data-testid="stButton"] button {
    border-radius: 0px;
    border: 1px solid #ffffff;
    background: #151515;
    color: white;
    transition: 0.15s;
    font-family: 'IBM Plex Mono', monospace;
    font-weight: 700;
    min-height: 45px;
}

div[data-testid="stButton"] button:hover {
    background: var(--pink);
    border-color: var(--pink);
    color: white;
    transform: translateY(-2px);
}

div[data-testid="stRadio"] > div {
    gap: 10px;
}

div[data-testid="stRadio"] label {
    border: 1px solid #333333;
    padding: 10px 15px;
    border-radius: 0px;
    background: #171717;
}

hr {
    border-color: #383838;
}

.pink {
    color: var(--pink);
}

.yellow {
    color: var(--yellow);
}

.mono {
    font-family: 'IBM Plex Mono', monospace;
}

.topbar {
    border-top: 4px solid var(--pink);
    border-bottom: 1px solid #404040;
    padding: 14px 0;
    display: flex;
    justify-content: space-between;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 12px;
    letter-spacing: 2px;
}

.hero {
    padding: 65px 0 50px 0;
    border-bottom: 1px solid #444444;
    position: relative;
}

.hero-label {
    color: var(--pink);
    font-family: 'IBM Plex Mono', monospace;
    letter-spacing: 4px;
    font-size: 12px;
}

.hero-title {
    font-family: 'Black Han Sans', sans-serif;
    font-size: clamp(55px, 8vw, 110px);
    line-height: 0.95;
    letter-spacing: -3px;
    margin-top: 25px;
}

.hero-title .accent {
    color: var(--pink);
}

.hero-sub {
    margin-top: 25px;
    color: #aaaaaa;
    font-size: 13px;
    letter-spacing: 1px;
}

.sticker {
    background: var(--yellow);
    color: black;
    display: inline-block;
    padding: 7px 12px;
    transform: rotate(-3deg);
    font-family: 'IBM Plex Mono', monospace;
    font-size: 11px;
    font-weight: 700;
}

.section-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 12px;
    color: var(--pink);
    letter-spacing: 3px;
    margin-bottom: 15px;
}

.panel {
    border: 1px solid #393939;
    background: #191919;
    padding: 25px;
    min-height: 160px;
}

.panel-title {
    font-size: 23px;
    font-weight: 900;
    margin-bottom: 12px;
}

.panel-caption {
    color: #999999;
    font-size: 13px;
}

.fragment {
    background: #191919;
    border: 1px solid #393939;
    padding: 25px;
    margin: 10px 0;
    min-height: 145px;
}

.fragment-open {
    border-left: 5px solid var(--pink);
}

.fragment-locked {
    background:
        repeating-linear-gradient(
            135deg,
            #161616,
            #161616 10px,
            #1d1d1d 10px,
            #1d1d1d 20px
        );
    border-left: 5px solid #555555;
}

.fragment-title {
    font-size: 24px;
    font-weight: 900;
}

.fragment-meta {
    color: #999999;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 11px;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

.footer {
    border-top: 1px solid #393939;
    margin-top: 50px;
    padding-top: 20px;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 10px;
    color: #666666;
    letter-spacing: 2px;
}

[data-testid="stProgress"] > div > div > div {
    background-color: var(--pink);
}

div[data-testid="stExpander"] {
    border-radius: 0;
    border: 1px solid #393939;
    background: #181818;
}

div[data-testid="stMetric"] {
    background: #191919;
    border: 1px solid #393939;
    padding: 15px;
}

</style>
""", unsafe_allow_html=True)

# ==============================
# HEADER
# ==============================

st.markdown("""
<div class="topbar">
    <span>✦ MEMORY / ARCHIVE</span>
    <span>DATA SYSTEM — 001</span>
    <span>UNOFFICIAL DATABASE</span>
</div>
""", unsafe_allow_html=True)

# ==============================
# NAVIGATION
# ==============================

nav1, nav2, nav3, nav4 = st.columns([1, 1, 1, 1])

with nav1:
    if st.button("HOME", use_container_width=True):
        st.session_state.page = "HOME"

with nav2:
    if st.button("FRAGMENTS", use_container_width=True):
        st.session_state.page = "FRAGMENTS"

with nav3:
    if st.button("MEMORY TEST", use_container_width=True):
        st.session_state.page = "GAME"

with nav4:
    if st.button("ABOUT", use_container_width=True):
        st.session_state.page = "ABOUT"

# ==============================
# HOME
# ==============================

if st.session_state.page == "HOME":

    st.markdown("""
    <div class="hero">
        <div class="hero-label">ARCHIVE PROJECT / MEMORY RECOVERY</div>
        <div class="hero-title">
            MEMORY<br>
            <span class="accent">FRAGMENTS.</span>
        </div>
        <div class="hero-sub">
            잃어버린 기억을 수집하고, 손상된 기록을 복원하라.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns([1.1, 1, 1])

    with c1:
        st.markdown("""
        <div class="panel">
            <div class="section-label">SYSTEM STATUS</div>
            <div class="panel-title">RECOVERY</div>
            <div class="panel-caption">MEMORY DATA RESTORATION</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="panel">
            <div class="section-label">ARCHIVE ID</div>
            <div class="panel-title">001 — 003</div>
            <div class="panel-caption">TOTAL MEMORY RECORDS</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="panel">
            <div class="section-label">ACCESS</div>
            <div class="panel-title">RESTRICTED</div>
            <div class="panel-caption">UNLOCK THROUGH PLAY</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">01 / RESTORATION PROGRESS</div>',
        unsafe_allow_html=True
    )

    count = len(st.session_state.unlocked)
    progress = count / len(FRAGMENTS)

    st.progress(progress)

    st.markdown(
        f'<span class="mono pink">{count:02d}</span>'
        f' / <span class="mono">03 FRAGMENTS RECOVERED</span>',
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    a, b = st.columns([1, 1])

    with a:
        st.markdown("""
        <div class="sticker">YOUR MEMORIES ARE NOT COMPLETE.</div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div style="text-align:right; color:#777; font-family:IBM Plex Mono;">
        PRESS TO BEGIN / ↓
        </div>
        """, unsafe_allow_html=True)

    if st.button("BEGIN RESTORATION  →", use_container_width=True):
        st.session_state.page = "GAME"
        st.rerun()

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">02 / ARCHIVE PREVIEW</div>',
        unsafe_allow_html=True
    )

    cols = st.columns(3)

    for i, fragment in enumerate(FRAGMENTS):

        with cols[i]:

            if i in st.session_state.unlocked:
                status = "RECOVERED"
                color = "#ff3d78"
                title = fragment["title"]
            else:
                status = "LOCKED"
                color = "#777777"
                title = "UNKNOWN DATA"

            st.markdown(f"""
            <div class="fragment">
                <div class="fragment-meta">{fragment["date"]}</div>
                <div class="fragment-title">{title}</div>
                <br>
                <span style="color:{color}; font-family:IBM Plex Mono;">
                ● {status}
                </span>
            </div>
            """, unsafe_allow_html=True)

# ==============================
# FRAGMENTS
# ==============================

elif st.session_state.page == "FRAGMENTS":

    st.markdown("""
    <div class="hero">
        <div class="hero-label">DATABASE / ACCESS RECORD</div>
        <div class="hero-title">MEMORY<br><span class="accent">ARCHIVE.</span></div>
        <div class="hero-sub">수집된 기억의 파편을 열람합니다.</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    for i, fragment in enumerate(FRAGMENTS):

        if i in st.session_state.unlocked:

            st.markdown(f"""
            <div class="fragment fragment-open">
                <div class="fragment-meta">{fragment["date"]} / RECOVERED</div>
                <div class="fragment-title">{fragment["title"]}</div>
                <div style="color:#ff3d78; margin-top:8px;">
                ✦ {fragment["subtitle"]}
                </div>
            </div>
            """, unsafe_allow_html=True)

            with st.expander("OPEN MEMORY DATA"):

                st.markdown(f"### {fragment['subtitle']}")
                st.write(fragment["content"])

        else:

            st.markdown(f"""
            <div class="fragment fragment-locked">
                <div class="fragment-meta">{fragment["date"]} / RESTRICTED</div>
                <div class="fragment-title">UNKNOWN DATA</div>
                <div style="color:#777; margin-top:8px;">
                ▧ MEMORY CONTENT SEALED
                </div>
            </div>
            """, unsafe_allow_html=True)

# ==============================
# GAME
# ==============================

elif st.session_state.page == "GAME":

    st.markdown("""
    <div class="hero">
        <div class="hero-label">TEST / RESTORATION PROTOCOL</div>
        <div class="hero-title">MEMORY<br><span class="accent">TEST.</span></div>
        <div class="hero-sub">기록 복원 테스트를 완료하면 기억의 파편이 해금됩니다.</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    for i, game in enumerate(GAMES):

        st.markdown(
            f'<div class="section-label">{game["name"]}</div>',
            unsafe_allow_html=True
        )

        st.markdown(f"**{game['desc']}**")

        if i in st.session_state.solved:

            st.success("RESTORATION COMPLETE / 이미 복원된 기록입니다.")

        else:

            with st.container(border=True):

                st.markdown(f"### {game['question']}")

                choice = st.radio(
                    "응답을 선택하십시오.",
                    game["options"],
                    key=f"game_choice_{i}",
                    label_visibility="collapsed"
                )

                if st.button("SUBMIT ANSWER", key=f"game_submit_{i}"):

                    if choice == game["answer"]:

                        st.session_state.solved.append(i)

                        if i not in st.session_state.unlocked:
                            st.session_state.unlocked.append(i)

                        st.toast("MEMORY FRAGMENT RECOVERED")

                        st.rerun()

                    else:

                        st.error("ERROR : INCORRECT RESPONSE")
                        st.caption("복원 실패. 다시 시도하십시오.")

        st.markdown("<br>", unsafe_allow_html=True)

# ==============================
# ABOUT
# ==============================

elif st.session_state.page == "ABOUT":

    st.markdown("""
    <div class="hero">
        <div class="hero-label">SYSTEM INFORMATION</div>
        <div class="hero-title">ABOUT<br><span class="accent">THIS DATA.</span></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    ### MEMORY / ARCHIVE

    이곳은 기억의 파편을 수집하고 복원하기 위한 개인 기록 시스템입니다.

    손상된 데이터는 복원 테스트를 통해 해금됩니다.
    아직 복원되지 않은 기록은 접근할 수 없습니다.

    ---

    **SYSTEM RULES**

    - 기록은 테스트를 완료해야 열람할 수 있습니다.
    - 복원된 데이터는 현재 세션에서 확인할 수 있습니다.
    - 일부 기록은 아직 손상되어 있습니다.
    """)

    st.warning("UNAUTHORIZED ACCESS IS PROHIBITED.")

# ==============================
# FOOTER
# ==============================

st.markdown("""
<div class="footer">
    MEMORY / ARCHIVE &nbsp;·&nbsp; DATA RECOVERY PROJECT<br><br>
    SYSTEM VERSION 1.0 &nbsp; / &nbsp; END OF TRANSMISSION
</div>
""", unsafe_allow_html=True)
