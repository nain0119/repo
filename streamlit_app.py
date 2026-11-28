import base64
import json
import mimetypes
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

# =========================================
# 여기에 app.py와 같은 폴더에 넣은 이미지 파일 이름을 적으세요!
# 예: PORTRAIT_IMAGE = "yuuki.png"
# =========================================
PORTRAIT_IMAGE = ""

BASE_DIR = Path(__file__).resolve().parent


def get_portrait_src(src: str):
    src = (src or "").strip()
    if not src:
        return "", ""
    if src.startswith(("http://", "https://", "data:")):
        return src, ""

    candidates = [BASE_DIR / src, Path(src)]
    target = next((p for p in candidates if p.is_file()), None)

    img_exts = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".jfif", ".bmp"}
    files = [f for f in BASE_DIR.iterdir() if f.is_file() and f.suffix.lower() in img_exts]

    if target is None:
        wanted_name = Path(src).name.lower()
        wanted_stem = Path(src).stem.lower()
        target = next((f for f in files if f.name.lower() == wanted_name), None)
        if target is None:
            target = next((f for f in files if f.stem.lower() == wanted_stem), None)

    if target is not None:
        mime = mimetypes.guess_type(str(target))[0]
        if not mime:
            mime = "image/jpeg" if target.suffix.lower() == ".jfif" else "image/png"
        b64 = base64.b64encode(target.read_bytes()).decode("ascii")
        return f"data:{mime};base64,{b64}", ""

    found_names = [f.name for f in files]
    return "", f"이미지 '{src}'를 찾지 못했습니다. | 현재 app.py 폴더: {BASE_DIR} | 폴더 내 이미지 파일: {found_names}"


st.set_page_config(
    page_title="YUUKI // e-HANDBOOK",
    page_icon="🎩",
    layout="wide"
)

st.markdown("""
<style>
#MainMenu, footer, header {visibility:hidden;}
.stApp {background:#09090c;}
.block-container {padding:0 !important;max-width:100% !important;}
</style>
""", unsafe_allow_html=True)

portrait_src, portrait_err = get_portrait_src(PORTRAIT_IMAGE)
if portrait_err:
    st.warning(portrait_err)

