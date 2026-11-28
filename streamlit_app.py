import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="MEMORY FRAGMENTS // MONOPAD",
    page_icon="✦",
    layout="wide"
)

st.markdown("""
<style>
#MainMenu, footer, header {visibility:hidden;}
.stApp {background:#09090c;}
.block-container {padding:0 !important;max-width:100% !important;}
</style>
""", unsafe_allow_html=True)

game_html = r"""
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
 --pink-dim:#a3004e;
 --cyan:#00f0ff;
 --yellow:#ffe600;
 --dark:#09090c;
 --panel:#14131a;
 --card:#1d1b24;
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

/* Danganronpa Hazard Stripe */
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
.muted{color:#9d98aa;font-size:14px}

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
.badge.yellow-bg{background:var(--yellow)}

.grid{
 display:grid;
 grid-template-columns:repeat(auto-fit,minmax(230px,1fr));
 gap:14px;
}
.gamecard{
 background:linear-gradient(160deg,#201d29,#16141d);
 border:2px solid #383247;
 padding:18px;
 cursor:pointer;
 min-height:165px;
 position:relative;
 transition:.18s;
 clip-path:polygon(0 0, calc(100% - 14px) 0, 100% 14px, 100% 100%, 14px 100%, 0 calc(100% - 14px));
}
.gamecard:hover{
 border-color:var(--pink);
 transform:translateY(-4px);
 box-shadow:0 6px 0 var(--pink);
}
.gamecard.special{
 border-color:#683358;
 background:linear-gradient(155deg,#2a1628,#17131f);
}
.gamecard.special:hover{
 border-color:var(--cyan);
 box-shadow:0 6px 0 var(--cyan);
}
.cardnum{font-size:11px;font-weight:900;color:var(--cyan);letter-spacing:2px}
.cardtitle{font-size:20px;font-weight:900;margin:10px 0 8px}
.carddesc{font-size:13px;color:#b2adc0;line-height:1.55}
.restored-tag{
 position:absolute;top:12px;right:14px;
 font-size:10px;font-weight:900;
 background:var(--yellow);color:#09090c;
 padding:2px 7px;transform:skewX(-10deg);
}

#gamebox{
 background:#0e0d12;
 border:2px solid var(--pink);
 min-height:300px;
 padding:20px;
 text-align:center;
 margin:16px 0;
 position:relative;
 box-shadow:inset 0 0 25px rgba(255,0,122,0.12);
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

.card{
 display:inline-flex;justify-content:center;align-items:center;
 width:82px;height:102px;background:#221f2c;
 border:2px solid #4f4863;font-size:26px;margin:5px;
 cursor:pointer;user-select:none;transition:.15s;
 clip-path:polygon(8px 0,100% 0,100% calc(100% - 8px),calc(100% - 8px) 100%,0 100%,0 8px);
}
.card:hover{border-color:var(--cyan)}
.card.open{background:var(--pink);color:#09090c;border-color:var(--white);font-weight:900}
.card.matched{background:#15252b;color:var(--cyan);border-color:var(--cyan)}

.tile{
 width:72px;height:72px;
 background:linear-gradient(145deg,var(--pink),#c4005e);
 color:#fff;font-weight:900;font-size:24px;
 border:2px solid #09090c;
 display:flex;align-items:center;justify-content:center;
 cursor:pointer;
 text-shadow:1px 1px 0 #000;
}
.tile:hover{filter:brightness(1.15)}
.tile.empty{background:#181620;border:2px dashed #4a435c}
#puzzle{
 display:grid;grid-template-columns:repeat(4,72px);
 justify-content:center;gap:4px;margin:20px auto;
}

.fragments{
 display:grid;
 grid-template-columns:repeat(auto-fit,minmax(210px,1fr));
 gap:12px;
}
.fragment{
 padding:18px;
 border:1px solid #353042;
 background:#1a1822;
 min-height:155px;
 position:relative;
 clip-path:polygon(0 0, calc(100% - 12px) 0, 100% 12px, 100% 100%, 0 100%);
}
.fragment.unlocked{
 border:2px solid var(--pink);
 background:linear-gradient(160deg,#231826,#17151f);
}
.frag-icon{font-size:26px;margin-bottom:6px}
.fragment h3{font-size:17px;margin-bottom:6px}

.complete-box{
 background:linear-gradient(90deg, rgba(0,240,255,0.16), rgba(255,0,122,0.18));
 border:2px solid var(--cyan);
 padding:16px 20px;
 margin-bottom:16px;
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
  <span><span class="rec-dot"></span>MONOPAD OS // VER 2.7</span>
  <span id="header-progress">KOTODAMA : 0 / 7</span>
 </div>
 <div class="logo">MEMORY <span class="pink">FRAGMENTS</span></div>
 <div class="sub">ULTIMATE RECOLLECTION // TRUTH ARCHIVE SYSTEM</div>
 <nav>
  <button onclick="home()">HOME</button>
  <button onclick="selectGames()">TRUTH SELECT</button>
  <button onclick="archive()">KOTODAMA ARCHIVE</button>
 </nav>
</header>
<div id="screen"></div>
<footer>HOPE'S PEAK ARCHIVE // RECORD NO. 01 ~ 07 // NO MORE DESPAIR</footer>
</div>
<div class="hazard-bar"></div>

<script>
// =========================================
// MEMORY FRAGMENTS DATA (01 ~ 07)
// =========================================

const FRAGMENTS=[
 {
  title:"잔존 기록",
  tag:"RECORD 01 // RUNNER",
  desc:"멈추지 않는 발걸음. 절망의 장애물을 뛰어넘은 자만이 기록을 손에 넣는다.",
  short:"장애물 피하기",
  guide:"장애물을 피해 기록(150점)을 유지하세요.",
  icon:"▰"
 },
 {
  title:"순간 포착",
  tag:"RECORD 02 // REACTION",
  desc:"찰나의 모순을 꿰뚫는다! 놓친 진실은 두 번 다시 돌아오지 않는다.",
  short:"표적 격파하기",
  guide:"15초 동안 나타나는 코토다마 표적을 10개 쏘아 맞히세요.",
  icon:"◉"
 },
 {
  title:"순서의 잔상",
  tag:"RECORD 03 // SEQUENCE",
  desc:"익숙한 순서, 낯선 기억. 네 눈이 본 장면을 거짓 없이 재현하라.",
  short:"순서 기억하기",
  guide:"점등되는 신호의 순서를 기억해 5단계를 돌파하세요.",
  icon:"▣"
 },
 {
  title:"파편 수집",
  tag:"RECORD 04 // CATCH",
  desc:"무너지는 학원 속에서 흩어진 희망의 파편을 하나도 놓치지 말고 받아내라.",
  short:"파편 받아내기",
  guide:"떨어지는 기억의 파편을 20개 수집하세요.",
  icon:"✦"
 },
 {
  title:"잃어버린 짝",
  tag:"RECORD 05 // MEMORY",
  desc:"거짓 속에 감춰진 진실의 페어. 같은 문양의 기억이 두 개씩 존재한다.",
  short:"카드 짝맞추기",
  guide:"뒤집힌 카드 중 같은 문양 6쌍을 모두 찾으세요.",
  icon:"▤"
 },
 {
  title:"오류 정정",
  tag:"RECORD 06 // PUZZLE",
  desc:"뒤틀린 아카이브 데이터를 올바른 순서로 복원하여 진실에 도달한다.",
  short:"숫자 정렬하기",
  guide:"숫자 타일을 1부터 15까지 순서대로 정렬하세요.",
  icon:"⌘"
 },
 {
  title:"초고교급 마술사의 비밀",
  tag:"RECORD 07 // ULTIMATE MAGICIAN",
  desc:"\"트릭 따위가 아니야, 진짜 마법이라고!\" 화려한 실크햇 속에 숨겨진 진실의 토끼를 찾아내라.",
  short:"마술사의 모자 트릭 간파하기",
  guide:"셔플되는 실크햇 사이에서 마법의 토끼(🐇)가 숨은 모자를 4라운드 동안 간파하세요!",
  icon:"🎩",
  special:true
 }
];

const TOTAL = FRAGMENTS.length;
const SAVE_KEY = "memory_fragments_save_v1";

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

// =========================================
// CLEANUP MANAGER (타이머/루프/이벤트 누수 방지)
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
 if(confirm("모든 말탄환(기억의 파편) 기록을 초기화할까요?")){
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
// HOME
// =========================================

function home(){
 cleanupGame();
 updateHeaderCounter();
 const allClear = unlocked.length === TOTAL;

 document.getElementById("screen").innerHTML=`
 ${allClear ? `
 <div class="complete-box">
  <div class="badge cyan-bg">ALL TRUTH RESTORED</div>
  <h2 class="cyan" style="margin:6px 0">✦ 모든 기억의 파편(7/7)을 복구했습니다! ✦</h2>
  <div class="muted">절망의 기록을 넘어, 초고교급 마술사를 포함한 모든 아카이브가 완성되었습니다.</div>
 </div>` : ""}

 <div class="panel">
  <div class="badge">WELCOME TO MONOPAD</div>
  <h1>기억의 파편 : <span class="pink">재구축</span></h1>
  <p class="muted">일곱 개의 게임을 돌파하여 사라진 <span class="cyan">말탄환(KOTODAMA)</span>을 수집하세요.</p>
  <p class="yellow" style="font-weight:900">현재 복구된 기록 : ${unlocked.length} / ${TOTAL}</p>
  <button class="bigbtn" onclick="selectGames()">GAME START</button>
  <button onclick="archive()">ARCHIVE</button>
 </div>

 <div class="panel">
  <div class="badge cyan-bg">KOTODAMA LIST</div>
  <h2>RECOVERED DATA</h2>
  <div class="fragments">${FRAGMENTS.map((f,i)=>`
   <div class="fragment ${unlocked.includes(i)?'unlocked':''}">
    <div class="frag-icon ${unlocked.includes(i)?'pink':'muted'}">${unlocked.includes(i)?f.icon:"？"}</div>
    <h3>${unlocked.includes(i)?f.title:"LOCKED DATA"}</h3>
    <div class="muted">${unlocked.includes(i)?f.desc:"아직 복구되지 않은 기억입니다."}</div>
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
  <div class="badge">TRUTH SELECTION</div>
  <h1>GAME SELECT</h1>
  <p class="muted">원하는 기록을 선택해 클리어하면 해당 말탄환이 아카이브에 저장됩니다.</p>
  <div class="grid">${FRAGMENTS.map((f,i)=>`
   <div class="gamecard ${f.special?'special':''}" onclick="startGame(${i})">
    ${unlocked.includes(i)?'<span class="restored-tag">RESTORED</span>':''}
    <div class="cardnum">${f.tag}</div>
    <div class="cardtitle">${f.icon} ${f.title}</div>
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
  <h1>KOTODAMA ARCHIVE</h1>
  <div class="pink" style="font-weight:900">RESTORED DATA : ${unlocked.length} / ${TOTAL}</div>
  <p class="muted">획득한 기억의 파편은 브라우저에 영구 보관됩니다.</p>
 </div>
 <div class="fragments">${FRAGMENTS.map((f,i)=>`
  <div class="fragment ${unlocked.includes(i)?'unlocked':''}">
   <div class="frag-icon ${unlocked.includes(i)?'pink':'muted'}">${unlocked.includes(i)?f.icon:"[ DATA LOST ]"}</div>
   <h3>${unlocked.includes(i)?f.title:"기록 미복구"}</h3>
   <p class="muted">${unlocked.includes(i)?f.desc:"이 기억은 아직 잠겨 있습니다."}</p>
   ${unlocked.includes(i)?'<div class="yellow" style="font-weight:900">✦ RESTORED</div>':'<div class="muted">LOCKED</div>'}
  </div>`).join("")}
 </div>
 <br>
 <button class="bigbtn" onclick="selectGames()">GAME SELECT</button>
 <button onclick="home()">HOME</button>
 <button onclick="resetSave()" style="background:#901634;border-color:#ff004c;color:#fff">DATA RESET</button>`;
}

// =========================================
// GAME START & WIN
// =========================================

function startGame(i){
 cleanupGame();
 current=i;

 const f=FRAGMENTS[i];
 document.getElementById("screen").innerHTML=`
 <div class="panel">
  <div class="badge ${f.special?'cyan-bg':''}">${f.tag}</div>
  <h1>${f.icon} ${f.title}</h1>
  <div class="muted">${f.guide}</div>
  <div id="gamebox"><div id="gamearea"></div></div>
  <div id="result"></div>
  <button onclick="selectGames()">GAME SELECT</button>
  <button onclick="archive()">ARCHIVE</button>
 </div>`;

 if(i===0)runner();
 if(i===1)reaction();
 if(i===2)sequence();
 if(i===3)catchGame();
 if(i===4)memory();
 if(i===5)puzzle();
 if(i===6)magicianGame();
}

function win(){
 unlock(current);
 document.getElementById("result").innerHTML=`
 <div class="result-banner">
  <div class="ronpa-title">✦ 論破! MEMORY RESTORED ✦</div>
  <div class="cyan" style="font-weight:900;margin:8px 0;font-size:18px">${FRAGMENTS[current].icon} ${FRAGMENTS[current].title}</div>
  <button class="bigbtn" onclick="archive()">VIEW ARCHIVE</button>
  <button onclick="selectGames()">NEXT GAME</button>
 </div>`;
}

// =========================================
// 01 RUNNER
// =========================================

function runner(){
 cleanupGame();
 document.getElementById("result").innerHTML="";
 const a=document.getElementById("gamearea");
 a.innerHTML=`<p class="cyan">SPACE / ↑ / 화면 클릭 : 점프</p>
 <canvas id="c" width="700" height="220"></canvas>
 <p id="score" class="yellow" style="font-weight:900">SCORE : 0 / 150</p>
 <button class="bigbtn" onclick="runner()">RESTART</button>`;

 const c=document.getElementById("c"),ctx=c.getContext("2d");
 let player={x:60,y:170,w:26,h:30,vy:0};
 let obs=[],score=0,dead=false,ground=170,rafId=0;

 function jump(){if(!dead&&player.y>=ground)player.vy=-10.5;}
 c.addEventListener("click",jump);
 function key(e){
  if(e.code==="Space"||e.code==="ArrowUp"){e.preventDefault();jump();}
 }
 window.addEventListener("keydown",key);
 registerCleanup(()=>{
  dead=true;
  cancelAnimationFrame(rafId);
  window.removeEventListener("keydown",key);
 });

 function tick(){
  if(dead)return;
  ctx.clearRect(0,0,c.width,c.height);

  // grid bg
  ctx.strokeStyle="rgba(255,0,122,0.12)";
  for(let gx=0;gx<c.width;gx+=40){ctx.beginPath();ctx.moveTo(gx,0);ctx.lineTo(gx,c.height);ctx.stroke();}

  ctx.fillStyle="#ff007a";
  ctx.fillRect(0,ground+30,c.width,3);

  player.vy+=0.52;
  player.y+=player.vy;
  if(player.y>ground){player.y=ground;player.vy=0;}

  // player
  ctx.fillStyle="#00f0ff";
  ctx.fillRect(player.x,player.y,player.w,player.h);
  ctx.fillStyle="#09090c";
  ctx.fillRect(player.x+16,player.y+6,6,6);

  if(Math.random()<0.025 && (obs.length===0 || obs[obs.length-1].x < 540))
   obs.push({x:700,w:18,h:24+Math.random()*28});

  obs.forEach(o=>o.x-=5.2);
  obs=obs.filter(o=>o.x>-30);

  ctx.fillStyle="#ff007a";
  obs.forEach(o=>{
   ctx.fillRect(o.x,ground+30-o.h,o.w,o.h);
   if(player.x+player.w-2>o.x&&player.x+2<o.x+o.w&&
      player.y+player.h>ground+30-o.h){
    dead=true;
    document.getElementById("score").innerText="GAME OVER : "+score;
    if(score>=150)win();
    else document.getElementById("result").innerHTML=`<p class="pink" style="font-weight:900">✖ FAILED — 다시 도전하세요!</p>`;
   }
  });
  if(dead)return;

  score++;
  document.getElementById("score").innerText="SCORE : "+score+" / 150";
  if(score>=150){dead=true;win();return;}
  rafId=requestAnimationFrame(tick);
 }
 rafId=requestAnimationFrame(tick);
}

// =========================================
// 02 REACTION
// =========================================

function reaction(){
 cleanupGame();
 document.getElementById("result").innerHTML="";
 let a=document.getElementById("gamearea");
 a.innerHTML=`<p class="cyan">15초 동안 나타나는 코토다마 표적을 10개 명중시키세요.</p>
 <div id="reactbox" style="height:240px;position:relative;background:#191722;border:1px solid #3c364b;overflow:hidden"></div>
 <p id="rscore" class="yellow" style="font-weight:900">0 / 10</p>
 <p id="rtime">TIME : 15</p>
 <button onclick="reaction()" class="bigbtn">RESTART</button>`;

 let box=document.getElementById("reactbox"),score=0,time=15,target=null,ended=false;

 function spawn(){
  if(ended)return;
  if(target)target.remove();
  target=document.createElement("button");
  target.innerText="◎";
  target.style.cssText=
   `position:absolute;left:${Math.random()*78+6}%;top:${Math.random()*68+6}%;background:#ff007a;color:#fff;border:2px solid #00f0ff;font-size:22px;width:48px;height:48px;border-radius:50%;padding:0;clip-path:none`;
  target.onclick=()=>{
   if(ended)return;
   score++;
   document.getElementById("rscore").innerText=score+" / 10";
   if(score>=10){ended=true;clearInterval(timer);if(target)target.remove();win();}
   else spawn();
  };
  box.appendChild(target);
 }
 spawn();

 let timer=setInterval(()=>{
  time--;
  const rt=document.getElementById("rtime");
  if(rt)rt.innerText="TIME : "+time;
  if(time<=0){
   ended=true;
   clearInterval(timer);
   if(target)target.remove();
   if(score>=10)win();
   else document.getElementById("result").innerHTML=`<p class="pink" style="font-weight:900">✖ TIME OUT — 다시 도전하세요!</p>`;
  }
 },1000);
 registerCleanup(()=>clearInterval(timer));
}

// =========================================
// 03 SEQUENCE
// =========================================

function sequence(){
 cleanupGame();
 document.getElementById("result").innerHTML="";
 let a=document.getElementById("gamearea");
 a.innerHTML=`<p class="cyan">점등되는 순서를 기억하세요. 5단계를 성공하면 클리어!</p>
 <div id="seq" class="grid" style="grid-template-columns:repeat(2,1fr);max-width:300px;margin:14px auto">
 ${["A","B","C","D"].map(x=>`<button style="height:88px;font-size:26px" onclick="seqClick('${x}')">${x}</button>`).join("")}
 </div>
 <p id="seqstatus" class="yellow" style="font-weight:900">준비...</p>
 <button onclick="sequence()" class="bigbtn">RESTART</button>`;

 let pattern=[],step=0,level=1,showing=false,timers=[];
 function addTimer(id){timers.push(id);}
 registerCleanup(()=>{timers.forEach(id=>{clearInterval(id);clearTimeout(id);});});

 window.seqClick=(x)=>{
  if(showing)return;
  if(x!==pattern[step]){
   showing=true;
   document.getElementById("seqstatus").innerText="✖ 오답! 다시 시작합니다...";
   addTimer(setTimeout(sequence,800));
   return;
  }
  step++;
  if(step===pattern.length){
   if(level===5){showing=true;win();return;}
   level++;step=0;
   document.getElementById("seqstatus").innerText="✦ 성공! 다음 단계...";
   addTimer(setTimeout(next,700));
  }
 };

 function next(){
  pattern.push(["A","B","C","D"][Math.floor(Math.random()*4)]);
  showing=true;
  const st=document.getElementById("seqstatus");
  if(st)st.innerText="순서를 확인하세요!";

  let buttons=[...document.querySelectorAll("#seq button")];
  let idx=0;
  let t=setInterval(()=>{
   buttons.forEach(b=>{b.style.background="#211e2b";b.style.color="#f5f5f7";});
   if(idx>=pattern.length){
    clearInterval(t);
    showing=false;
    if(st)st.innerText="입력하세요! ("+level+" / 5)";
    return;
   }
   let b=buttons.find(b=>b.innerText===pattern[idx]);
   if(b){b.style.background="#ff007a";b.style.color="#09090c";}
   idx++;
  },600);
  addTimer(t);
 }
 next();
}

// =========================================
// 04 CATCH
// =========================================

function catchGame(){
 cleanupGame();
 document.getElementById("result").innerHTML="";
 let a=document.getElementById("gamearea");
 a.innerHTML=`<p class="cyan">마우스 / 터치 / 방향키로 20개의 파편을 받아내세요.</p>
 <canvas id="catchc" width="420" height="300"></canvas>
 <p id="catchscore" class="yellow" style="font-weight:900">0 / 20</p>
 <button onclick="catchGame()" class="bigbtn">RESTART</button>`;

 let c=document.getElementById("catchc"),ctx=c.getContext("2d");
 let basket={x:175,w:70},items=[],score=0,rafId=0,stopped=false,keys={};

 c.onmousemove=e=>{
  let r=c.getBoundingClientRect();
  basket.x=(e.clientX-r.left)*(c.width/r.width)-basket.w/2;
 };
 c.ontouchmove=e=>{
  e.preventDefault();
  let r=c.getBoundingClientRect();
  basket.x=(e.touches[0].clientX-r.left)*(c.width/r.width)-basket.w/2;
 };
 function kd(e){keys[e.code]=true;}
 function ku(e){keys[e.code]=false;}
 window.addEventListener("keydown",kd);
 window.addEventListener("keyup",ku);
 registerCleanup(()=>{
  stopped=true;cancelAnimationFrame(rafId);
  window.removeEventListener("keydown",kd);
  window.removeEventListener("keyup",ku);
 });

 function tick(){
  if(stopped)return;
  if(keys["ArrowLeft"])basket.x-=6;
  if(keys["ArrowRight"])basket.x+=6;
  basket.x=Math.max(0,Math.min(c.width-basket.w,basket.x));

  ctx.clearRect(0,0,c.width,c.height);
  ctx.fillStyle="#00f0ff";
  ctx.fillRect(basket.x,265,basket.w,14);

  if(Math.random()<0.045)items.push({x:10+Math.random()*(c.width-20),y:0});
  items.forEach(o=>o.y+=3.2);

  ctx.fillStyle="#ff007a";
  items.forEach(o=>{
   ctx.fillRect(o.x-6,o.y-6,12,12);
   if(o.y>=258&&o.y<=280&&o.x>=basket.x&&o.x<=basket.x+basket.w){
    score++;o.y=400;
   }
  });
  items=items.filter(o=>o.y<300);

  document.getElementById("catchscore").innerText=score+" / 20";
  if(score>=20){stopped=true;win();return;}
  rafId=requestAnimationFrame(tick);
 }
 rafId=requestAnimationFrame(tick);
}

// =========================================
// 05 MEMORY
// =========================================

function memory(){
 cleanupGame();
 document.getElementById("result").innerHTML="";
 let a=document.getElementById("gamearea");
 let symbols=["✦","♣","♥","♠","◎","♛"];
 let cards=[...symbols,...symbols].sort(()=>Math.random()-0.5);

 a.innerHTML=`<p class="cyan">짝이 맞는 카드 6쌍을 모두 찾아주세요.</p>
 <div id="memgrid" class="grid" style="grid-template-columns:repeat(4,minmax(70px,95px));justify-content:center"></div>
 <p id="memstatus" class="yellow" style="font-weight:900">짝 : 0 / 6</p>
 <button class="bigbtn" onclick="memory()">RESTART</button>`;

 let grid=document.getElementById("memgrid"),first=null,lock=false,matched=0;
 cards.forEach(x=>{
  let b=document.createElement("div");
  b.className="card";b.innerText="?";
  b.onclick=()=>{
   if(lock||b.classList.contains("matched")||b===first)return;
   b.innerText=x;b.classList.add("open");
   if(!first){first=b;return;}
   if(first.innerText===b.innerText){
    first.classList.add("matched");b.classList.add("matched");
    first=null;matched++;
    document.getElementById("memstatus").innerText="짝 : "+matched+" / 6";
    if(matched===6)win();
   }else{
    lock=true;let f=first;first=null;
    const t=setTimeout(()=>{
     f.innerText="?";b.innerText="?";
     f.classList.remove("open");b.classList.remove("open");
     lock=false;
    },650);
    registerCleanup(()=>clearTimeout(t));
   }
  };
  grid.appendChild(b);
 });
}

// =========================================
// 06 PUZZLE
// =========================================

function puzzle(){
 cleanupGame();
 document.getElementById("result").innerHTML="";
 let a=document.getElementById("gamearea");
 a.innerHTML=`<p class="cyan">숫자 타일을 1부터 15까지 순서대로 정렬하세요.</p>
 <div id="puzzle"></div>
 <p id="pstatus" class="yellow" style="font-weight:900">정렬하세요!</p>
 <button class="bigbtn" onclick="puzzle()">RESTART</button>`;

 let arr=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,0];
 for(let n=0;n<1000;n++){
  let z=arr.indexOf(0),opts=[];
  if(z%4>0)opts.push(z-1);
  if(z%4<3)opts.push(z+1);
  if(z>3)opts.push(z-4);
  if(z<12)opts.push(z+4);
  let k=opts[Math.floor(Math.random()*opts.length)];
  [arr[z],arr[k]]=[arr[k],arr[z]];
 }

 function draw(){
  let p=document.getElementById("puzzle");
  p.innerHTML="";
  arr.forEach((x,i)=>{
   let b=document.createElement("div");
   b.className="tile"+(x===0?" empty":"");
   b.innerText=x===0?"":x;
   b.onclick=()=>move(i);
   p.appendChild(b);
  });
 }
 function move(i){
  let z=arr.indexOf(0);
  if((Math.abs(z-i)===1&&Math.floor(z/4)===Math.floor(i/4))||Math.abs(z-i)===4){
   [arr[z],arr[i]]=[arr[i],arr[z]];
   draw();
   if(arr.every((x,j)=>x===((j+1)%16)))win();
  }
 }
 draw();
}

// =========================================
// 07 ULTIMATE MAGICIAN : 환상의 실크햇 트릭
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
  <p id="mag-msg" class="yellow" style="font-weight:900;min-height:24px">"응... 마술쇼 시작할게. 잘 지켜봐!"</p>
  <button class="bigbtn" onclick="magicianGame()">RESTART SHOW</button>
 `;

 const c=document.getElementById("magc");
 const ctx=c.getContext("2d");

 let round=1;          // 1 ~ 4
 let lives=3;
 let hats=[];
 let targetId=0;
 let phase="IDLE";     // REVEAL, COVER, SHUFFLE, CHOICE, RESULT, OVER
 let hoverIdx=-1;
 let particles=[];
 let rafId=0;
 let stopped=false;
 let timers=[];

 function wait(ms, fn){
  const id=setTimeout(()=>{if(!stopped)fn();},ms);
  timers.push(id);
 }
 registerCleanup(()=>{
  stopped=true;
  cancelAnimationFrame(rafId);
  timers.forEach(clearTimeout);
 });

 // 배경의 장식용 트럼프 카드
 const bgCards=Array.from({length:10},(_,i)=>({
  x:Math.random()*680,
  y:Math.random()*320,
  suit:["♠","♥","♦","♣"][i%4],
  spd:0.4+Math.random()*0.6,
  rot:Math.random()*Math.PI*2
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
   id:i,
   slot:i,
   x:startX + i*spacing,
   y:205,
   lift:0,        // 모자가 들린 높이 (0~65)
   targetLift:62,
   isSelected:false
  }));

  targetId = Math.floor(Math.random()*count);
  phase = "REVEAL";
  setMsg(`"진실의 마법 토끼(🐇)가 어느 모자에 들어가는지 똑똑히 봐 둬!"`, "cyan");
  addSparkles(hats[targetId].x, hats[targetId].y+10, "#00f0ff", 22);

  wait(1350, ()=>{
   phase="COVER";
   hats.forEach(h=>h.targetLift=0);
   setMsg(`"자, 이제 섞는다... 눈 떼지 마!"`, "yellow");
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
    setMsg(`"마법이 끝났어! 진실의 토끼는 어느 모자 아래에 있을까?"`, "pink");
    return;
   }

   // 서로 다른 두 모자 선택
   let aIdx=Math.floor(Math.random()*hats.length);
   let bIdx=Math.floor(Math.random()*hats.length);
   while(bIdx===aIdx)bIdx=Math.floor(Math.random()*hats.length);

   const hatA=hats[aIdx];
   const hatB=hats[bIdx];
   const ax0=hatA.x, bx0=hatB.x;
   const ay0=205;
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
    setMsg(`✦ "봤지?! 이게 진짜 초고교급 마술사의 마법이야!" ✦`, "cyan");
    phase="OVER";
    wait(700, ()=>win());
   }else{
    setMsg(`✦ 성공! 트릭을 간파했다! 다음 무대로 이동합니다!`, "cyan");
    round++;
    wait(1400, ()=>setupRound());
   }
  }else{
   lives--;
   updateHUD();
   // 진짜 위치도 함께 공개
   const realHat=hats.find(h=>h.id===targetId);
   realHat.targetLift=65;
   addSparkles(chosen.x, chosen.y, "#ff007a", 20);

   if(lives<=0){
    phase="OVER";
    setMsg(`✖ "아쉽네~ 완전히 속았어!" (라이프 소진 - 다시 도전하세요!)`, "pink");
    document.getElementById("result").innerHTML=
     `<p class="pink" style="font-weight:900">✖ TRICKED! — RESTART SHOW 버튼으로 다시 도전하세요.</p>`;
   }else{
    setMsg(`✖ 속았다! 여기가 아니야... (남은 라이프: ${lives}) 다시 집중해!`, "pink");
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
   hats.forEach((h,i)=>{
    if(Math.abs(mx-h.x)<48 && my>110 && my<255)hoverIdx=i;
   });
  }
  c.style.cursor=hoverIdx!==-1?"pointer":"default";
 });

 c.addEventListener("click",e=>{
  if(phase!=="CHOICE")return;
  const r=c.getBoundingClientRect();
  const mx=(e.clientX-r.left)*(c.width/r.width);
  const my=(e.clientY-r.top)*(c.height/r.height);
  hats.forEach((h,i)=>{
   if(Math.abs(mx-h.x)<48 && my>110 && my<255)chooseHat(i);
  });
 });

 function drawSilkHat(h, index){
  h.lift += (h.targetLift - h.lift)*0.18;
  const hx=h.x;
  const hy=h.y - h.lift;
  const isHover = (phase==="CHOICE" && hoverIdx===index);

  // 바닥 그림자 & 마법진
  ctx.save();
  ctx.strokeStyle = isHover ? "#00f0ff" : "rgba(255,0,122,0.45)";
  ctx.lineWidth = isHover ? 3 : 1.5;
  ctx.beginPath();
  ctx.ellipse(hx, 240, 48, 12, 0, 0, Math.PI*2);
  ctx.stroke();
  ctx.restore();

  // 숨겨진 토끼(또는 빈 공간) 그리기
  if(h.lift > 8){
   if(h.id === targetId){
    // 진실의 마법 토끼 (🐇 + 빛)
    ctx.save();
    ctx.fillStyle="rgba(0,240,255,0.2)";
    ctx.beginPath();
    ctx.arc(hx, 218, 30, 0, Math.PI*2);
    ctx.fill();

    // 토끼 귀
    ctx.fillStyle="#ffffff";
    ctx.beginPath();ctx.ellipse(hx-10,192,6,16,-0.15,0,Math.PI*2);ctx.fill();
    ctx.beginPath();ctx.ellipse(hx+10,192,6,16,0.15,0,Math.PI*2);ctx.fill();
    ctx.fillStyle="#ff007a";
    ctx.beginPath();ctx.ellipse(hx-10,193,3,10,-0.15,0,Math.PI*2);ctx.fill();
    ctx.beginPath();ctx.ellipse(hx+10,193,3,10,0.15,0,Math.PI*2);ctx.fill();
    // 토끼 얼굴
    ctx.fillStyle="#ffffff";
    ctx.beginPath();ctx.arc(hx,216,18,0,Math.PI*2);ctx.fill();
    // 눈
    ctx.fillStyle="#ff007a";
    ctx.beginPath();ctx.arc(hx-6,214,2.8,0,Math.PI*2);ctx.fill();
    ctx.beginPath();ctx.arc(hx+6,214,2.8,0,Math.PI*2);ctx.fill();
    // 라벨
    ctx.fillStyle="#00f0ff";
    ctx.font="bold 12px sans-serif";
    ctx.textAlign="center";
    ctx.fillText("✦ TRUTH ✦", hx, 252);
    ctx.restore();
   }else{
    ctx.save();
    ctx.fillStyle="#6e6880";
    ctx.font="bold 12px sans-serif";
    ctx.textAlign="center";
    ctx.fillText("EMPTY...", hx, 232);
    ctx.restore();
   }
  }

  // 실크햇 본체
  ctx.save();
  // 모자 기둥
  const grad=ctx.createLinearGradient(hx-32,hy-60,hx+32,hy+20);
  grad.addColorStop(0,"#2a2438");
  grad.addColorStop(1,"#0d0b12");
  ctx.fillStyle=grad;
  ctx.strokeStyle=isHover?"#00f0ff":"#ff007a";
  ctx.lineWidth=isHover?3:2;

  ctx.beginPath();
  ctx.moveTo(hx-28, hy-58);
  ctx.lineTo(hx+28, hy-58);
  ctx.lineTo(hx+33, hy+15);
  ctx.lineTo(hx-33, hy+15);
  ctx.closePath();
  ctx.fill();
  ctx.stroke();

  // 리본 띠
  ctx.fillStyle="#ff007a";
  ctx.fillRect(hx-32, hy+2, 64, 11);

  // 마술사 별 장식
  ctx.fillStyle="#ffe600";
  ctx.font="bold 14px sans-serif";
  ctx.textAlign="center";
  ctx.fillText("✦", hx, hy-22);

  // 모자 챙
  ctx.fillStyle="#181522";
  ctx.beginPath();
  ctx.ellipse(hx, hy+16, 48, 10, 0, 0, Math.PI*2);
  ctx.fill();
  ctx.stroke();

  // 선택 번호 표시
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

  // 무대 커튼 & 스포트라이트
  const bgGrad=ctx.createRadialGradient(c.width/2,120,30,c.width/2,160,360);
  bgGrad.addColorStop(0,"rgba(255,0,122,0.22)");
  bgGrad.addColorStop(1,"rgba(9,9,12,1)");
  ctx.fillStyle=bgGrad;
  ctx.fillRect(0,0,c.width,c.height);

  // 커튼 장식
  ctx.fillStyle="#3b0822";
  ctx.fillRect(0,0,34,c.height);
  ctx.fillRect(c.width-34,0,34,c.height);
  ctx.fillStyle="#ff007a";
  ctx.fillRect(34,0,3,c.height);
  ctx.fillRect(c.width-37,0,3,c.height);

  // 떠다니는 트럼프 문양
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

  // 무대 바닥
  ctx.fillStyle="#181421";
  ctx.fillRect(37,235,c.width-74,85);
  ctx.strokeStyle="#ff007a";
  ctx.lineWidth=2;
  ctx.beginPath();ctx.moveTo(37,235);ctx.lineTo(c.width-37,235);ctx.stroke();

  // 모자 그리기
  hats.forEach((h,i)=>drawSilkHat(h,i));

  // 파티클
  particles.forEach(p=>{
   p.x+=p.vx; p.y+=p.vy; p.vy+=0.08; p.life-=0.025;
   ctx.save();
   ctx.globalAlpha=Math.max(0,p.life);
   ctx.fillStyle=p.color;
   ctx.fillRect(p.x,p.y,p.size,p.size);
   ctx.restore();
  });
  particles=particles.filter(p=>p.life>0);

  rafId=requestAnimationFrame(render);
 }

 // 키보드 1~4로도 모자 선택 가능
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

components.html(game_html, height=1300, scrolling=True)
