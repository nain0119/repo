
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="MEMORY / ARCHIVE",
    page_icon="✦",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=IBM+Plex+Mono:wght@400;500;700&family=Noto+Sans+KR:wght@400;700;900&display=swap');

.stApp {
    background: #111111;
    color: #f5f5f5;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    display:none;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}

h1,h2,h3 {
    font-family: 'Black Han Sans', sans-serif !important;
}

hr {
    border-color: #333333;
}

</style>
""", unsafe_allow_html=True)

game_html = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">

<style>
@import url('https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=IBM+Plex+Mono:wght@400;700&family=Noto+Sans+KR:wght@400;700&display=swap');

* {
    box-sizing:border-box;
}

body {
    margin:0;
    background:#111;
    color:#f5f5f5;
    font-family:'Noto Sans KR',sans-serif;
}

:root {
    --pink:#ff3d78;
    --yellow:#ffe84a;
    --black:#111;
    --gray:#777;
}

.wrapper {
    max-width:1100px;
    margin:auto;
    padding:10px;
}

.header {
    border-top:4px solid var(--pink);
    border-bottom:1px solid #444;
    padding:15px 0;
    display:flex;
    justify-content:space-between;
    align-items:center;
    font-family:'IBM Plex Mono',monospace;
    font-size:11px;
    letter-spacing:2px;
}

.logo {
    color:var(--pink);
    font-weight:bold;
}

.nav {
    display:flex;
    gap:5px;
    margin-top:15px;
}

.nav button {
    flex:1;
    background:#171717;
    border:1px solid #333;
    color:white;
    padding:14px 5px;
    font-family:'IBM Plex Mono',monospace;
    cursor:pointer;
}

.nav button:hover {
    background:var(--pink);
}

.page {
    display:none;
}

.page.active {
    display:block;
}

.hero {
    padding:60px 0 45px;
    border-bottom:1px solid #444;
}

.label {
    font-family:'IBM Plex Mono',monospace;
    color:var(--pink);
    font-size:12px;
    letter-spacing:3px;
}

.hero h1 {
    font-family:'Black Han Sans',sans-serif;
    font-size:clamp(45px,8vw,90px);
    line-height:.95;
    margin:25px 0;
    letter-spacing:-2px;
}

.pink {
    color:var(--pink);
}

.subtitle {
    color:#999;
    font-size:13px;
}

.panel-grid {
    display:grid;
    grid-template-columns:repeat(3,1fr);
    gap:10px;
    margin-top:25px;
}

.panel {
    background:#191919;
    border:1px solid #383838;
    padding:25px;
    min-height:140px;
}

.panel-label {
    font-family:'IBM Plex Mono',monospace;
    color:var(--pink);
    font-size:11px;
    letter-spacing:2px;
}

.panel-title {
    font-size:22px;
    font-weight:900;
    margin-top:12px;
}

.panel-sub {
    color:#888;
    font-size:12px;
    margin-top:10px;
}

.sticker {
    display:inline-block;
    background:var(--yellow);
    color:black;
    padding:8px 12px;
    font-family:'IBM Plex Mono',monospace;
    font-size:11px;
    font-weight:bold;
    transform:rotate(-2deg);
    margin-top:20px;
}

.section {
    margin-top:45px;
}

.section-title {
    color:var(--pink);
    font-family:'IBM Plex Mono',monospace;
    font-size:12px;
    letter-spacing:3px;
    margin-bottom:15px;
}

.gamebox {
    background:#171717;
    border:1px solid #393939;
    padding:15px;
    margin-top:15px;
}

.game-hud {
    display:flex;
    justify-content:space-between;
    font-family:'IBM Plex Mono',monospace;
    font-size:12px;
    color:var(--pink);
    padding-bottom:12px;
}

canvas {
    display:block;
    width:100%;
    background:#111;
    border-bottom:3px solid var(--pink);
}

.game-message {
    text-align:center;
    padding:18px 10px;
    color:var(--yellow);
    font-family:'IBM Plex Mono',monospace;
    font-size:12px;
    min-height:50px;
}

.action-row {
    display:flex;
    gap:10px;
}

.action {
    flex:1;
    padding:14px;
    background:var(--pink);
    border:0;
    color:white;
    font-family:'IBM Plex Mono',monospace;
    font-weight:bold;
    cursor:pointer;
}

.action:hover {
    background:#ff6695;
}

.action.secondary {
    background:#222;
    border:1px solid #444;
}

.action.secondary:hover {
    background:#333;
}

.hint {
    text-align:center;
    color:#777;
    font-family:'IBM Plex Mono',monospace;
    font-size:10px;
    margin-top:12px;
}

.progressbox {
    background:#222;
    height:10px;
    margin-top:15px;
    overflow:hidden;
}

.progressbar {
    background:var(--pink);
    height:100%;
    width:0%;
    transition:width .3s;
}

.fragments {
    display:grid;
    grid-template-columns:repeat(3,1fr);
    gap:12px;
    margin-top:20px;
}

.fragment {
    background:#191919;
    border:1px solid #393939;
    padding:22px;
    min-height:180px;
    position:relative;
}

.fragment.locked {
    background:
        repeating-linear-gradient(
            135deg,
            #151515,
            #151515 10px,
            #1c1c1c 10px,
            #1c1c1c 20px
        );
    border-color:#333;
}

.fragment.open {
    border-top:4px solid var(--pink);
}

.fragment-number {
    color:var(--pink);
    font-family:'IBM Plex Mono',monospace;
    font-size:11px;
}

.fragment-name {
    font-weight:900;
    font-size:20px;
    margin-top:15px;
}

.fragment-status {
    color:#888;
    font-family:'IBM Plex Mono',monospace;
    font-size:11px;
    margin-top:20px;
}

.fragment.open .fragment-status {
    color:var(--pink);
}

.fragment-text {
    color:#aaa;
    font-size:13px;
    line-height:1.8;
    margin-top:20px;
    white-space:pre-wrap;
}

.footer {
    border-top:1px solid #393939;
    margin-top:50px;
    padding:20px 0;
    font-family:'IBM Plex Mono',monospace;
    font-size:10px;
    color:#666;
    letter-spacing:2px;
}

@media(max-width:700px) {

    .panel-grid,.fragments {
        grid-template-columns:1fr;
    }

    .header {
        font-size:9px;
    }

    .hero h1 {
        font-size:55px;
    }

    .nav button {
        font-size:10px;
    }
}

</style>
</head>

<body>

<div class="wrapper">

<div class="header">
    <div class="logo">✦ MEMORY / ARCHIVE</div>
    <div>DATA SYSTEM — 001</div>
    <div>UNOFFICIAL</div>
</div>

<div class="nav">
    <button onclick="showPage('home')">HOME</button>
    <button onclick="showPage('runner')">RUNNER</button>
    <button onclick="showPage('archive')">ARCHIVE</button>
</div>

<!-- HOME -->

<div id="home" class="page active">

<div class="hero">
    <div class="label">ARCHIVE PROJECT / MEMORY RECOVERY</div>

    <h1>
        MEMORY<br>
        <span class="pink">FRAGMENTS.</span>
    </h1>

    <div class="subtitle">
        잃어버린 기억을 수집하고, 손상된 기록을 복원하라.
    </div>

    <div class="sticker">
        YOUR MEMORIES ARE NOT COMPLETE.
    </div>
</div>

<div class="panel-grid">

    <div class="panel">
        <div class="panel-label">SYSTEM STATUS</div>
        <div class="panel-title">RECOVERY</div>
        <div class="panel-sub">MEMORY RESTORATION</div>
    </div>

    <div class="panel">
        <div class="panel-label">ARCHIVE ID</div>
        <div class="panel-title">001 — 003</div>
        <div class="panel-sub">TOTAL RECORDS</div>
    </div>

    <div class="panel">
        <div class="panel-label">ACCESS</div>
        <div class="panel-title">RESTRICTED</div>
        <div class="panel-sub">UNLOCK THROUGH PLAY</div>
    </div>

</div>

<div class="section">

    <div class="section-title">RESTORATION PROGRESS</div>

    <div id="homeCount">0 / 3 RECOVERED</div>

    <div class="progressbox">
        <div class="progressbar" id="homeProgress"></div>
    </div>

</div>

<div class="section">

    <button class="action" onclick="showPage('runner')">
        BEGIN RESTORATION →
    </button>

</div>

<div class="section">

    <div class="section-title">ARCHIVE PREVIEW</div>

    <div class="fragments" id="homeFragments"></div>

</div>

</div>

<!-- RUNNER -->

<div id="runner" class="page">

<div class="hero">

    <div class="label">ARCADE / MEMORY RECOVERY</div>

    <h1>
        MEMORY<br>
        <span class="pink">RUNNER.</span>
    </h1>

    <div class="subtitle">
        장애물을 피하고 기록을 복원하라.
    </div>

</div>

<div class="gamebox">

    <div class="game-hud">
        <span>MEMORY RUNNER</span>
        <span id="score">SCORE : 0000</span>
    </div>

    <canvas id="game" width="800" height="300"></canvas>

    <div id="gameMessage" class="game-message">
        START를 누르거나 SPACE로 시작
    </div>

    <div class="action-row">

        <button class="action" onclick="startGame()">
            START / RETRY
        </button>

        <button class="action secondary" onclick="jump()">
            JUMP
        </button>

    </div>

    <div class="hint">
        SPACE / ↑ / CLICK : JUMP
    </div>

</div>

<div class="section">

    <div class="section-title">MISSION</div>

    <div class="panel">

        <div class="panel-title">
            SURVIVE.
        </div>

        <div class="panel-sub">
            장애물을 피하며 점수를 획득하십시오.
            일정 점수에 도달하면 기억의 파편이 복원됩니다.
        </div>

    </div>

</div>

<div class="section">

    <div class="section-title">RECOVERY MILESTONES</div>

    <div class="panel-grid">

        <div class="panel">
            <div class="panel-label">150 POINTS</div>
            <div class="panel-title">FRAGMENT 01</div>
        </div>

        <div class="panel">
            <div class="panel-label">350 POINTS</div>
            <div class="panel-title">FRAGMENT 02</div>
        </div>

        <div class="panel">
            <div class="panel-label">600 POINTS</div>
            <div class="panel-title">FRAGMENT 03</div>
        </div>

    </div>

</div>

</div>

<!-- ARCHIVE -->

<div id="archive" class="page">

<div class="hero">

    <div class="label">DATABASE / RECOVERED DATA</div>

    <h1>
        MEMORY<br>
        <span class="pink">ARCHIVE.</span>
    </h1>

    <div class="subtitle">
        복원된 기억의 파편을 열람합니다.
    </div>

</div>

<div class="section">

    <div class="section-title">
        RECOVERED RECORDS
    </div>

    <div class="fragments" id="archiveFragments"></div>

</div>

</div>

<div class="footer">
    MEMORY / ARCHIVE — DATA RECOVERY PROJECT<br><br>
    SYSTEM VERSION 1.0 / END OF TRANSMISSION
</div>

</div>

<script>

// ====================================
// MEMORY DATA
// ====================================

const FRAGMENTS = [

    {
        name:"THE BEGINNING",
        subtitle:"기록의 시작",
        text:"첫 번째 기억의 내용이 들어갈 자리.",
        threshold:150
    },

    {
        name:"THE FALSE MEMORY",
        subtitle:"뒤틀린 기억",
        text:"두 번째 기억의 내용이 들어갈 자리.",
        threshold:350
    },

    {
        name:"THE LAST PIECE",
        subtitle:"마지막 파편",
        text:"마지막 기억의 내용이 들어갈 자리.",
        threshold:600
    }

];

// ====================================
// STATE
// ====================================

let unlocked = [false,false,false];

let score = 0;
let running = false;
let gameOver = false;
let frames = 0;
let speed = 5;
let obstacles = [];
let animation = null;

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

const ground = 262;

const player = {
    x:80,
    y:220,
    w:34,
    h:42,
    vy:0,
    grounded:true
};

// ====================================
// NAVIGATION
// ====================================

function showPage(name){

    document.querySelectorAll(".page")
    .forEach(p=>p.classList.remove("active"));

    document.getElementById(name)
    .classList.add("active");

    if(name==="runner" && !running){
        drawStatic();
    }
}

// ====================================
// ARCHIVE
// ====================================

function renderFragments(){

    let html = "";

    for(let i=0;i<3;i++){

        let f = FRAGMENTS[i];

        if(unlocked[i]){

            html += `
            <div class="fragment open">

                <div class="fragment-number">
                    RECORD 00${i+1} / RECOVERED
                </div>

                <div class="fragment-name">
                    ${f.name}
                </div>

                <div class="fragment-status">
                    ✦ ${f.subtitle}
                </div>

                <div class="fragment-text">
                    ${f.text}
                </div>

            </div>
            `;

        }else{

            html += `
            <div class="fragment locked">

                <div class="fragment-number">
                    RECORD 00${i+1} / RESTRICTED
                </div>

                <div class="fragment-name">
                    UNKNOWN DATA
                </div>

                <div class="fragment-status">
                    ▧ MEMORY CONTENT SEALED
                </div>

                <div class="fragment-text">
                    SCORE ${f.threshold} REQUIRED
                </div>

            </div>
            `;
        }

    }

    document.getElementById("archiveFragments")
    .innerHTML = html;

    document.getElementById("homeFragments")
    .innerHTML = html;

    let count = unlocked.filter(Boolean).length;

    document.getElementById("homeCount")
    .innerText = count + " / 3 RECOVERED";

    document.getElementById("homeProgress")
    .style.width = (count/3*100)+"%";

}

function checkFragments(){

    for(let i=0;i<FRAGMENTS.length;i++){

        if(score>=FRAGMENTS[i].threshold && !unlocked[i]){

            unlocked[i]=true;

            document.getElementById("gameMessage")
            .innerText =
            "✦ MEMORY FRAGMENT "+(i+1)+" RECOVERED";

            renderFragments();

        }

    }

}

// ====================================
// DRAW
// ====================================

function drawBackground(){

    ctx.fillStyle="#111";
    ctx.fillRect(0,0,canvas.width,canvas.height);

    // Grid

    ctx.strokeStyle="#252525";
    ctx.lineWidth=1;

    for(let i=0;i<canvas.width;i+=40){

        ctx.beginPath();
        ctx.moveTo(i,30);
        ctx.lineTo(i,ground);
        ctx.stroke();

    }

    // Decorative line

    ctx.fillStyle="#555";
    ctx.font="12px monospace";
    ctx.fillText("MEMORY / DATA RUN",20,20);

    // Ground

    ctx.fillStyle="#ff3d78";
    ctx.fillRect(0,ground,canvas.width,3);

}

function drawPlayer(){

    ctx.fillStyle="#ff3d78";

    ctx.fillRect(
        player.x,
        player.y,
        player.w,
        player.h
    );

    ctx.fillStyle="#fff";

    ctx.fillRect(
        player.x+22,
        player.y+8,
        5,
        5
    );

}

function drawObstacle(o){

    ctx.fillStyle="#ffe84a";

    ctx.fillRect(
        o.x,
        o.y,
        o.w,
        o.h
    );

    ctx.fillStyle="#111";

    ctx.fillRect(
        o.x+5,
        o.y+5,
        5,
        5
    );

}

function drawStatic(){

    drawBackground();
    drawPlayer();

}

// ====================================
// GAME
// ====================================

function startGame(){

    cancelAnimationFrame(animation);

    running=true;
    gameOver=false;
    score=0;
    speed=5;
    frames=0;
    obstacles=[];

    player.y=ground-player.h;
    player.vy=0;
    player.grounded=true;

    document.getElementById("gameMessage")
    .innerText="RUN! AVOID THE DATA BLOCKS.";

    loop();

}

function jump(){

    if(!running){

        if(gameOver){
            return;
        }

        startGame();

    }

    if(player.grounded){

        player.vy=-13;
        player.grounded=false;

    }

}

function endGame(){

    running=false;
    gameOver=true;

    cancelAnimationFrame(animation);

    document.getElementById("gameMessage")
    .innerText =
    "SYSTEM ERROR / SCORE : "+score+" / RETRY";

}

function loop(){

    if(!running){
        return;
    }

    drawBackground();

    frames++;

    score++;

    speed=5+Math.min(score/250,4);

    // Gravity

    player.vy+=0.65;
    player.y+=player.vy;

    if(player.y>=ground-player.h){

        player.y=ground-player.h;
        player.vy=0;
        player.grounded=true;

    }

    // Obstacles

    if(frames%Math.floor(Math.random()*45+65)===0){

        obstacles.push({

            x:canvas.width,
            y:ground-35,
            w:24,
            h:35

        });

    }

    for(let o of obstacles){

        o.x-=speed;

    }

    obstacles=obstacles.filter(o=>o.x+o.w>0);

    // Collision

    for(let o of obstacles){

        if(

            player.x+player.w-5>o.x &&
            player.x+5<o.x+o.w &&
            player.y+player.h>o.y &&
            player.y<o.y+o.h

        ){

            endGame();
            return;

        }

    }

    drawPlayer();

    for(let o of obstacles){

        drawObstacle(o);

    }

    document.getElementById("score")
    .innerText="SCORE : "+String(score).padStart(4,"0");

    checkFragments();

    animation=requestAnimationFrame(loop);

}

// ====================================
// INPUT
// ====================================

document.addEventListener("keydown",function(e){

    if(e.code==="Space" || e.code==="ArrowUp"){

        e.preventDefault();

        if(document.getElementById("runner")
        .classList.contains("active")){

            jump();

        }

    }

});

canvas.addEventListener("click",jump);

canvas.addEventListener("touchstart",function(e){

    e.preventDefault();
    jump();

});

renderFragments();
drawStatic();

</script>

</body>
</html>
"""

components.html(game_html, height=1600, scrolling=True)