game_html_template = r"""
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=Noto+Sans+KR:wght@400;700;900&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}
:root{
 --pink:#ff007a;
 --cyan:#00f0ff;
 --yellow:#ffe600;
 --dark:#09090c;
 --panel:#14131a;
 --white:#f5f5f7;
}
body{
 margin:0;
 background:
  radial-gradient(rgba(255,0,122,0.08) 1px, transparent 1px),
  linear-gradient(135deg,#09090c 0%,#121018 100%);
 background-size:18px 18px, 100% 100%;
 color:var(--white);
 font-family:'Noto Sans KR','Malgun Gothic',sans-serif;
 overflow-x:hidden;
}

.hazard-bar{
 height:10px;
 width:100%;
 background:repeating-linear-gradient(
  -45deg,
  var(--pink),
  var(--pink) 12px,
  #111 12px,
  #111 24px
 );
 box-shadow:0 0 15px rgba(255,0,122,0.45);
}

#app{max-width:1040px;margin:auto;padding:22px 20px 40px}

header{
 position:relative;
 background:linear-gradient(90deg, rgba(255,0,122,0.16), rgba(0,240,255,0.05) 65%, transparent);
 border-left:8px solid var(--pink);
 border-bottom:2px solid #2e2a38;
 padding:18px 22px;
 margin-bottom:24px;
 clip-path:polygon(0 0, 100% 0, calc(100% - 18px) 100%, 0 100%);
}
.top-meta{
 display:flex;justify-content:space-between;align-items:center;
 font-size:11px;letter-spacing:2px;color:var(--cyan);margin-bottom:6px;
}
.rec-dot{
 display:inline-block;width:8px;height:8px;border-radius:50%;
 background:var(--pink);margin-right:6px;
 animation:blink 1.1s infinite;
}
@keyframes blink{0%,100%{opacity:1}50%{opacity:.2}}

.logo{
 font-family:'Black Han Sans','Noto Sans KR',sans-serif;
 font-size:36px;letter-spacing:2px;line-height:1.1;
 text-shadow:3px 3px 0 #000, -1px -1px 0 var(--pink);
}
.sub{
 color:var(--pink);font-size:12px;font-weight:900;
 letter-spacing:4px;margin-top:4px;
}
nav{display:flex;gap:10px;margin-top:18px;flex-wrap:wrap}

button{
 background:#211e2b;
 border:2px solid #484258;
 color:var(--white);
 padding:11px 18px;
 font-weight:900;
 font-size:13px;
 letter-spacing:1px;
 cursor:pointer;
 transition:.15s;
 clip-path:polygon(8px 0, 100% 0, calc(100% - 8px) 100%, 0 100%);
}
button:hover{
 background:var(--pink);
 color:#09090c;
 border-color:var(--pink);
 transform:translate(-2px,-2px);
 box-shadow:4px 4px 0 var(--cyan);
}
button:disabled{opacity:.35;cursor:not-allowed;transform:none;box-shadow:none}

.bigbtn{
 background:var(--pink);
 color:#09090c;
 border-color:var(--pink);
 margin:6px 4px;
 font-size:14px;
}
.bigbtn:hover{
 background:var(--cyan);
 border-color:var(--cyan);
 color:#09090c;
 box-shadow:4px 4px 0 var(--pink);
}

.panel{
 background:var(--panel);
 border:1px solid #322d3f;
 border-left:5px solid var(--pink);
 padding:24px;
 margin:16px 0;
 position:relative;
 clip-path:polygon(0 0, calc(100% - 16px) 0, 100% 16px, 100% 100%, 0 100%);
 box-shadow:0 10px 30px rgba(0,0,0,0.45);
}

h1,h2,h3{margin-top:0}
h1{
 font-family:'Black Han Sans','Noto Sans KR',sans-serif;
 font-size:28px;font-weight:400;letter-spacing:1px;
}
.pink{color:var(--pink)}
.cyan{color:var(--cyan)}
.yellow{color:var(--yellow)}
.muted{color:#9d98aa;font-size:13.5px;line-height:1.7}

.badge{
 display:inline-block;
 background:var(--pink);
 color:#09090c;
 font-weight:900;
 font-size:11px;
 padding:3px 10px;
 letter-spacing:2px;
 margin-bottom:8px;
 transform:skewX(-12deg);
}
.badge.cyan-bg{background:var(--cyan)}

/* =========================================
   전자학생수첩 통신부 (e-HANDBOOK REPORT CARD)
========================================= */
.eh-shell{
 background:linear-gradient(160deg,#1a1822,#0d0c12);
 border:3px solid #4b445e;
 border-radius:12px;
 overflow:hidden;
 margin:16px 0;
 box-shadow:0 14px 36px rgba(0,0,0,0.6), inset 0 0 24px rgba(0,240,255,0.06);
}
.eh-topbar{
 background:linear-gradient(90deg,#241f30,#171420);
 border-bottom:3px solid var(--pink);
 padding:10px 18px;
 display:flex;
 justify-content:space-between;
 align-items:center;
 font-size:11px;
 font-weight:900;
 letter-spacing:2px;
}
.eh-topbar-left{display:flex;align-items:center;gap:10px;color:var(--cyan)}
.eh-topbar-right{display:flex;align-items:center;gap:12px;color:#b8b2c6}
.eh-battery{
 display:inline-flex;align-items:center;gap:2px;
 border:1.5px solid #8c85a0;padding:2px 3px;border-radius:2px;
}
.eh-bat-cell{width:5px;height:8px;background:var(--cyan)}

.eh-body{
 display:grid;
 grid-template-columns:230px 1fr;
 gap:24px;
 padding:22px;
 background:
  repeating-linear-gradient(0deg, rgba(255,255,255,0.015) 0px, rgba(255,255,255,0.015) 1px, transparent 1px, transparent 4px);
}
@media(max-width:740px){
 .eh-body{grid-template-columns:1fr}
}

.eh-left{
 display:flex;
 flex-direction:column;
 align-items:center;
 gap:12px;
}
.eh-portrait{
 width:100%;
 max-width:220px;
 height:235px;
 background:#120f1a;
 border:2px solid var(--cyan);
 position:relative;
 overflow:hidden;
 clip-path:polygon(0 0, calc(100% - 14px) 0, 100% 14px, 100% 100%, 14px 100%, 0 calc(100% - 14px));
 box-shadow:0 0 18px rgba(0,240,255,0.12);
}
.eh-portrait img{
 width:100%;height:100%;object-fit:cover;object-position:top center;display:block;
}
.eh-portrait-tag{
 position:absolute;top:8px;left:8px;z-index:2;
 background:var(--pink);color:#09090c;
 font-size:10px;font-weight:900;padding:2px 7px;letter-spacing:1px;
}

.eh-shards-box{
 width:100%;max-width:220px;
 background:#171420;
 border:1px solid #39324a;
 padding:10px 12px;
 text-align:center;
}
.eh-shards-lbl{
 font-size:10px;font-weight:900;letter-spacing:2px;color:#8d879e;margin-bottom:6px;
}
.eh-shards{
 display:flex;justify-content:center;gap:8px;
}
.eh-shard{
 font-size:20px;
 color:#352f45;
 transition:.25s;
 user-select:none;
}
.eh-shard.active{
 color:var(--cyan);
 text-shadow:0 0 10px var(--cyan), 0 0 18px var(--pink);
 transform:scale(1.12);
}

.eh-right{display:flex;flex-direction:column;justify-content:space-between;gap:14px}
.eh-nameplate{
 background:linear-gradient(90deg, rgba(255,0,122,0.25), rgba(255,0,122,0.04));
 border-left:6px solid var(--pink);
 padding:12px 16px;
 clip-path:polygon(0 0, 100% 0, calc(100% - 16px) 100%, 0 100%);
 display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:8px;
}
.eh-name-main{
 font-family:'Black Han Sans','Noto Sans KR',sans-serif;
 font-size:30px;letter-spacing:2px;line-height:1;
}
.eh-name-sub{
 font-size:12px;font-weight:900;letter-spacing:2px;color:var(--cyan);
}

.eh-table{
 border-top:2px solid #3b344d;
 border-bottom:2px solid #3b344d;
}
.eh-row{
 display:grid;
 grid-template-columns:165px 1fr;
 border-bottom:1px solid #282336;
 align-items:center;
}
.eh-row:last-child{border-bottom:none}
@media(max-width:520px){
 .eh-row{grid-template-columns:125px 1fr}
}
.eh-lbl{
 background:#201b2c;
 color:#b9b2ca;
 font-size:11px;
 font-weight:900;
 letter-spacing:1.2px;
 padding:13px 14px;
 border-right:2px solid var(--pink);
}
.eh-val{
 padding:12px 16px;
 font-size:14.5px;
 font-weight:700;
}

.eh-actions{
 display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;
}
.eh-note{
 font-size:12px;color:#8c869c;line-height:1.5;
}

.grid{
 display:grid;
 grid-template-columns:repeat(auto-fit,minmax(250px,1fr));
 gap:14px;
}
.gamecard{
 background:linear-gradient(155deg,#251727,#15131d);
 border:2px solid #522d4d;
 padding:18px;
 cursor:pointer;
 min-height:168px;
 position:relative;
 transition:.18s;
 clip-path:polygon(0 0, calc(100% - 14px) 0, 100% 14px, 100% 100%, 14px 100%, 0 calc(100% - 14px));
}
.gamecard:hover{
 border-color:var(--cyan);
 transform:translateY(-4px);
 box-shadow:0 6px 0 var(--pink);
}
.cardnum{font-size:11px;font-weight:900;color:var(--cyan);letter-spacing:2px}
.cardtitle{font-size:20px;font-weight:900;margin:10px 0 8px}
.carddesc{font-size:13px;color:#b8b2c6;line-height:1.55}
.restored-tag{
 position:absolute;top:12px;right:14px;
 font-size:10px;font-weight:900;
 background:var(--yellow);color:#09090c;
 padding:2px 7px;transform:skewX(-10deg);
}

#gamebox{
 background:#0e0d12;
 border:2px solid var(--pink);
 min-height:320px;
 padding:20px;
 text-align:center;
 margin:16px 0;
 position:relative;
 box-shadow:inset 0 0 28px rgba(255,0,122,0.14);
}
canvas{
 background:#09090c;
 border:2px solid #3c364b;
 max-width:100%;
 touch-action:none;
 display:block;
 margin:10px auto;
}

.result-banner{
 background:repeating-linear-gradient(-45deg,#1d0d17,#1d0d17 10px,#281020 10px,#281020 20px);
 border:2px solid var(--yellow);
 padding:18px;
 margin:14px 0;
 text-align:center;
 animation:popIn .3s cubic-bezier(.2,1.4,.4,1);
}
@keyframes popIn{
 0%{transform:scale(0.85) skewX(-6deg);opacity:0}
 100%{transform:scale(1) skewX(0);opacity:1}
}
.ronpa-title{
 font-family:'Black Han Sans','Noto Sans KR',sans-serif;
 font-size:28px;color:var(--yellow);
 text-shadow:2px 2px 0 var(--pink);
 letter-spacing:2px;
}

.tarot-grid{
 display:grid;
 grid-template-columns:repeat(4,minmax(72px,105px));
 justify-content:center;
 gap:12px;
 margin:16px auto;
}
.tarot-card{
 height:122px;
 background:
  repeating-linear-gradient(45deg, rgba(255,0,122,0.14) 0px, rgba(255,0,122,0.14) 4px, transparent 4px, transparent 10px),
  linear-gradient(155deg,#25192e,#14111c);
 border:2px solid #6b3860;
 display:flex;flex-direction:column;justify-content:center;align-items:center;
 font-size:28px;cursor:pointer;user-select:none;
 transition:.18s;
 clip-path:polygon(10px 0,100% 0,100% calc(100% - 10px),calc(100% - 10px) 100%,0 100%,0 10px);
}
.tarot-card:hover{border-color:var(--cyan);transform:translateY(-3px)}
.tarot-card.open{
 background:linear-gradient(155deg,#ff007a,#b80058);
 color:#fff;border-color:var(--yellow);
 box-shadow:0 0 15px rgba(255,0,122,0.5);
}
.tarot-card.matched{
 background:linear-gradient(155deg,#122932,#0e1b22);
 color:var(--cyan);border-color:var(--cyan);
 box-shadow:0 0 12px rgba(0,240,255,0.35);
}
.tarot-sub{font-size:10px;font-weight:900;letter-spacing:1px;margin-top:4px;opacity:.85}

.fragments{
 display:grid;
 grid-template-columns:repeat(auto-fit,minmax(260px,1fr));
 gap:12px;
}
.fragment{
 padding:20px;
 border:1px solid #353042;
 background:#1a1822;
 min-height:185px;
 position:relative;
 clip-path:polygon(0 0, calc(100% - 12px) 0, 100% 12px, 100% 100%, 0 100%);
}
.fragment.unlocked{
 border:2px solid var(--pink);
 background:linear-gradient(160deg,#231826,#17151f);
}
.frag-icon{font-size:24px;margin-bottom:8px}
.fragment h3{font-size:16px;margin-bottom:10px;letter-spacing:0.5px}

.complete-box{
 background:linear-gradient(120deg, rgba(16,14,24,0.96), rgba(38,14,30,0.9));
 border:2px solid var(--cyan);
 padding:22px 24px;
 margin-bottom:16px;
 box-shadow:0 0 24px rgba(0,240,255,0.16);
}

footer{
 color:#676178;text-align:center;padding:26px;font-size:11px;
 letter-spacing:2px;border-top:1px solid #262230;margin-top:30px;
}
</style>
</head>
<body>
<div class="hazard-bar"></div>
<div id="app">
<header>
 <div class="top-meta">
  <span><span class="rec-dot"></span>e-HANDBOOK // SUBJECT : YUUKI</span>
  <span id="header-progress">KOTODAMA : 0 / 6</span>
 </div>
 <div class="logo">YUUKI'S <span class="pink">KOTODAMA</span></div>
 <div class="sub">ULTIMATE MAGICIAN // RECORD ARCHIVE SYSTEM</div>
 <nav>
  <button onclick="home()">REPORT CARD</button>
  <button onclick="selectGames()">MAGIC SHOW SELECT</button>
  <button onclick="archive()">KOTODAMA ARCHIVE</button>
 </nav>
</header>
<div id="screen"></div>
<footer>HOPE'S PEAK // e-HANDBOOK SYSTEM // ARCHIVE NO. 01-06</footer>
</div>
<div class="hazard-bar"></div>

<script>
// =========================================
// 유우키의 6개 코토다마 (건조 · 현학적 기록 문체)
// =========================================

const FRAGMENTS=[
 {
  title:"시선의 편향 : 페르소나",
  gameTitle:"그랜드 일루전 : 공중 부양",
  tag:"ACT 01 // LEVITATION",
  desc:"여성을 향한 과잉된 환대와 동성(同性)에 대한 철저한 무시는 도덕적 기호가 아닌 애착 대상의 편중에서 기인한다. 무대 위의 경쾌한 언사는 타자의 시선을 점유하기 위한 피상적 장치에 불과하다.",
  short:"부유 카드 트릭으로 마력 별(✦) 10개 모으기",
  guide:"SPACE / ↑ / 화면 클릭으로 공중 부양 높이를 조절하여 장벽을 회피하고 마력 별(✦) 10개를 수집하십시오.",
  icon:"♠"
 },
 {
  title:"익명적 무대와 유일한 재능",
  gameTitle:"속사의 일루전 : 카드 슈팅",
  tag:"ACT 02 // CARD THROWING",
  desc:"초등기, 궁핍과 모친의 강권으로 등단한 오디션 무대는 자신의 실존적 배경을 알지 못하는 청중 앞에서 과거를 일시 유예하는 도피처로 기능하였다. 이후 환상이 걷힌 뒤에도 마술을 지속한 이유는 단순하다—주체에게 허용된 유일한 재능이 그것뿐이었기 때문이다.",
  short:"25초 안에 날아다니는 표적 12개 명중시키기",
  guide:"마우스로 조준하고 클릭해 트럼프 카드를 투척하십시오. (폭탄💣 명중 시 라이프 차감)",
  icon:"🃏"
 },
 {
  title:"습관화에 따른 조도(照度)의 낙차",
  gameTitle:"마법진 영창 : 4원소의 룬",
  tag:"ACT 03 // MAGIC CIRCLE",
  desc:"연령의 증가와 함께 무대의 광휘에 익숙해지자, 과거를 마비시키던 환상의 기포는 자연히 소멸하였다. 갈채가 멎고 홀로 남은 공간으로 회귀할 때마다 발생하는 극단적인 명암의 낙차는 중등기 이후 만성적인 우울로 고착되었다.",
  short:"마법진에 빛나는 4원소 룬 순서 기억하기",
  guide:"마법진의 룬(♠ ♥ ♦ ♣)이 점등되는 순서를 기억하여 4단계를 모두 발동시키십시오.",
  icon:"✡"
 },
 {
  title:"모성적 결여의 무의식적 고착",
  gameTitle:"투시의 기적 : 타로 페어",
  tag:"ACT 04 // TAROT PAIRS",
  desc:"빈곤과 알코올 의존증에 잠식된 모친의 폭력 아래서도, 유년기의 주체는 모성적 애정의 획득을 포기하지 못하였다. 물리적으로 분리된 현재까지도, 여성 전반을 향한 무의식적 갈구는 결핍된 원형(原型)을 대리 충족하려는 기제로 잔존한다.",
  short:"초반 투시 후 같은 마법 타로 카드 6쌍 찾기",
  guide:"초반 1.5초간 공개되는 카드의 배치를 기억하여 동일한 문양 6쌍을 맞추십시오.",
  icon:"🔮"
 },
 {
  title:"야간의 이면 : 통제 해제",
  gameTitle:"빛의 굴절 : 수정구 프리즘",
  tag:"ACT 05 // CRYSTAL PRISM",
  desc:"빛이 차단된 심야, 혼자 남은 공간에서 '마술사 모드'가 해제되면 평소의 여유로운 페르소나는 소멸하고 애정을 갈구하는 불안정한 정동(情動) 반응만이 잔존한다. 그러나 본인은 이 이면조차 자신의 결여로 승인하기를 철저히 거부한다.",
  short:"거울(/, \\)을 회전시켜 수정구에 마법 광선 쏘기",
  guide:"거울 타일을 클릭해 방향을 전환하여 마법 광선을 수정구(🔮)에 도달시키십시오. (총 3스테이지)",
  icon:"🪄"
 },
 {
  title:"모순된 의구심과 침묵의 연인",
  gameTitle:"초고교급 마술사의 비밀",
  tag:"ACT 06 // SILK HAT TRICK",
  desc:"원래라면 동성이라는 이유만으로 배제되었을 터이나, 그의 '재능'을 사랑한다고 고백한 단 한 명의 타자만은 예외로 남았다. 주체는 표면적으로 이를 일축하면서도 내면으로는 그 호의의 진실성을 의심한 채 밀어내지 못한다. 고교기 이후 성립한 침묵의 연인 관계 속에서, 유우키는 어떠한 언어적 인정도 없이 그 품에 안기는 행위만을 반복한다.",
  short:"셔플되는 실크햇 속 진실의 토끼(🐇) 찾기",
  guide:"4라운드 동안 교차하는 실크햇 사이에서 표적이 숨겨진 모자를 식별하십시오.",
  icon:"🎩"
 }
];

const TOTAL = FRAGMENTS.length; // 6
const SAVE_KEY = "memory_fragments_save_v1";
const PORTRAIT_SRC = __PORTRAIT_SRC__;

function loadSave(){
 try{
  const saved=JSON.parse(localStorage.getItem(SAVE_KEY));
  if(saved&&Array.isArray(saved.unlocked)){
   return saved.unlocked.filter(x=>Number.isInteger(x)&&x>=0&&x<TOTAL);
  }
 }catch(e){
  console.log("Save load failed",e);
 }
 return [];
}

let unlocked=loadSave();
let current=0;

// 기본 내장 포트레이트 SVG
const DEFAULT_PORTRAIT_SVG = `
<svg viewBox="0 0 180 190" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:100%;display:block;background:#161121">
 <defs>
  <radialGradient id="spot" cx="50%" cy="45%" r="60%">
   <stop offset="0%" stop-color="rgba(255,0,122,0.32)"/>
   <stop offset="100%" stop-color="#0e0c14"/>
  </radialGradient>
  <pattern id="dots" width="8" height="8" patternUnits="userSpaceOnUse">
   <circle cx="2" cy="2" r="1" fill="rgba(0,240,255,0.16)"/>
  </pattern>
 </defs>
 <rect width="180" height="190" fill="url(#spot)"/>
 <rect width="180" height="190" fill="url(#dots)"/>
 <text x="150" y="34" fill="#ff007a" font-size="18" font-family="serif" opacity="0.5">♠</text>
 <text x="16" y="168" fill="#00f0ff" font-size="16" font-family="serif" opacity="0.45">♦</text>
 <path d="M 24 190 L 42 146 Q 90 132 138 146 L 156 190 Z" fill="#13111c" stroke="#534a6b" stroke-width="2"/>
 <path d="M 38 148 Q 28 170 24 190 L 48 190 Z" fill="#8f0046"/>
 <path d="M 142 148 Q 152 170 156 190 L 132 190 Z" fill="#8f0046"/>
 <polygon points="71,142 109,142 90,180" fill="#f5f5f7"/>
 <polygon points="75,146 90,152 75,158" fill="#ff007a"/>
 <polygon points="105,146 90,152 105,158" fill="#ff007a"/>
 <circle cx="90" cy="152" r="3" fill="#ffe600"/>
 <rect x="81" y="122" width="18" height="22" fill="#f2ddd4"/>
 <path d="M 64 78 L 64 106 Q 66 127 90 132 Q 114 127 116 106 L 116 78 Z" fill="#f7e7e0" stroke="#2d2638" stroke-width="1.5"/>
 <path d="M 59 86 Q 60 66 90 64 Q 120 66 121 86 L 117 104 Q 113 84 105 80 L 101 94 L 93 78 L 84 95 L 78 79 Q 68 85 63 104 Z" fill="#1c1926" stroke="#3f3952" stroke-width="1"/>
 <ellipse cx="77" cy="99" rx="4.5" ry="2.8" fill="#181520"/>
 <ellipse cx="103" cy="99" rx="4.5" ry="2.8" fill="#181520"/>
 <circle cx="77" cy="99" r="1.4" fill="#00f0ff"/>
 <circle cx="103" cy="99" r="1.4" fill="#00f0ff"/>
 <circle cx="103" cy="99" r="9.5" fill="rgba(0,240,255,0.12)" stroke="#ffe600" stroke-width="1.6"/>
 <path d="M 112 102 Q 117 120 112 142" fill="none" stroke="#ffe600" stroke-width="1.1" stroke-dasharray="2,2"/>
 <path d="M 83 117 Q 91 120 98 115" fill="none" stroke="#855a60" stroke-width="1.8" stroke-linecap="round"/>
 <g transform="rotate(-5 90 58)">
  <rect x="57" y="14" width="66" height="50" rx="2" fill="#111018" stroke="#00f0ff" stroke-width="1.8"/>
  <rect x="57" y="51" width="66" height="11" fill="#ff007a"/>
  <text x="90" y="60" text-anchor="middle" fill="#ffe600" font-size="11" font-weight="bold">✦</text>
  <ellipse cx="90" cy="65" rx="50" ry="8.5" fill="#191624" stroke="#ff007a" stroke-width="1.8"/>
 </g>
</svg>
`;

// =========================================
// CLEANUP MANAGER
// =========================================
let cleanups=[];
function registerCleanup(fn){cleanups.push(fn);}
function cleanupGame(){
 while(cleanups.length){
  try{cleanups.pop()();}catch(e){}
 }
}

function updateHeaderCounter(){
 const el=document.getElementById("header-progress");
 if(el)el.innerText=`KOTODAMA : ${unlocked.length} / ${TOTAL}`;
}

function saveData(){
 try{
  localStorage.setItem(SAVE_KEY,JSON.stringify({
   unlocked:unlocked,
   updatedAt:new Date().toISOString()
  }));
 }catch(e){
  console.log("Save failed",e);
 }
 updateHeaderCounter();
}

function resetSave(){
 if(confirm("단말기에 보존된 코토다마 기록을 전부 폐기하시겠습니까?")){
  unlocked=[];
  saveData();
  home();
 }
}

function unlock(i){
 if(!unlocked.includes(i)){
  unlocked.push(i);
  unlocked.sort((a,b)=>a-b);
  saveData();
 }
}

// =========================================
// HOME (전자학생수첩 통신부 인터페이스)
// =========================================

function home(){
 cleanupGame();
 updateHeaderCounter();
 const allClear = unlocked.length === TOTAL;

 const shardsHtml = FRAGMENTS.map((_, i) => `
  <div class="eh-shard ${unlocked.includes(i) ? 'active' : ''}" title="KOTODAMA 0${i+1}">◆</div>
 `).join("");

 document.getElementById("screen").innerHTML=`
 ${allClear ? `
 <div class="complete-box">
  <div class="badge cyan-bg">ARCHIVE COMPLETE // 06 OF 06</div>
  <h2 class="cyan" style="margin:6px 0;font-size:21px;letter-spacing:1px">RECORD 01–06 // 통합 기록 복구 완료</h2>
  <p style="margin:8px 0 0;line-height:1.75;color:#c9c3d8;font-size:14px">
   피험자 유우키의 모든 행동 기제(機制)는 결핍의 은폐와 그 역설적 보상 행위로 수렴한다.
   본인은 해당 결여를 발화하거나 인지적 사실로 수용하기를 일관되게 거부한다.<br>
   그의 재능을 사랑한다 선언한 유일한 동성 타자 앞에서조차 표면적으로는 냉소를 유지하나, 내면의 의구심과 갈망이 교차한 끝에 형성된 침묵의 연인 관계 속에서 고교 시기 이후 말없이 품에 안기는 행위만이 유일한 예외로 관측된다.
  </p>
 </div>` : ""}

 <div class="eh-shell">
  <div class="eh-topbar">
   <div class="eh-topbar-left">
    <span class="rec-dot"></span>
    <span>e-HANDBOOK // 통신부 (REPORT CARD)</span>
   </div>
   <div class="eh-topbar-right">
    <span>SIGNAL ▂▄▆█</span>
    <span class="eh-battery">
     <span class="eh-bat-cell"></span>
     <span class="eh-bat-cell"></span>
     <span class="eh-bat-cell"></span>
    </span>
   </div>
  </div>

  <div class="eh-body">
   <div class="eh-left">
    <div class="eh-portrait">
     <span class="eh-portrait-tag">FILE NO.01</span>
     ${PORTRAIT_SRC ? `<img src="${PORTRAIT_SRC}" alt="유우키">` : DEFAULT_PORTRAIT_SVG}
    </div>

    <div class="eh-shards-box">
     <div class="eh-shards-lbl">KOTODAMA SHARDS (${unlocked.length} / ${TOTAL})</div>
     <div class="eh-shards">${shardsHtml}</div>
    </div>
   </div>

   <div class="eh-right">
    <div>
     <div class="eh-nameplate">
      <span class="eh-name-main">유우키 <span class="pink" style="font-size:20px">YUUKI</span></span>
      <span class="eh-name-sub">초고교급 마술사</span>
     </div>

     <div class="eh-table">
      <div class="eh-row">
       <div class="eh-lbl">재능 / TALENT</div>
       <div class="eh-val pink">초고교급 마술사</div>
      </div>
      <div class="eh-row">
       <div class="eh-lbl">좋아하는 것 / LIKES</div>
       <div class="eh-val cyan">여자</div>
      </div>
      <div class="eh-row">
       <div class="eh-lbl">싫어하는 것 / DISLIKES</div>
       <div class="eh-val">남자</div>
      </div>
      <div class="eh-row">
       <div class="eh-lbl">통신부 기록 / STATUS</div>
       <div class="eh-val yellow">${unlocked.length} / ${TOTAL} RESTORED</div>
      </div>
     </div>
    </div>

    <div class="eh-actions">
     <div class="eh-note">
      여섯 개의 시퀀스를 통과하여 통신부에 은폐된 코토다마 기록을 추출하십시오.
     </div>
     <div>
      <button class="bigbtn" onclick="selectGames()">MAGIC SHOW START</button>
      <button onclick="archive()">KOTODAMA ARCHIVE</button>
     </div>
    </div>
   </div>
  </div>
 </div>

 <div class="panel">
  <div class="badge cyan-bg">EVIDENCE // KOTODAMA</div>
  <h2>REPORT CARD SUMMARY</h2>
  <div class="fragments">${FRAGMENTS.map((f,i)=>`
   <div class="fragment ${unlocked.includes(i)?'unlocked':''}">
    <div class="frag-icon ${unlocked.includes(i)?'pink':'muted'}">${unlocked.includes(i)?f.icon:"？"}</div>
    <h3>${unlocked.includes(i)?f.title:"LOCKED DATA"}</h3>
    <div class="muted">${unlocked.includes(i)?f.desc:"데이터 미복구. 해당 시퀀스 통과 시 기록이 추출됩니다."}</div>
   </div>`).join("")}
  </div>
 </div>`;
}

// =========================================
// GAME SELECT
// =========================================

function selectGames(){
 cleanupGame();
 document.getElementById("screen").innerHTML=`
 <div class="panel">
  <div class="badge">SEQUENCE SELECTION</div>
  <h1>SHOW SELECT</h1>
  <p class="muted">각 시퀀스를 완료할 때마다 대응하는 코토다마 데이터가 전자학생수첩 통신부에 동기화됩니다.</p>
  <div class="grid">${FRAGMENTS.map((f,i)=>`
   <div class="gamecard" onclick="startGame(${i})">
    ${unlocked.includes(i)?'<span class="restored-tag">CLEAR!</span>':''}
    <div class="cardnum">${f.tag}</div>
    <div class="cardtitle">${f.icon} ${f.gameTitle}</div>
    <div class="carddesc">${f.short}</div>
   </div>`).join("")}
  </div>
 </div>`;
}

// =========================================
// ARCHIVE
// =========================================

function archive(){
 cleanupGame();
 document.getElementById("screen").innerHTML=`
 <div class="panel">
  <div class="badge cyan-bg">EVIDENCE FILE</div>
  <h1>YUUKI'S KOTODAMA ARCHIVE</h1>
  <div class="pink" style="font-weight:900">COLLECTED KOTODAMA : ${unlocked.length} / ${TOTAL}</div>
  <p class="muted">추출된 코토다마 데이터는 전자학생수첩(브라우저)의 로컬 저장소에 영구 보존됩니다.</p>
 </div>
 <div class="fragments">${FRAGMENTS.map((f,i)=>`
  <div class="fragment ${unlocked.includes(i)?'unlocked':''}">
   <div class="frag-icon ${unlocked.includes(i)?'pink':'muted'}">${unlocked.includes(i)?f.icon:"[ LOCKED ]"}</div>
   <h3>${unlocked.includes(i)?f.title:"미복구 기록"}</h3>
   <p class="muted">${unlocked.includes(i)?f.desc:"접근 제한. 대응하는 시퀀스 완료 후 열람 가능합니다."}</p>
   ${unlocked.includes(i)?'<div class="yellow" style="font-weight:900">✦ DATA RESTORED</div>':'<div class="muted">LOCKED</div>'}
  </div>`).join("")}
 </div>
 <br>
 <button class="bigbtn" onclick="selectGames()">SHOW SELECT</button>
 <button onclick="home()">REPORT CARD</button>
 <button onclick="resetSave()" style="background:#901634;border-color:#ff004c;color:#fff">DATA RESET</button>`;
}

// =========================================
// GAME START & WIN (클리어 화면에 코토다마 내용 비노출)
// =========================================

function startGame(i){
 cleanupGame();
 current=i;

 const f=FRAGMENTS[i];
 document.getElementById("screen").innerHTML=`
 <div class="panel">
  <div class="badge cyan-bg">${f.tag}</div>
  <h1>${f.icon} ${f.gameTitle}</h1>
  <div class="muted">${f.guide}</div>
  <div id="gamebox"><div id="gamearea"></div></div>
  <div id="result"></div>
  <button onclick="selectGames()">SHOW SELECT</button>
  <button onclick="archive()">KOTODAMA ARCHIVE</button>
 </div>`;

 if(i===0)levitationGame();
 if(i===1)cardThrowGame();
 if(i===2)magicCircleGame();
 if(i===3)tarotGame();
 if(i===4)prismGame();
 if(i===5)magicianGame();
}

function win(){
 unlock(current);
 const f=FRAGMENTS[current];
 document.getElementById("result").innerHTML=`
 <div class="result-banner">
  <div class="ronpa-title">✦ 論破! STAGE CLEAR ✦</div>
  <div class="cyan" style="font-weight:900;margin:8px 0;font-size:18px">${f.icon} ${f.gameTitle}</div>
  <div class="muted" style="margin-bottom:12px">해당 시퀀스의 코토다마가 전자학생수첩에 기록되었습니다.</div>
  <button class="bigbtn" onclick="archive()">VIEW KOTODAMA</button>
  <button onclick="selectGames()">NEXT SHOW</button>
 </div>`;
}

// 공용 무대 배경
function drawVelvetStage(ctx, w, h){
 const g=ctx.createRadialGradient(w/2, h*0.35, 30, w/2, h*0.5, w*0.6);
 g.addColorStop(0,"rgba(255,0,122,0.20)");
 g.addColorStop(1,"rgba(9,9,12,1)");
 ctx.fillStyle=g;
 ctx.fillRect(0,0,w,h);

 ctx.fillStyle="#35071f";
 ctx.fillRect(0,0,26,h);
 ctx.fillRect(w-26,0,26,h);
 ctx.fillStyle="#ff007a";
 ctx.fillRect(26,0,2.5,h);
 ctx.fillRect(w-28.5,0,2.5,h);
}

// =========================================
// ACT 01 // 그랜드 일루전 : 공중 부양 (남자 마술사 유우키)
// =========================================

function levitationGame(){
 cleanupGame();
 document.getElementById("result").innerHTML="";
 const a=document.getElementById("gamearea");
 a.innerHTML=`
  <div style="display:flex;justify-content:space-between;max-width:680px;margin:0 auto 6px;font-weight:900;font-size:14px">
   <span id="lev-score" class="cyan">MAGIC STARS : 0 / 10</span>
   <span id="lev-life" class="pink">LIFE : ♥♥♥</span>
  </div>
  <canvas id="levc" width="680" height="310"></canvas>
  <p id="lev-msg" class="yellow" style="font-weight:900">"레이디! 중력을 거스르는 공중 부양 마술이라도 보여드릴까요!? (남자분은 사양할게요~)"</p>
  <button class="bigbtn" onclick="levitationGame()">RESTART SHOW</button>
 `;

 const c=document.getElementById("levc"), ctx=c.getContext("2d");
 let player={x:120,y:155,vy:0,invul:0};
 let pillars=[], stars=[], particles=[];
 let score=0, lives=3, stopped=false, rafId=0, frame=0;

 function flap(){
  if(stopped)return;
  player.vy = -5.5;
  const suits=["♠","♥","♦","♣"];
  for(let i=0;i<6;i++){
   particles.push({
    x:player.x-16, y:player.y+12,
    vx:-2.2-Math.random()*2, vy:(Math.random()-0.5)*2.2,
    life:1, color:i%2?"#00f0ff":"#ff007a",
    sym:suits[i%4]
   });
  }
 }

 c.addEventListener("mousedown",flap);
 c.addEventListener("touchstart",e=>{e.preventDefault();flap();});
 function onKey(e){
  if(e.code==="Space"||e.code==="ArrowUp"){e.preventDefault();flap();}
 }
 window.addEventListener("keydown",onKey);
 registerCleanup(()=>{stopped=true;cancelAnimationFrame(rafId);window.removeEventListener("keydown",onKey);});

 function spawnPair(){
  const gapY = 75 + Math.random()*135;
  const gapH = 114;
  pillars.push({x:700, w:36, gapY, gapH});
  stars.push({x:718, y:gapY + gapH/2, taken:false, pulse:0});
 }

 function updateHUD(){
  document.getElementById("lev-score").innerText=`MAGIC STARS : ${score} / 10`;
  document.getElementById("lev-life").innerText=`LIFE : ${"♥".repeat(lives)}${"♡".repeat(3-lives)}`;
 }

 function drawMaleMagician(x, y, vy, t){
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(Math.max(-0.22, Math.min(0.22, vy*0.03)));

  ctx.fillStyle="rgba(0,240,255,0.22)";
  ctx.beginPath();ctx.ellipse(0, 22, 26, 6, 0, 0, Math.PI*2);ctx.fill();

  ctx.fillStyle="#f5f5f7";ctx.strokeStyle="#ff007a";ctx.lineWidth=2;
  ctx.fillRect(-22, 14, 44, 8);
  ctx.strokeRect(-22, 14, 44, 8);
  ctx.fillStyle="#ff007a";ctx.font="bold 9px serif";ctx.textAlign="center";
  ctx.fillText("♠", 0, 21);

  const capeWave = Math.sin(t*0.2)*4;
  ctx.fillStyle="#b80058";
  ctx.strokeStyle="#ff007a";
  ctx.lineWidth=1.5;
  ctx.beginPath();
  ctx.moveTo(-4, -6);
  ctx.quadraticCurveTo(-24, -2+capeWave, -34, 10+capeWave);
  ctx.lineTo(-14, 12);
  ctx.closePath();
  ctx.fill();ctx.stroke();

  ctx.fillStyle="#161420";
  ctx.strokeStyle="#564e6b";
  ctx.fillRect(-8, -7, 16, 20);
  ctx.strokeRect(-8, -7, 16, 20);
  ctx.fillStyle="#ffffff";
  ctx.beginPath();ctx.moveTo(-4,-7);ctx.lineTo(4,-7);ctx.lineTo(0,3);ctx.closePath();ctx.fill();
  ctx.fillStyle="#ff007a";
  ctx.beginPath();ctx.moveTo(-4,-5);ctx.lineTo(0,-3);ctx.lineTo(-4,-1);ctx.closePath();ctx.fill();
  ctx.beginPath();ctx.moveTo(4,-5);ctx.lineTo(0,-3);ctx.lineTo(4,-1);ctx.closePath();ctx.fill();

  ctx.fillStyle="#ffe5d9";
  ctx.beginPath();ctx.arc(1, -13, 7.5, 0, Math.PI*2);ctx.fill();
  ctx.fillStyle="#111";
  ctx.fillRect(3, -15, 2.5, 2.5);
  ctx.strokeStyle="#ffe600";ctx.lineWidth=1.2;
  ctx.beginPath();ctx.arc(4.2, -13.8, 3.2, 0, Math.PI*2);ctx.stroke();

  ctx.fillStyle="#12101a";ctx.strokeStyle="#00f0ff";ctx.lineWidth=1.5;
  ctx.fillRect(-9, -32, 18, 13);
  ctx.strokeRect(-9, -32, 18, 13);
  ctx.fillStyle="#ff007a";
  ctx.fillRect(-9, -23, 18, 3.5);
  ctx.fillStyle="#181524";
  ctx.beginPath();ctx.ellipse(0, -19, 13, 3, 0, 0, Math.PI*2);ctx.fill();ctx.stroke();

  ctx.strokeStyle="#ffffff";ctx.lineWidth=2.5;
  ctx.beginPath();ctx.moveTo(7, -1);ctx.lineTo(22, -6);ctx.stroke();
  ctx.fillStyle="#00f0ff";
  ctx.beginPath();ctx.arc(23, -6, 3, 0, Math.PI*2);ctx.fill();

  ctx.restore();
 }

 function tick(){
  if(stopped)return;
  frame++;
  ctx.clearRect(0,0,c.width,c.height);
  drawVelvetStage(ctx, c.width, c.height);

  ctx.fillStyle="#ff007a";
  ctx.fillRect(28,0,c.width-56,3);
  ctx.fillRect(28,c.height-3,c.width-56,3);

  player.vy += 0.24;
  player.y += player.vy;
  if(player.y<36){player.y=36;player.vy=0;}
  if(player.y>c.height-28){player.y=c.height-28;player.vy=-4;}
  if(player.invul>0)player.invul--;

  if(frame % 82 === 20)spawnPair();

  pillars.forEach(p=>{
   p.x -= 3.2;
   ctx.fillStyle="#1f1829";
   ctx.strokeStyle="#ff007a";
   ctx.lineWidth=2;
   ctx.fillRect(p.x, 3, p.w, p.gapY-3);
   ctx.strokeRect(p.x, 3, p.w, p.gapY-3);

   const botY = p.gapY + p.gapH;
   ctx.fillRect(p.x, botY, p.w, c.height-botY-3);
   ctx.strokeRect(p.x, botY, p.w, c.height-botY-3);

   ctx.fillStyle="#ff007a";
   ctx.font="bold 16px serif";ctx.textAlign="center";
   ctx.fillText("♠", p.x+p.w/2, p.gapY-12);
   ctx.fillText("♦", p.x+p.w/2, botY+22);

   if(player.invul===0 && player.x+16>p.x && player.x-16<p.x+p.w){
    if(player.y-18<p.gapY || player.y+18>botY){
     lives--;
     player.invul=65;
     updateHUD();
     for(let k=0;k<14;k++)particles.push({x:player.x,y:player.y,vx:(Math.random()-0.5)*5,vy:(Math.random()-0.5)*5,life:1,color:"#ff007a",sym:"✦"});
     if(lives<=0){
      stopped=true;
      document.getElementById("lev-msg").innerText="✖ 앗, 레이디 앞에서 체면이 말이 아니네요…! 다시 도전해 주세요!";
      document.getElementById("result").innerHTML=`<p class="pink" style="font-weight:900">✖ ILLUSION FAILED</p>`;
     }
    }
   }
  });
  pillars = pillars.filter(p=>p.x>-60);

  stars.forEach(s=>{
   s.x -= 3.2;
   s.pulse += 0.12;
   if(!s.taken){
    const r = 13 + Math.sin(s.pulse)*2;
    ctx.save();
    ctx.fillStyle="rgba(0,240,255,0.25)";
    ctx.beginPath();ctx.arc(s.x,s.y,r+5,0,Math.PI*2);ctx.fill();
    ctx.fillStyle="#ffe600";
    ctx.font="bold 24px sans-serif";
    ctx.textAlign="center";ctx.textBaseline="middle";
    ctx.fillText("✦", s.x, s.y);
    ctx.restore();

    if(Math.hypot(player.x-s.x, player.y-s.y)<28){
     s.taken=true;
     score++;
     updateHUD();
     for(let k=0;k<12;k++)particles.push({x:s.x,y:s.y,vx:(Math.random()-0.5)*5,vy:(Math.random()-0.5)*5,life:1,color:"#ffe600",sym:"✦"});
     if(score>=10){
      stopped=true;
      document.getElementById("lev-msg").innerText=`✦ "어때요, 레이디? 제 공중 부양 쇼에 반해버리셨나요~?" ✦`;
      win();
     }
    }
   }
  });
  stars = stars.filter(s=>s.x>-40 && !s.taken);

  if(player.invul%8 < 5){
   drawMaleMagician(player.x, player.y, player.vy, frame);
  }

  particles.forEach(pt=>{
   pt.x+=pt.vx; pt.y+=pt.vy; pt.life-=0.03;
   ctx.save();ctx.globalAlpha=Math.max(0,pt.life);ctx.fillStyle=pt.color;
   ctx.font="bold 12px serif";ctx.textAlign="center";
   ctx.fillText(pt.sym||"✦", pt.x, pt.y);
   ctx.restore();
  });
  particles=particles.filter(pt=>pt.life>0);

  if(!stopped)rafId=requestAnimationFrame(tick);
 }
 rafId=requestAnimationFrame(tick);
}

// =========================================
// ACT 02 // 속사의 일루전 : 카드 슈팅
// =========================================

function cardThrowGame(){
 cleanupGame();
 document.getElementById("result").innerHTML="";
 const a=document.getElementById("gamearea");
 a.innerHTML=`
  <div style="display:flex;justify-content:space-between;max-width:680px;margin:0 auto 6px;font-weight:900;font-size:14px">
   <span id="ct-score" class="cyan">TARGET : 0 / 12</span>
   <span id="ct-time" class="yellow">TIME : 25s</span>
   <span id="ct-life" class="pink">LIFE : ♥♥♥</span>
  </div>
  <canvas id="ctc" width="680" height="320" style="cursor:crosshair"></canvas>
  <p id="ct-msg" class="yellow" style="font-weight:900">"레이디를 위해서라면 백발백중이랍니다~ 폭탄(💣)만 피해서 표적을 맞혀 주세요!"</p>
  <button class="bigbtn" onclick="cardThrowGame()">RESTART SHOW</button>
 `;

 const c=document.getElementById("ctc"), ctx=c.getContext("2d");
 let targets=[], thrownCards=[], particles=[];
 let score=0, timeLeft=25, lives=3, stopped=false, rafId=0;
 let mouse={x:340,y:160};

 function spawnTarget(){
  if(stopped)return;
  const isBomb = Math.random() < 0.25 && targets.filter(t=>!t.isBomb).length >= 2;
  targets.push({
   x:70+Math.random()*540,
   y:55+Math.random()*165,
   vx:(Math.random()-0.5)*2.4,
   vy:(Math.random()-0.5)*1.6,
   r:isBomb?22:25,
   isBomb,
   suit:["♠","♥","♦","♣"][Math.floor(Math.random()*4)],
   life:isBomb?3.2:4.5
  });
 }
 for(let i=0;i<3;i++)spawnTarget();

 const spawner=setInterval(()=>{if(targets.length<5)spawnTarget();}, 750);
 const timer=setInterval(()=>{
  if(stopped)return;
  timeLeft--;
  document.getElementById("ct-time").innerText=`TIME : ${timeLeft}s`;
  if(timeLeft<=0){
   stopped=true;
   document.getElementById("ct-msg").innerText="✖ 시간이 다 되었네요! 레이디, 한 번만 더 기회를 주시겠어요?";
   document.getElementById("result").innerHTML=`<p class="pink" style="font-weight:900">✖ TIME OUT</p>`;
  }
 }, 1000);
 registerCleanup(()=>{stopped=true;clearInterval(spawner);clearInterval(timer);cancelAnimationFrame(rafId);});

 function updateHUD(){
  document.getElementById("ct-score").innerText=`TARGET : ${score} / 12`;
  document.getElementById("ct-life").innerText=`LIFE : ${"♥".repeat(lives)}${"♡".repeat(3-lives)}`;
 }

 c.addEventListener("mousemove",e=>{
  const r=c.getBoundingClientRect();
  mouse.x=(e.clientX-r.left)*(c.width/r.width);
  mouse.y=(e.clientY-r.top)*(c.height/r.height);
 });

 c.addEventListener("click",e=>{
  if(stopped)return;
  const r=c.getBoundingClientRect();
  const mx=(e.clientX-r.left)*(c.width/r.width);
  const my=(e.clientY-r.top)*(c.height/r.height);

  thrownCards.push({x:340, y:305, tx:mx, ty:my, p:0});

  for(let i=targets.length-1;i>=0;i--){
   const t=targets[i];
   if(Math.hypot(mx-t.x, my-t.y) <= t.r + 8){
    targets.splice(i,1);
    if(t.isBomb){
     lives--;
     updateHUD();
     for(let k=0;k<22;k++)particles.push({x:t.x,y:t.y,vx:(Math.random()-0.5)*6,vy:(Math.random()-0.5)*6,life:1,color:"#ff007a",size:5});
     document.getElementById("ct-msg").innerText="✖ 앗, 모노쿠마 폭탄이에요! 위험하니 조심하세요, 레이디!";
     if(lives<=0){
      stopped=true;
      document.getElementById("ct-msg").innerText="✖ 폭탄에 휘말려 버렸네요… RESTART SHOW로 다시 도전해 주세요!";
      document.getElementById("result").innerHTML=`<p class="pink" style="font-weight:900">✖ BOOM!</p>`;
     }
    }else{
     score++;
     updateHUD();
     for(let k=0;k<18;k++)particles.push({x:t.x,y:t.y,vx:(Math.random()-0.5)*5,vy:(Math.random()-0.5)*5,life:1,color:k%2?"#00f0ff":"#ffe600",size:4});
     if(score>=12){
      stopped=true;
      document.getElementById("ct-msg").innerText=`✦ "백발백중! 레이디의 하트도 이렇게 꿰뚫을 수 있으면 좋을 텐데요~" ✦`;
      win();
     }else{
      spawnTarget();
     }
    }
    break;
   }
  }
 });

 function tick(){
  if(stopped)return;
  ctx.clearRect(0,0,c.width,c.height);
  drawVelvetStage(ctx, c.width, c.height);

  targets.forEach(t=>{
   t.x += t.vx; t.y += t.vy;
   if(t.x<60||t.x>c.width-60)t.vx*=-1;
   if(t.y<45||t.y>245)t.vy*=-1;
   t.life -= 0.016;

   ctx.save();
   if(t.isBomb){
    ctx.fillStyle="#18151f";ctx.strokeStyle="#ff007a";ctx.lineWidth=2.5;
    ctx.beginPath();ctx.arc(t.x,t.y,t.r,0,Math.PI*2);ctx.fill();ctx.stroke();
    ctx.font="22px sans-serif";ctx.textAlign="center";ctx.textBaseline="middle";
    ctx.fillText("💣", t.x, t.y+1);
   }else{
    ctx.fillStyle="rgba(0,240,255,0.16)";
    ctx.beginPath();ctx.arc(t.x,t.y,t.r+5,0,Math.PI*2);ctx.fill();
    ctx.fillStyle="#21182c";ctx.strokeStyle="#00f0ff";ctx.lineWidth=2.5;
    ctx.beginPath();ctx.arc(t.x,t.y,t.r,0,Math.PI*2);ctx.fill();ctx.stroke();
    ctx.fillStyle="#ff007a";
    ctx.beginPath();ctx.arc(t.x,t.y,t.r*0.55,0,Math.PI*2);ctx.fill();
    ctx.fillStyle="#fff";ctx.font="bold 16px serif";ctx.textAlign="center";ctx.textBaseline="middle";
    ctx.fillText(t.suit, t.x, t.y);
   }
   ctx.restore();
  });
  targets=targets.filter(t=>t.life>0);

  thrownCards.forEach(cd=>{
   cd.p += 0.18;
   const cx = cd.x + (cd.tx-cd.x)*cd.p;
   const cy = cd.y + (cd.ty-cd.y)*cd.p;
   ctx.save();
   ctx.translate(cx,cy);ctx.rotate(cd.p*12);
   ctx.fillStyle="#fff";ctx.strokeStyle="#ff007a";ctx.lineWidth=2;
   ctx.fillRect(-7,-10,14,20);ctx.strokeRect(-7,-10,14,20);
   ctx.restore();
  });
  thrownCards=thrownCards.filter(cd=>cd.p<1);

  ctx.save();
  ctx.strokeStyle="rgba(0,240,255,0.6)";ctx.lineWidth=1.5;
  ctx.beginPath();ctx.arc(mouse.x,mouse.y,15,0,Math.PI*2);ctx.stroke();
  ctx.beginPath();ctx.moveTo(mouse.x-22,mouse.y);ctx.lineTo(mouse.x+22,mouse.y);ctx.stroke();
  ctx.beginPath();ctx.moveTo(mouse.x,mouse.y-22);ctx.lineTo(mouse.x,mouse.y+22);ctx.stroke();
  ctx.restore();

  particles.forEach(pt=>{
   pt.x+=pt.vx;pt.y+=pt.vy;pt.life-=0.03;
   ctx.save();ctx.globalAlpha=Math.max(0,pt.life);ctx.fillStyle=pt.color;
   ctx.fillRect(pt.x,pt.y,pt.size,pt.size);ctx.restore();
  });
  particles=particles.filter(pt=>pt.life>0);

  rafId=requestAnimationFrame(tick);
 }
 rafId=requestAnimationFrame(tick);
}

// =========================================
// ACT 03 // 마법진 영창 : 4원소의 룬
// =========================================

function magicCircleGame(){
 cleanupGame();
 document.getElementById("result").innerHTML="";
 const a=document.getElementById("gamearea");
 a.innerHTML=`
  <div style="display:flex;justify-content:space-between;max-width:680px;margin:0 auto 6px;font-weight:900;font-size:14px">
   <span id="mc-stage" class="cyan">RITUAL 1 / 4</span>
   <span id="mc-life" class="pink">LIFE : ♥♥♥</span>
  </div>
  <canvas id="mcc" width="680" height="330"></canvas>
  <p id="mc-msg" class="yellow" style="font-weight:900">"오직 레이디만을 위한 특별 무대랍니다~ 빛나는 순서를 기억해 주세요!"</p>
  <button class="bigbtn" onclick="magicCircleGame()">RESTART SHOW</button>
 `;

 const c=document.getElementById("mcc"), ctx=c.getContext("2d");
 const cx=340, cy=165;
 const runes=[
  {sym:"♠", name:"[1]", x:cx, y:62, color:"#00f0ff", glow:0},
  {sym:"♥", name:"[2]", x:cx+115, y:cy, color:"#ff007a", glow:0},
  {sym:"♦", name:"[3]", x:cx, y:268, color:"#ffe600", glow:0},
  {sym:"♣", name:"[4]", x:cx-115, y:cy, color:"#b46cff", glow:0}
 ];

 let stage=1, lives=3, pattern=[], step=0, showing=true, stopped=false, hover=-1;
 let angle=0, particles=[], rafId=0, timers=[];

 function wait(ms,fn){const id=setTimeout(()=>{if(!stopped)fn();},ms);timers.push(id);}
 registerCleanup(()=>{stopped=true;cancelAnimationFrame(rafId);timers.forEach(clearTimeout);});

 function updateHUD(){
  document.getElementById("mc-stage").innerText=`RITUAL ${stage} / 4`;
  document.getElementById("mc-life").innerText=`LIFE : ${"♥".repeat(lives)}${"♡".repeat(3-lives)}`;
 }

 function burst(x,y,col){
  for(let i=0;i<16;i++){
   const ang=Math.random()*Math.PI*2, spd=1.5+Math.random()*3.5;
   particles.push({x,y,vx:Math.cos(ang)*spd,vy:Math.sin(ang)*spd,life:1,color:col,size:4});
  }
 }

 function startStage(){
  updateHUD();
  const len = stage + 2;
  pattern = Array.from({length:len}, ()=>Math.floor(Math.random()*4));
  playPattern();
 }

 function playPattern(){
  showing=true;
  step=0;
  document.getElementById("mc-msg").innerText=`"잘 보시고 순서를 기억해 주세요, 레이디~ (${stage}단계)"`;
  let idx=0;

  function showNext(){
   if(stopped)return;
   if(idx>=pattern.length){
    showing=false;
    document.getElementById("mc-msg").innerText=`"자, 이제 차례대로 마법진을 완성해 주세요! (클릭 또는 1~4키)"`;
    return;
   }
   const rIdx=pattern[idx];
   runes[rIdx].glow=1;
   burst(runes[rIdx].x, runes[rIdx].y, runes[rIdx].color);
   idx++;
   wait(620, showNext);
  }
  wait(550, showNext);
 }

 function clickRune(idx){
  if(showing||stopped)return;
  runes[idx].glow=1;
  burst(runes[idx].x, runes[idx].y, runes[idx].color);

  if(idx !== pattern[step]){
   lives--;
   updateHUD();
   showing=true;
   if(lives<=0){
    stopped=true;
    document.getElementById("mc-msg").innerText="✖ 마법진이 무너져 버렸어요… RESTART SHOW로 다시 도전해 볼까요?";
    document.getElementById("result").innerHTML=`<p class="pink" style="font-weight:900">✖ RITUAL FAILED</p>`;
   }else{
    document.getElementById("mc-msg").innerText=`✖ 엇, 순서가 틀렸네요! 다시 보여드릴 테니 집중해 주세요~`;
    wait(1000, playPattern);
   }
   return;
  }

  step++;
  if(step>=pattern.length){
   showing=true;
   if(stage>=4){
    stopped=true;
    document.getElementById("mc-msg").innerText=`✦ "브라보! 레이디와 제 호흡이 완벽하게 맞아떨어졌네요!" ✦`;
    win();
   }else{
    stage++;
    document.getElementById("mc-msg").innerText=`✦ 완벽해요, 레이디! 다음 마법진으로 넘어가 볼까요?`;
    wait(1000, startStage);
   }
  }
 }

 c.addEventListener("mousemove",e=>{
  const r=c.getBoundingClientRect();
  const mx=(e.clientX-r.left)*(c.width/r.width);
  const my=(e.clientY-r.top)*(c.height/r.height);
  hover=-1;
  if(!showing){
   runes.forEach((rn,i)=>{if(Math.hypot(mx-rn.x,my-rn.y)<36)hover=i;});
  }
  c.style.cursor=hover!==-1?"pointer":"default";
 });

 c.addEventListener("click",e=>{
  if(showing||stopped)return;
  const r=c.getBoundingClientRect();
  const mx=(e.clientX-r.left)*(c.width/r.width);
  const my=(e.clientY-r.top)*(c.height/r.height);
  runes.forEach((rn,i)=>{if(Math.hypot(mx-rn.x,my-rn.y)<38)clickRune(i);});
 });

 function onKey(e){
  if(showing||stopped)return;
  const k=parseInt(e.key,10);
  if(k>=1&&k<=4)clickRune(k-1);
 }
 window.addEventListener("keydown",onKey);
 registerCleanup(()=>window.removeEventListener("keydown",onKey));

 function render(){
  if(stopped)return;
  angle += 0.008;
  ctx.clearRect(0,0,c.width,c.height);
  drawVelvetStage(ctx, c.width, c.height);

  ctx.save();
  ctx.translate(cx, cy);
  ctx.rotate(angle);
  ctx.strokeStyle="rgba(255,0,122,0.45)";
  ctx.lineWidth=2;
  ctx.beginPath();ctx.arc(0,0,118,0,Math.PI*2);ctx.stroke();
  ctx.beginPath();ctx.arc(0,0,94,0,Math.PI*2);ctx.stroke();
  ctx.strokeStyle="rgba(0,240,255,0.28)";
  for(let i=0;i<2;i++){
   ctx.beginPath();
   for(let j=0;j<3;j++){
    const a1=(j*2*Math.PI/3)+(i*Math.PI/3);
    const px=Math.cos(a1)*92, py=Math.sin(a1)*92;
    if(j===0)ctx.moveTo(px,py);else ctx.lineTo(px,py);
   }
   ctx.closePath();ctx.stroke();
  }
  ctx.restore();

  ctx.fillStyle="#f5f5f7";ctx.font="bold 13px sans-serif";ctx.textAlign="center";
  ctx.fillText(showing?"WATCH":"CAST", cx, cy+4);

  runes.forEach((rn,i)=>{
   rn.glow = Math.max(0, rn.glow - 0.035);
   const isHov = (!showing && hover===i);
   const rad = 32 + rn.glow*7;

   ctx.save();
   if(rn.glow>0 || isHov){
    ctx.fillStyle=rn.color;
    ctx.globalAlpha=0.28 + rn.glow*0.45;
    ctx.beginPath();ctx.arc(rn.x,rn.y,rad+10,0,Math.PI*2);ctx.fill();
   }
   ctx.globalAlpha=1;
   ctx.fillStyle=rn.glow>0.3 ? rn.color : "#1c1726";
   ctx.strokeStyle=(isHov||rn.glow>0.1) ? "#ffffff" : rn.color;
   ctx.lineWidth=3;
   ctx.beginPath();ctx.arc(rn.x,rn.y,rad,0,Math.PI*2);ctx.fill();ctx.stroke();

   ctx.fillStyle=rn.glow>0.3 ? "#09090c" : rn.color;
   ctx.font="bold 26px serif";ctx.textAlign="center";ctx.textBaseline="middle";
   ctx.fillText(rn.sym, rn.x, rn.y);

   ctx.fillStyle="#b8b2c6";ctx.font="bold 11px sans-serif";
   ctx.fillText(rn.name, rn.x, rn.y+(i===2?45:-43));
   ctx.restore();
  });

  particles.forEach(pt=>{
   pt.x+=pt.vx;pt.y+=pt.vy;pt.life-=0.03;
   ctx.save();ctx.globalAlpha=Math.max(0,pt.life);ctx.fillStyle=pt.color;
   ctx.fillRect(pt.x,pt.y,pt.size,pt.size);ctx.restore();
  });
  particles=particles.filter(pt=>pt.life>0);

  rafId=requestAnimationFrame(render);
 }

 startStage();
 rafId=requestAnimationFrame(render);
}

// =========================================
// ACT 04 // 투시의 기적 : 타로 페어
// =========================================

function tarotGame(){
 cleanupGame();
 document.getElementById("result").innerHTML="";
 const a=document.getElementById("gamearea");
 const deckData=[
  {icon:"🎩", name:"SILK HAT"},
  {icon:"🐇", name:"RABBIT"},
  {icon:"🕊️", name:"DOVE"},
  {icon:"🪄", name:"WAND"},
  {icon:"🔮", name:"CRYSTAL"},
  {icon:"🌹", name:"ROSE"}
 ];
 const cards=[...deckData,...deckData].sort(()=>Math.random()-0.5);

 a.innerHTML=`
  <p id="tarot-msg" class="cyan" style="font-weight:900">"1.5초 동안만 보여드리는 비밀 투시 트릭이에요, 레이디~ 눈 깜빡하시면 안 돼요?"</p>
  <div id="tarot-grid" class="tarot-grid"></div>
  <p id="tarot-status" class="yellow" style="font-weight:900">소환한 쌍 : 0 / 6</p>
  <button class="bigbtn" onclick="tarotGame()">RESTART SHOW</button>
 `;

 const grid=document.getElementById("tarot-grid");
 let first=null, lock=true, matched=0;
 const cardEls=[];

 cards.forEach(item=>{
  const el=document.createElement("div");
  el.className="tarot-card open";
  el.innerHTML=`<div>${item.icon}</div><div class="tarot-sub">${item.name}</div>`;
  el.dataset.name=item.name;
  el.dataset.icon=item.icon;

  el.onclick=()=>{
   if(lock || el.classList.contains("matched") || el===first)return;
   el.classList.add("open");
   el.innerHTML=`<div>${item.icon}</div><div class="tarot-sub">${item.name}</div>`;

   if(!first){first=el;return;}

   if(first.dataset.name===el.dataset.name){
    first.classList.remove("open");el.classList.remove("open");
    first.classList.add("matched");el.classList.add("matched");
    first=null;matched++;
    document.getElementById("tarot-status").innerText=`소환한 쌍 : ${matched} / 6`;
    if(matched===6){
     document.getElementById("tarot-msg").innerText=`✦ "역시 우리 레이디는 눈썰미가 남다르시다니까요~♪" ✦`;
     win();
    }
   }else{
    lock=true;
    const f=first; first=null;
    const t=setTimeout(()=>{
     f.classList.remove("open"); el.classList.remove("open");
     f.innerHTML=`<div class="pink">✦</div><div class="tarot-sub muted">MAGIC</div>`;
     el.innerHTML=`<div class="pink">✦</div><div class="tarot-sub muted">MAGIC</div>`;
     lock=false;
    }, 650);
    registerCleanup(()=>clearTimeout(t));
   }
  };
  grid.appendChild(el);
  cardEls.push(el);
 });

 const initTimer=setTimeout(()=>{
  cardEls.forEach(el=>{
   el.classList.remove("open");
   el.innerHTML=`<div class="pink">✦</div><div class="tarot-sub muted">MAGIC</div>`;
  });
  lock=false;
  const m=document.getElementById("tarot-msg");
  if(m)m.innerText=`"자, 이제 같은 문양의 타로 카드 6쌍을 맞춰서 쇼를 완성해 주세요, 레이디~"`;
 }, 1500);
 registerCleanup(()=>clearTimeout(initTimer));
}

// =========================================
// ACT 05 // 빛의 굴절 : 수정구 프리즘
// =========================================

function prismGame(){
 cleanupGame();
 document.getElementById("result").innerHTML="";
 const a=document.getElementById("gamearea");
 a.innerHTML=`
  <div style="display:flex;justify-content:space-between;max-width:680px;margin:0 auto 6px;font-weight:900;font-size:14px">
   <span id="pr-stage" class="cyan">PRISM 1 / 3</span>
   <span class="pink">거울(/, \\)을 클릭해 회전!</span>
  </div>
  <canvas id="prc" width="680" height="320"></canvas>
  <p id="pr-msg" class="yellow" style="font-weight:900">"화려한 빛의 프리즘 마술을 보여드릴게요, 레이디! 거울을 돌려 수정구(🔮)에 빛을 모아 주세요!"</p>
  <button class="bigbtn" onclick="prismGame()">RESTART SHOW</button>
 `;

 const c=document.getElementById("prc"), ctx=c.getContext("2d");
 let stage=1, stopped=false, solved=false, rafId=0, pulse=0, timers=[], particles=[];

 registerCleanup(()=>{stopped=true;cancelAnimationFrame(rafId);timers.forEach(clearTimeout);});

 const LEVELS=[
  {
   rows:3, cols:4, startR:0, startC:0, startDir:[0,1], goalR:2, goalC:3,
   grid:[
    [".","/",".","/"],
    [".","/",".","/"],
    [".","\\",".","G"]
   ]
  },
  {
   rows:3, cols:5, startR:2, startC:0, startDir:[0,1], goalR:0, goalC:4,
   grid:[
    [".","#","#","\\","G"],
    [".","\\",".","\\","/"],
    [".","\\",".","#","."]
   ]
  },
  {
   rows:4, cols:5, startR:1, startC:0, startDir:[0,1], goalR:3, goalC:4,
   grid:[
    [".","\\",".","/","#"],
    [".","\\","#",".","."],
    [".","#","\\","\\","\\"],
    ["#","/","/",".","G"]
   ]
  }
 ];

 let lvl, grid;
 const cellSize=64;
 let ox=0, oy=0;

 function spawnCrystalBurst(gx, gy){
  const cols=["#00f0ff","#ffe600","#ff007a","#ffffff"];
  for(let i=0;i<36;i++){
   const ang=Math.random()*Math.PI*2;
   const spd=1.8+Math.random()*4.8;
   particles.push({
    x:gx, y:gy,
    vx:Math.cos(ang)*spd, vy:Math.sin(ang)*spd,
    life:1, color:cols[i%cols.length], size:3+Math.random()*4
   });
  }
 }

 function loadStage(){
  solved=false;
  lvl=LEVELS[stage-1];
  grid=lvl.grid.map(row=>[...row]);
  ox = (c.width - lvl.cols*cellSize)/2;
  oy = (c.height - lvl.rows*cellSize)/2;
  document.getElementById("pr-stage").innerText=`PRISM ${stage} / 3`;
  document.getElementById("pr-msg").innerText=`"거울을 돌려 마법 광선을 수정구(🔮)에 연결해 주세요, 레이디~ (${stage}단계)"`;
 }

 function traceBeam(){
  let r=lvl.startR, cPos=lvl.startC;
  let dr=lvl.startDir[0], dc=lvl.startDir[1];
  const points=[{x:ox-28, y:oy+r*cellSize+cellSize/2}];
  const visited=new Set();
  let hitGoal=false;

  while(r>=0 && r<lvl.rows && cPos>=0 && cPos<lvl.cols){
   const key=`${r},${cPos},${dr},${dc}`;
   if(visited.has(key))break;
   visited.add(key);

   const cx=ox+cPos*cellSize+cellSize/2;
   const cy=oy+r*cellSize+cellSize/2;
   points.push({x:cx, y:cy});

   const cell=grid[r][cPos];
   if(cell==="G"){hitGoal=true;break;}
   if(cell==="#"){break;}
   if(cell==="/"){
    const ndr=-dc, ndc=-dr;
    dr=ndr; dc=ndc;
   }else if(cell==="\\"){
    const ndr=dc, ndc=dr;
    dr=ndr; dc=ndc;
   }
   r+=dr; cPos+=dc;
  }

  if(!hitGoal && (r<0||r>=lvl.rows||cPos<0||cPos>=lvl.cols)){
   points.push({
    x:ox+cPos*cellSize+cellSize/2 - dc*16,
    y:oy+r*cellSize+cellSize/2 - dr*16
   });
  }
  return {points, hitGoal};
 }

 c.addEventListener("click",e=>{
  if(stopped||solved)return;
  const rect=c.getBoundingClientRect();
  const mx=(e.clientX-rect.left)*(c.width/rect.width);
  const my=(e.clientY-rect.top)*(c.height/rect.height);
  const col=Math.floor((mx-ox)/cellSize);
  const row=Math.floor((my-oy)/cellSize);
  if(row>=0&&row<lvl.rows&&col>=0&&col<lvl.cols){
   if(grid[row][col]==="/")grid[row][col]="\\";
   else if(grid[row][col]==="\\")grid[row][col]="/";

   const res=traceBeam();
   if(res.hitGoal){
    solved=true;
    spawnCrystalBurst(ox+lvl.goalC*cellSize+cellSize/2, oy+lvl.goalR*cellSize+cellSize/2);
    if(stage>=3){
     document.getElementById("pr-msg").innerText=`✦ "와아~ 완벽한 일루미네이션이죠? 제 무대는 언제나 이렇게 눈부셔야 하거든요~♪" ✦`;
     const id=setTimeout(()=>{if(!stopped)win();}, 900);
     timers.push(id);
    }else{
     document.getElementById("pr-msg").innerText=`✦ 연결 성공이에요, 레이디! 다음 프리즘 무대로 넘어가 볼까요?`;
     stage++;
     const id=setTimeout(()=>{if(!stopped)loadStage();}, 1100);
     timers.push(id);
    }
   }
  }
 });

 function render(){
  if(stopped)return;
  pulse+=0.1;
  ctx.clearRect(0,0,c.width,c.height);
  drawVelvetStage(ctx, c.width, c.height);

  for(let r=0;r<lvl.rows;r++){
   for(let col=0;col<lvl.cols;col++){
    const x=ox+col*cellSize, y=oy+r*cellSize;
    const cell=grid[r][col];
    ctx.fillStyle="#161320";
    ctx.strokeStyle="#3c344f";
    ctx.lineWidth=1.5;
    ctx.fillRect(x+2,y+2,cellSize-4,cellSize-4);
    ctx.strokeRect(x+2,y+2,cellSize-4,cellSize-4);

    if(cell==="#"){
     ctx.fillStyle="#2e1123";ctx.strokeStyle="#ff007a";
     ctx.fillRect(x+6,y+6,cellSize-12,cellSize-12);
     ctx.strokeRect(x+6,y+6,cellSize-12,cellSize-12);
     ctx.fillStyle="#ff007a";ctx.font="bold 18px sans-serif";ctx.textAlign="center";ctx.textBaseline="middle";
     ctx.fillText("✖", x+cellSize/2, y+cellSize/2);
    }else if(cell==="G"){
     ctx.fillStyle=solved?"rgba(255,230,0,0.42)":"rgba(255,0,122,0.2)";
     ctx.beginPath();ctx.arc(x+cellSize/2,y+cellSize/2,(solved?27:22)+Math.sin(pulse)*2,0,Math.PI*2);ctx.fill();
     ctx.font="28px sans-serif";ctx.textAlign="center";ctx.textBaseline="middle";
     ctx.fillText("🔮", x+cellSize/2, y+cellSize/2);
    }else if(cell==="/"||cell==="\\"){
     ctx.fillStyle="rgba(0,240,255,0.08)";
     ctx.fillRect(x+6,y+6,cellSize-12,cellSize-12);
     ctx.strokeStyle="#00f0ff";ctx.lineWidth=5;ctx.lineCap="round";
     ctx.beginPath();
     if(cell==="/"){
      ctx.moveTo(x+14, y+cellSize-14);
      ctx.lineTo(x+cellSize-14, y+14);
     }else{
      ctx.moveTo(x+14, y+14);
      ctx.lineTo(x+cellSize-14, y+cellSize-14);
     }
     ctx.stroke();
    }
   }
  }

  ctx.font="26px sans-serif";ctx.textAlign="center";ctx.textBaseline="middle";
  ctx.fillText("🪄", ox-34, oy+lvl.startR*cellSize+cellSize/2);

  const {points, hitGoal}=traceBeam();
  ctx.save();
  ctx.strokeStyle=hitGoal?"#ffe600":"#00f0ff";
  ctx.lineWidth=hitGoal?5:3.5;
  ctx.shadowColor=hitGoal?"#ffe600":"#00f0ff";
  ctx.shadowBlur=12;
  ctx.beginPath();
  points.forEach((pt,i)=>{if(i===0)ctx.moveTo(pt.x,pt.y);else ctx.lineTo(pt.x,pt.y);});
  ctx.stroke();
  ctx.restore();

  particles.forEach(pt=>{
   pt.x+=pt.vx; pt.y+=pt.vy; pt.life-=0.028;
   ctx.save();
   ctx.globalAlpha=Math.max(0,pt.life);
   ctx.fillStyle=pt.color;
   ctx.fillRect(pt.x,pt.y,pt.size,pt.size);
   ctx.restore();
  });
  particles=particles.filter(pt=>pt.life>0);

  rafId=requestAnimationFrame(render);
 }

 loadStage();
 rafId=requestAnimationFrame(render);
}

// =========================================
// ACT 06 // 초고교급 마술사의 비밀 : 실크햇 트릭
// =========================================

function magicianGame(){
 cleanupGame();
 document.getElementById("result").innerHTML="";
 const a=document.getElementById("gamearea");
 a.innerHTML=`
  <div style="display:flex;justify-content:space-between;max-width:680px;margin:0 auto 8px;font-weight:900;font-size:14px">
   <span id="mag-round" class="cyan">STAGE 1 / 4</span>
   <span id="mag-life" class="pink">LIFE : ♥♥♥</span>
  </div>
  <canvas id="magc" width="680" height="320"></canvas>
  <p id="mag-msg" class="yellow" style="font-weight:900;min-height:24px">"마지막 하이라이트예요, 레이디! 이 완벽한 트릭, 과연 간파하실 수 있을까요~?"</p>
  <button class="bigbtn" onclick="magicianGame()">RESTART SHOW</button>
 `;

 const c=document.getElementById("magc");
 const ctx=c.getContext("2d");

 let round=1, lives=3, hats=[], targetId=0, phase="IDLE", hoverIdx=-1;
 let particles=[], rafId=0, stopped=false, timers=[];

 function wait(ms, fn){
  const id=setTimeout(()=>{if(!stopped)fn();},ms);
  timers.push(id);
 }
 registerCleanup(()=>{
  stopped=true;
  cancelAnimationFrame(rafId);
  timers.forEach(clearTimeout);
 });

 const bgCards=Array.from({length:10},(_,i)=>({
  x:Math.random()*680,
  y:Math.random()*320,
  suit:["♠","♥","♦","♣"][i%4],
  spd:0.4+Math.random()*0.6
 }));

 function addSparkles(x,y,color,count=18){
  for(let i=0;i<count;i++){
   const ang=Math.random()*Math.PI*2;
   const spd=1.5+Math.random()*4;
   particles.push({
    x,y,vx:Math.cos(ang)*spd,vy:Math.sin(ang)*spd-1,
    life:1,color,size:3+Math.random()*4
   });
  }
 }

 function updateHUD(){
  const rEl=document.getElementById("mag-round");
  const lEl=document.getElementById("mag-life");
  if(rEl)rEl.innerText=`STAGE ${round} / 4`;
  if(lEl)lEl.innerText=`LIFE : ${"♥".repeat(lives)}${"♡".repeat(3-lives)}`;
 }

 function setMsg(txt, cls="yellow"){
  const m=document.getElementById("mag-msg");
  if(m){m.className=cls;m.innerText=txt;}
 }

 function setupRound(){
  updateHUD();
  const count = round <= 2 ? 3 : 4;
  const spacing = count === 3 ? 185 : 145;
  const startX = c.width/2 - ((count-1)*spacing)/2;

  hats = Array.from({length:count}, (_,i)=>({
   id:i, x:startX + i*spacing, y:205, lift:0, targetLift:62
  }));

  targetId = Math.floor(Math.random()*count);
  phase = "REVEAL";
  setMsg(`"진실의 토끼(🐇)가 어느 실크햇에 들어가는지 똑똑히 봐 주세요, 레이디~"`, "cyan");
  addSparkles(hats[targetId].x, hats[targetId].y+10, "#00f0ff", 22);

  wait(1350, ()=>{
   phase="COVER";
   hats.forEach(h=>h.targetLift=0);
   setMsg(`"자, 화려하게 섞어볼게요! 눈 떼지 말고 저만 바라봐 주셔야 해요?"`, "yellow");
   wait(500, ()=>runShuffle());
  });
 }

 function runShuffle(){
  phase="SHUFFLE";
  const swapsTotal = [0, 5, 7, 9, 12][round];
  const swapDuration = [0, 380, 300, 250, 210][round];
  let step=0;

  function nextSwap(){
   if(stopped)return;
   if(step>=swapsTotal){
    phase="CHOICE";
    setMsg(`"셔플 끝! 과연 진짜는 어디에 있을까요? 맞혀보세요, 레이디~"`, "pink");
    return;
   }

   let aIdx=Math.floor(Math.random()*hats.length);
   let bIdx=Math.floor(Math.random()*hats.length);
   while(bIdx===aIdx)bIdx=Math.floor(Math.random()*hats.length);

   const hatA=hats[aIdx], hatB=hats[bIdx];
   const ax0=hatA.x, bx0=hatB.x, ay0=205;
   const arcH=34 + Math.random()*18;
   const t0=performance.now();

   function animSwap(now){
    if(stopped)return;
    const p=Math.min(1, (now-t0)/swapDuration);
    const ease=p<0.5 ? 2*p*p : 1 - Math.pow(-2*p+2,2)/2;
    hatA.x = ax0 + (bx0-ax0)*ease;
    hatB.x = bx0 + (ax0-bx0)*ease;
    hatA.y = ay0 - Math.sin(p*Math.PI)*arcH;
    hatB.y = ay0 + Math.sin(p*Math.PI)*arcH*0.6;

    if(p<1){
     requestAnimationFrame(animSwap);
    }else{
     hatA.x=bx0; hatB.x=ax0;
     hatA.y=ay0; hatB.y=ay0;
     step++;
     wait(35, nextSwap);
    }
   }
   requestAnimationFrame(animSwap);
  }
  nextSwap();
 }

 function chooseHat(idx){
  if(phase!=="CHOICE")return;
  phase="RESULT";
  const chosen=hats[idx];
  chosen.targetLift=65;

  if(chosen.id===targetId){
   addSparkles(chosen.x, chosen.y, "#ffe600", 35);
   addSparkles(chosen.x, chosen.y, "#00f0ff", 25);

   if(round>=4){
    setMsg(`✦ "대단해요, 레이디! 하지만 진짜 속마음까지 간파당할 생각은 없답니다~♪" ✦`, "cyan");
    phase="OVER";
    wait(700, ()=>win());
   }else{
    setMsg(`✦ 정확해요, 레이디! 트릭을 완벽히 간파하셨네요~ 다음 라운드로 가볼까요?`, "cyan");
    round++;
    wait(1400, ()=>setupRound());
   }
  }else{
   lives--;
   updateHUD();
   const realHat=hats.find(h=>h.id===targetId);
   realHat.targetLift=65;
   addSparkles(chosen.x, chosen.y, "#ff007a", 20);

   if(lives<=0){
    phase="OVER";
    setMsg(`✖ "하하, 완전히 속으셨네요, 레이디!" (라이프 소진 - 다시 도전해 주세요!)`, "pink");
    document.getElementById("result").innerHTML=
     `<p class="pink" style="font-weight:900">✖ TRICKED! — RESTART SHOW 버튼으로 다시 도전해 주세요.</p>`;
   }else{
    setMsg(`✖ 아쉽네요, 거기가 아니에요! (남은 라이프: ${lives}) 다시 집중해 주세요!`, "pink");
    wait(1600, ()=>setupRound());
   }
  }
 }

 c.addEventListener("mousemove",e=>{
  const r=c.getBoundingClientRect();
  const mx=(e.clientX-r.left)*(c.width/r.width);
  const my=(e.clientY-r.top)*(c.height/r.height);
  hoverIdx=-1;
  if(phase==="CHOICE"){
   hats.forEach((h,i)=>{if(Math.abs(mx-h.x)<48 && my>110 && my<255)hoverIdx=i;});
  }
  c.style.cursor=hoverIdx!==-1?"pointer":"default";
 });

 c.addEventListener("click",e=>{
  if(phase!=="CHOICE")return;
  const r=c.getBoundingClientRect();
  const mx=(e.clientX-r.left)*(c.width/r.width);
  const my=(e.clientY-r.top)*(c.height/r.height);
  hats.forEach((h,i)=>{if(Math.abs(mx-h.x)<48 && my>110 && my<255)chooseHat(i);});
 });

 function drawSilkHat(h, index){
  h.lift += (h.targetLift - h.lift)*0.18;
  const hx=h.x, hy=h.y - h.lift;
  const isHover = (phase==="CHOICE" && hoverIdx===index);

  ctx.save();
  ctx.strokeStyle = isHover ? "#00f0ff" : "rgba(255,0,122,0.45)";
  ctx.lineWidth = isHover ? 3 : 1.5;
  ctx.beginPath();ctx.ellipse(hx, 240, 48, 12, 0, 0, Math.PI*2);ctx.stroke();
  ctx.restore();

  if(h.lift > 8){
   if(h.id === targetId){
    ctx.save();
    ctx.fillStyle="rgba(0,240,255,0.2)";
    ctx.beginPath();ctx.arc(hx, 218, 30, 0, Math.PI*2);ctx.fill();

    ctx.fillStyle="#ffffff";
    ctx.beginPath();ctx.ellipse(hx-10,192,6,16,-0.15,0,Math.PI*2);ctx.fill();
    ctx.beginPath();ctx.ellipse(hx+10,192,6,16,0.15,0,Math.PI*2);ctx.fill();
    ctx.fillStyle="#ff007a";
    ctx.beginPath();ctx.ellipse(hx-10,193,3,10,-0.15,0,Math.PI*2);ctx.fill();
    ctx.beginPath();ctx.ellipse(hx+10,193,3,10,0.15,0,Math.PI*2);ctx.fill();

    ctx.fillStyle="#ffffff";
    ctx.beginPath();ctx.arc(hx,216,18,0,Math.PI*2);ctx.fill();

    ctx.fillStyle="#ff007a";
    ctx.beginPath();ctx.arc(hx-6,214,2.8,0,Math.PI*2);ctx.fill();
    ctx.beginPath();ctx.arc(hx+6,214,2.8,0,Math.PI*2);ctx.fill();

    ctx.fillStyle="#00f0ff";
    ctx.font="bold 12px sans-serif";ctx.textAlign="center";
    ctx.fillText("✦ TRUTH ✦", hx, 252);
    ctx.restore();
   }else{
    ctx.save();
    ctx.fillStyle="#6e6880";ctx.font="bold 12px sans-serif";ctx.textAlign="center";
    ctx.fillText("EMPTY...", hx, 232);
    ctx.restore();
   }
  }

  ctx.save();
  const grad=ctx.createLinearGradient(hx-32,hy-60,hx+32,hy+20);
  grad.addColorStop(0,"#2a2438");grad.addColorStop(1,"#0d0b12");
  ctx.fillStyle=grad;
  ctx.strokeStyle=isHover?"#00f0ff":"#ff007a";
  ctx.lineWidth=isHover?3:2;

  ctx.beginPath();
  ctx.moveTo(hx-28, hy-58);ctx.lineTo(hx+28, hy-58);
  ctx.lineTo(hx+33, hy+15);ctx.lineTo(hx-33, hy+15);
  ctx.closePath();ctx.fill();ctx.stroke();

  ctx.fillStyle="#ff007a";ctx.fillRect(hx-32, hy+2, 64, 11);
  ctx.fillStyle="#ffe600";ctx.font="bold 14px sans-serif";ctx.textAlign="center";
  ctx.fillText("✦", hx, hy-22);

  ctx.fillStyle="#181522";
  ctx.beginPath();ctx.ellipse(hx, hy+16, 48, 10, 0, 0, Math.PI*2);ctx.fill();ctx.stroke();

  if(phase==="CHOICE"){
   ctx.fillStyle=isHover?"#00f0ff":"#f5f5f7";
   ctx.font="900 13px sans-serif";
   ctx.fillText(`[${index+1}]`, hx, hy-68);
  }
  ctx.restore();
 }

 function render(){
  if(stopped)return;
  ctx.clearRect(0,0,c.width,c.height);
  drawVelvetStage(ctx, c.width, c.height);

  bgCards.forEach(cd=>{
   cd.y -= cd.spd;
   if(cd.y < -20){cd.y=c.height+20;cd.x=50+Math.random()*(c.width-100);}
   ctx.save();
   ctx.globalAlpha=0.16;
   ctx.fillStyle=(cd.suit==="♥"||cd.suit==="♦")?"#ff007a":"#00f0ff";
   ctx.font="bold 22px serif";
   ctx.fillText(cd.suit, cd.x, cd.y);
   ctx.restore();
  });

  ctx.fillStyle="#181421";ctx.fillRect(28,235,c.width-56,85);
  ctx.strokeStyle="#ff007a";ctx.lineWidth=2;
  ctx.beginPath();ctx.moveTo(28,235);ctx.lineTo(c.width-28,235);ctx.stroke();

  hats.forEach((h,i)=>drawSilkHat(h,i));

  particles.forEach(p=>{
   p.x+=p.vx; p.y+=p.vy; p.vy+=0.08; p.life-=0.025;
   ctx.save();ctx.globalAlpha=Math.max(0,p.life);ctx.fillStyle=p.color;
   ctx.fillRect(p.x,p.y,p.size,p.size);ctx.restore();
  });
  particles=particles.filter(p=>p.life>0);

  rafId=requestAnimationFrame(render);
 }

 function onMagKey(e){
  if(phase!=="CHOICE")return;
  const num=parseInt(e.key,10);
  if(num>=1 && num<=hats.length)chooseHat(num-1);
 }
 window.addEventListener("keydown",onMagKey);
 registerCleanup(()=>window.removeEventListener("keydown",onMagKey));

 setupRound();
 rafId=requestAnimationFrame(render);
}

// =========================================
// INIT
// =========================================

home();
</script>
</body>
</html>
"""

game_html = game_html_template.replace(
    "__PORTRAIT_SRC__",
    json.dumps(portrait_src)
)

components.html(game_html, height=1450, scrolling=True)
