
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="MEMORY FRAGMENTS",
    page_icon="✦",
    layout="wide"
)

st.markdown("""
<style>
#MainMenu, footer, header {visibility:hidden;}
.stApp {background:#111114;}
.block-container {padding:0 !important;max-width:100% !important;}
</style>
""", unsafe_allow_html=True)

game_html = r"""
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
*{box-sizing:border-box}
body{
 margin:0;background:#111114;color:#eee;
 font-family:Arial,'Malgun Gothic',sans-serif;
}
:root{
 --pink:#ff4c91;--dark:#111114;--gray:#29272d;
 --yellow:#ffe56b;--white:#eee;
}
#app{max-width:1000px;margin:auto;padding:25px}
header{
 border-bottom:3px solid var(--pink);
 padding:12px 0 20px;margin-bottom:25px;
}
.logo{font-size:30px;font-weight:900;letter-spacing:3px}
.sub{color:var(--pink);font-size:12px;letter-spacing:4px;margin-top:5px}
nav{display:flex;gap:8px;margin-top:20px;flex-wrap:wrap}
button{
 background:#242228;border:1px solid #555;color:#eee;
 padding:12px 16px;font-weight:bold;cursor:pointer;
 transition:.15s;
}
button:hover{background:var(--pink);color:#111;border-color:var(--pink)}
button:disabled{opacity:.35;cursor:not-allowed}
.panel{
 background:#1b191f;border:1px solid #39353d;
 padding:24px;margin:16px 0;
}
h1,h2,h3{margin-top:0}
h1{font-size:26px}
.pink{color:var(--pink)}
.yellow{color:var(--yellow)}
.muted{color:#999}
.grid{
 display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));
 gap:12px;
}
.gamecard{
 background:#242228;border:1px solid #444;padding:18px;
 cursor:pointer;min-height:150px;
}
.gamecard:hover{border:1px solid var(--pink);transform:translateY(-2px)}
.cardnum{font-size:12px;color:var(--pink);letter-spacing:2px}
.cardtitle{font-size:19px;font-weight:bold;margin:12px 0}
.carddesc{font-size:13px;color:#aaa;line-height:1.6}
#screen{margin-top:20px}
#gamebox{
 background:#17151b;border:1px solid var(--pink);
 min-height:300px;padding:20px;text-align:center;
}
canvas{
 background:#111114;border:1px solid #49434d;
 max-width:100%;touch-action:none;
}
.bigbtn{background:var(--pink);color:#111;margin:5px}
.result{font-size:20px;color:var(--yellow);padding:15px}
.card{
 display:inline-flex;justify-content:center;align-items:center;
 width:85px;height:105px;background:#29272d;
 border:1px solid #555;font-size:24px;margin:5px;
 cursor:pointer;user-select:none;
}
.card.open{background:var(--pink);color:#111}
.card.matched{background:#39343d;border-color:var(--yellow)}
.tile{
 width:72px;height:72px;background:var(--pink);color:#111;
 font-weight:bold;font-size:24px;border:2px solid #111;
 display:flex;align-items:center;justify-content:center;cursor:pointer;
}
.tile.empty{background:#242228;border:1px dashed #555}
#puzzle{
 display:grid;grid-template-columns:repeat(4,72px);
 justify-content:center;gap:4px;margin:20px auto;
}
.fragments{
 display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));
 gap:12px;
}
.fragment{
 padding:18px;border:1px solid #45414a;background:#242228;
 min-height:145px;
}
.fragment.unlocked{border-color:var(--pink)}
.fragment h3{font-size:16px}
footer{color:#666;text-align:center;padding:30px;font-size:11px}
</style>
</head>
<body>
<div id="app">
<header>
 <div class="logo">MEMORY <span class="pink">FRAGMENTS</span></div>
 <div class="sub">RECOLLECTION / ARCHIVE SYSTEM</div>
 <nav>
  <button onclick="home()">HOME</button>
  <button onclick="selectGames()">GAME SELECT</button>
  <button onclick="archive()">ARCHIVE</button>
 </nav>
</header>
<div id="screen"></div>
<footer>MEMORY FRAGMENTS // RECORD NO. 06</footer>
</div>

<script>

// =========================================
// MEMORY FRAGMENTS
// =========================================

const FRAGMENTS=[
 {title:"잔존 기록",desc:"멈추지 않는 발걸음. 그곳에는 아직 기록이 남아 있다.",icon:"▰"},
 {title:"순간 포착",desc:"찰나의 순간을 붙잡는다. 놓친 것은 되돌아오지 않는다.",icon:"◉"},
 {title:"순서의 잔상",desc:"익숙한 순서, 낯선 기억. 이것은 정말 처음 보는 장면일까?",icon:"▣"},
 {title:"파편 수집",desc:"흩어진 조각을 모으다 보면 무엇이 남게 될까.",icon:"✦"},
 {title:"잃어버린 짝",desc:"같은 모양의 기록이 두 개씩 존재한다.",icon:"▤"},
 {title:"오류 정정",desc:"잘못된 순서를 바로잡아 원래의 기록을 복구한다.",icon:"⌘"}
];

// =========================================
// PERMANENT SAVE SYSTEM
// =========================================

const SAVE_KEY="memory_fragments_save_v1";

function loadSave(){
 try{
  const saved=JSON.parse(localStorage.getItem(SAVE_KEY));
  if(saved&&Array.isArray(saved.unlocked)){
   return saved.unlocked.filter(x=>Number.isInteger(x)&&x>=0&&x<6);
  }
 }catch(e){
  console.log("Save load failed",e);
 }
 return [];
}

let unlocked=loadSave();
let current=0;
let gameActive=false;

function saveData(){
 try{
  localStorage.setItem(SAVE_KEY,JSON.stringify({
   unlocked:unlocked,
   updatedAt:new Date().toISOString()
  }));
 }catch(e){
  console.log("Save failed",e);
  alert("저장에 실패했어. 브라우저 저장소 접근이 제한됐을 수 있어.");
 }
}

function resetSave(){
 if(confirm("모든 기억의 파편 기록을 초기화할까?")){
  unlocked=[];
  saveData();
  home();
 }
}

function unlock(i){
 if(!unlocked.includes(i)){
  unlocked.push(i);
  unlocked.sort();
  saveData();
 }
}

// =========================================
// HOME
// =========================================

function home(){
 document.getElementById("screen").innerHTML=`
 <div class="panel">
 <div class="pink">WELCOME TO THE ARCHIVE</div>
 <h1>기억의 파편</h1>
 <p class="muted">여섯 개의 기록을 수집해 기억을 복구하세요.</p>
 <p class="yellow">현재 복구된 기록 : ${unlocked.length} / 6</p>
 <button class="bigbtn" onclick="selectGames()">START</button>
 <button onclick="archive()">ARCHIVE</button>
 </div>
 <div class="panel">
 <h2>RECOVERED DATA</h2>
 <div class="fragments">${FRAGMENTS.map((f,i)=>`
 <div class="fragment ${unlocked.includes(i)?'unlocked':''}">
 <div class="pink">${unlocked.includes(i)?f.icon:"???"}</div>
 <h3>${unlocked.includes(i)?f.title:"LOCKED"}</h3>
 <div class="muted">${unlocked.includes(i)?f.desc:"기록이 복구되지 않았습니다."}</div>
 </div>`).join("")}</div>
 </div>`;
}

// =========================================
// GAME SELECT
// =========================================

function selectGames(){
 document.getElementById("screen").innerHTML=`
 <h1>GAME SELECT</h1>
 <p class="muted">각 게임을 클리어하면 기억의 파편이 복구됩니다.</p>
 <div class="grid">${FRAGMENTS.map((f,i)=>`
 <div class="gamecard" onclick="startGame(${i})">
 <div class="cardnum">RECORD 0${i+1} ${unlocked.includes(i)?" / RESTORED":""}</div>
 <div class="cardtitle">${f.title}</div>
 <div class="carddesc">${["장애물 피하기","표적 클릭하기","순서 기억하기","파편 잡기","카드 짝맞추기","숫자 정렬하기"][i]}</div>
 </div>`).join("")}</div>`;
}

// =========================================
// ARCHIVE
// =========================================

function archive(){
 document.getElementById("screen").innerHTML=`
 <div class="panel">
 <h1>ARCHIVE</h1>
 <div class="pink">RESTORED DATA : ${unlocked.length}/6</div>
 <p class="muted">저장된 기록은 브라우저에 보관됩니다.</p>
 </div>
 <div class="fragments">${FRAGMENTS.map((f,i)=>`
 <div class="fragment ${unlocked.includes(i)?'unlocked':''}">
 <div class="pink">${unlocked.includes(i)?f.icon:"[ DATA LOST ]"}</div>
 <h3>${unlocked.includes(i)?f.title:"기록 미복구"}</h3>
 <p class="muted">${unlocked.includes(i)?f.desc:"이 기록은 잠겨 있습니다."}</p>
 ${unlocked.includes(i)?'<div class="yellow">RESTORED</div>':'<div>LOCKED</div>'}
 </div>`).join("")}</div>
 <br>
 <button onclick="selectGames()">GAME SELECT</button>
 <button onclick="home()">HOME</button>
 <button onclick="resetSave()" style="background:#aa263e;color:white">DATA RESET</button>`;
}

// =========================================
// GAME START
// =========================================

function startGame(i){
 current=i;
 gameActive=false;

 const s=document.getElementById("screen");
 s.innerHTML=`<div class="panel">
 <div class="pink">RECORD 0${i+1}</div>
 <h1>${FRAGMENTS[i].title}</h1>
 <div class="muted">${["장애물을 피해 기록을 유지하세요.","나타나는 표적을 빠르게 클릭하세요.","색상의 순서를 기억하세요.","떨어지는 파편을 받아내세요.","같은 그림을 찾아 짝을 맞추세요.","숫자 타일을 순서대로 정렬하세요."][i]}</div>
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
}

function win(){
 unlock(current);
 document.getElementById("result").innerHTML=
 `<div class="result">✦ MEMORY RESTORED ✦<br>
 <span class="pink">${FRAGMENTS[current].title}</span>
 <br><button class="bigbtn" onclick="archive()">VIEW ARCHIVE</button>
 <button onclick="selectGames()">NEXT GAME</button></div>`;
 gameActive=false;
}

// =========================================
// 01 RUNNER
// =========================================

function runner(){
 const a=document.getElementById("gamearea");
 a.innerHTML=`<p>SPACE / ↑ / 클릭 : 점프</p>
 <canvas id="c" width="700" height="220"></canvas>
 <p id="score">SCORE : 0 / 150</p>
 <button class="bigbtn" onclick="runner()">RESTART</button>`;

 const c=document.getElementById("c"),ctx=c.getContext("2d");
 let player={x:60,y:170,w:25,h:30,vy:0};
 let obs=[],score=0,dead=false,ground=170;

 function jump(){if(player.y>=ground)player.vy=-10;}
 c.addEventListener("click",jump);

 function key(e){
  if(e.code==="Space"||e.code==="ArrowUp"){
   e.preventDefault();jump();
  }
 }
 window.addEventListener("keydown",key);

 function tick(){
  if(dead)return;

  ctx.clearRect(0,0,c.width,c.height);
  ctx.fillStyle="#ff4c91";
  ctx.fillRect(0,ground+30,c.width,2);

  player.vy+=0.5;
  player.y+=player.vy;

  if(player.y>ground){
   player.y=ground;player.vy=0;
  }

  ctx.fillStyle="#ff4c91";
  ctx.fillRect(player.x,player.y,player.w,player.h);

  if(Math.random()<0.025)
   obs.push({x:700,w:18,h:25+Math.random()*30});

  obs.forEach(o=>o.x-=5);
  obs=obs.filter(o=>o.x>-30);

  ctx.fillStyle="#ffe56b";

  obs.forEach(o=>{
   ctx.fillRect(o.x,ground+30-o.h,o.w,o.h);

   if(player.x+player.w>o.x&&player.x<o.x+o.w&&
      player.y+player.h>ground+30-o.h){
    dead=true;
    document.getElementById("score").innerText="GAME OVER : "+score;

    if(score>=150)win();
    else document.getElementById("result").innerHTML=
     `<p class="pink">FAILED — 다시 도전해봐.</p>`;
   }
  });

  if(dead)return;

  score++;
  document.getElementById("score").innerText="SCORE : "+score+" / 150";

  if(score>=150){
   dead=true;win();return;
  }

  requestAnimationFrame(tick);
 }
 tick();
}

// =========================================
// 02 REACTION
// =========================================

function reaction(){
 let a=document.getElementById("gamearea");

 a.innerHTML=`<p>15초 동안 나타나는 표적을 10개 맞히세요.</p>
 <div id="reactbox" style="height:230px;position:relative;background:#242228;overflow:hidden"></div>
 <p id="rscore">0 / 10</p>
 <p id="rtime">TIME : 15</p>
 <button onclick="reaction()" class="bigbtn">RESTART</button>`;

 let box=document.getElementById("reactbox"),score=0,time=15;
 let target;

 function spawn(){
  if(target)target.remove();

  target=document.createElement("button");
  target.innerText="✦";
  target.style.cssText=
   `position:absolute;left:${Math.random()*80+5}%;top:${Math.random()*70+5}%;background:#ff4c91;color:#111;font-size:20px;width:45px;height:45px;border-radius:50%`;

  target.onclick=()=>{
   score++;
   document.getElementById("rscore").innerText=score+" / 10";

   if(score>=10){
    clearInterval(timer);win();
   }else spawn();
  };

  box.appendChild(target);
 }

 spawn();

 let timer=setInterval(()=>{
  time--;
  document.getElementById("rtime").innerText="TIME : "+time;

  if(time<=0){
   clearInterval(timer);
   if(score>=10)win();
   else document.getElementById("result").innerHTML="<p class=pink>TIME OUT</p>";
  }
 },1000);
}

// =========================================
// 03 SEQUENCE
// =========================================

function sequence(){
 let a=document.getElementById("gamearea");

 a.innerHTML=`<p>점등되는 순서를 기억하세요. 5단계를 성공하면 클리어.</p>
 <div id="seq" class="grid" style="grid-template-columns:repeat(2,1fr);max-width:300px;margin:auto">
 ${["A","B","C","D"].map(x=>`<button style="height:90px;font-size:25px" onclick="seqClick('${x}')">${x}</button>`).join("")}
 </div>
 <p id="seqstatus">준비...</p>
 <button onclick="sequence()" class="bigbtn">RESTART</button>`;

 let pattern=[],step=0,level=1,showing=false;

 window.seqClick=(x)=>{
  if(showing)return;

  if(x!==pattern[step]){
   document.getElementById("seqstatus").innerText="실패! 다시 시작하세요.";
   sequence();return;
  }

  step++;

  if(step===pattern.length){
   if(level===5){win();return;}

   level++;step=0;
   document.getElementById("seqstatus").innerText="성공! 다음 단계.";
   setTimeout(next,700);
  }
 };

 function next(){
  pattern.push(["A","B","C","D"][Math.floor(Math.random()*4)]);
  showing=true;

  document.getElementById("seqstatus").innerText="순서를 확인하세요!";

  let buttons=[...document.querySelectorAll("#seq button")];
  let idx=0;

  let t=setInterval(()=>{
   buttons.forEach(b=>b.style.background="#242228");

   if(idx>=pattern.length){
    clearInterval(t);
    showing=false;
    document.getElementById("seqstatus").innerText="입력하세요! ("+level+"/5)";
    return;
   }

   let b=buttons.find(b=>b.innerText===pattern[idx]);
   b.style.background="#ff4c91";
   idx++;
  },600);
 }

 next();
}

// =========================================
// 04 CATCH
// =========================================

function catchGame(){
 let a=document.getElementById("gamearea");

 a.innerHTML=`<p>20개의 파편을 잡으면 클리어.</p>
 <canvas id="catchc" width="400" height="300"></canvas>
 <p id="catchscore">0 / 20</p>
 <button onclick="catchGame()" class="bigbtn">RESTART</button>`;

 let c=document.getElementById("catchc"),ctx=c.getContext("2d");
 let basket={x:170,w:60},items=[],score=0;

 c.onmousemove=e=>{
  let r=c.getBoundingClientRect();
  basket.x=(e.clientX-r.left)*(c.width/r.width)-basket.w/2;
 };

 c.ontouchmove=e=>{
  e.preventDefault();
  let r=c.getBoundingClientRect();
  basket.x=(e.touches[0].clientX-r.left)*(c.width/r.width)-basket.w/2;
 };

 function tick(){
  ctx.clearRect(0,0,c.width,c.height);

  ctx.fillStyle="#ff4c91";
  ctx.fillRect(basket.x,265,basket.w,15);

  if(Math.random()<0.04)items.push({x:Math.random()*380,y:0});

  items.forEach(o=>o.y+=3);
  ctx.fillStyle="#ffe56b";

  items.forEach(o=>{
   ctx.fillRect(o.x,o.y,10,10);

   if(o.y>=255&&o.x>=basket.x&&o.x<=basket.x+basket.w){
    score++;o.y=400;
   }
  });

  items=items.filter(o=>o.y<300);

  document.getElementById("catchscore").innerText=score+" / 20";

  if(score>=20){win();return;}

  requestAnimationFrame(tick);
 }

 tick();
}

// =========================================
// 05 MEMORY
// =========================================

function memory(){
 let a=document.getElementById("gamearea");
 let symbols=["✦","♣","♥","◆","♠","☼"];
 let cards=[...symbols,...symbols].sort(()=>Math.random()-0.5);

 a.innerHTML=`<p>짝이 맞는 카드 6쌍을 모두 찾아주세요.</p>
 <div id="memgrid" class="grid" style="grid-template-columns:repeat(4,1fr)"></div>
 <p id="memstatus">짝 : 0 / 6</p>
 <button class="bigbtn" onclick="memory()">RESTART</button>`;

 let grid=document.getElementById("memgrid"),first=null,lock=false,matched=0;

 cards.forEach((x,i)=>{
  let b=document.createElement("div");
  b.className="card";b.innerText="?";

  b.onclick=()=>{
   if(lock||b.classList.contains("matched")||b===first)return;

   b.innerText=x;b.classList.add("open");

   if(!first){
    first=b;return;
   }

   if(first.innerText===b.innerText){
    first.classList.add("matched");
    b.classList.add("matched");
    first=null;matched++;

    document.getElementById("memstatus").innerText="짝 : "+matched+" / 6";

    if(matched===6)win();
   }else{
    lock=true;let f=first;first=null;

    setTimeout(()=>{
     f.innerText="?";b.innerText="?";
     f.classList.remove("open");
     b.classList.remove("open");
     lock=false;
    },700);
   }
  };

  grid.appendChild(b);
 });
}

// =========================================
// 06 PUZZLE
// =========================================

function puzzle(){
 let a=document.getElementById("gamearea");

 a.innerHTML=`<p>숫자 타일을 1부터 15까지 순서대로 배열하세요.</p>
 <div id="puzzle"></div>
 <p id="pstatus">정렬하세요!</p>
 <button class="bigbtn" onclick="puzzle()">RESTART</button>`;

 let arr=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,0];

 // Valid shuffle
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

  if((Math.abs(z-i)===1&&Math.floor(z/4)===Math.floor(i/4))||
     Math.abs(z-i)===4){
   [arr[z],arr[i]]=[arr[i],arr[z]];
   draw();

   if(arr.every((x,j)=>x===((j+1)%16)))win();
  }
 }

 draw();
}

// =========================================
// INIT
// =========================================

home();

</script>
</body>
</html>
"""

components.html(game_html, height=1600, scrolling=True)
