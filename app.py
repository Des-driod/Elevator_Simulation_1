"""
Elevator Control System Simulation -- 11 Floors
Author: Asuquo, Destiny Bassey
Registration Number: 23/EG/CV/069
Department: Civil Engineering, Faculty of Engineering, University of Uyo

This Streamlit app embeds the exact HTML/CSS/JavaScript elevator
simulation (SCAN dispatch, live request queue, weight sensing, door
interlocks, rush-hour burst test) inside a Streamlit page, so it can
be deployed as a single live link on Streamlit Community Cloud.
"""

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Elevator Simulation -- 11 Floors", page_icon="\U0001F6D7", layout="wide")

ELEVATOR_HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Elevator Control System — Cab 01 / 11 Floors</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600;700&family=Share+Tech+Mono&display=swap');

  :root{
    --steel-1:#191b1f;
    --steel-2:#24272c;
    --steel-3:#31353b;
    --brass:#c99a4b;
    --brass-dim:#6e5730;
    --amber:#ffb703;
    --green:#3ddc84;
    --red:#e8503f;
    --paper:#e9e6df;
    --shaft:#0e1012;
    --lcd-on:#ff8c2b;
    --lcd-off:#3a2412;
  }
  *{box-sizing:border-box;}
  body{
    margin:0;
    background:
      radial-gradient(circle at 15% -10%, #2c3036 0%, transparent 55%),
      linear-gradient(180deg,#101114,#0a0b0d 70%);
    color:var(--paper);
    font-family:'Oswald',sans-serif;
    min-height:100vh;
    padding:26px 20px 60px;
  }
  .wrap{max-width:1280px;margin:0 auto;}

  header{margin-bottom:20px;display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:14px;}
  .eyebrow{
    font-family:'Share Tech Mono',monospace;color:var(--brass);
    letter-spacing:.35em;font-size:11px;text-transform:uppercase;margin-bottom:6px;
  }
  h1{margin:0;font-size:clamp(26px,3.6vw,40px);font-weight:700;}
  .sub{color:#9aa0a6;font-size:13.5px;margin-top:8px;max-width:600px;line-height:1.5;}

  .rush-btn{
    background:linear-gradient(180deg,#3a2412,#241708);
    border:1px solid var(--brass-dim);color:var(--amber);
    font-family:'Share Tech Mono',monospace;font-size:12px;letter-spacing:.1em;
    padding:11px 18px;border-radius:6px;cursor:pointer;text-transform:uppercase;
    transition:.15s;
  }
  .rush-btn:hover{border-color:var(--brass);box-shadow:0 0 12px rgba(201,154,75,.25);}
  .rush-btn:disabled{opacity:.4;cursor:not-allowed;}

  .credit{
    display:flex;flex-wrap:wrap;gap:22px;
    font-family:'Share Tech Mono',monospace;font-size:11.5px;color:#9aa0a6;
    background:var(--steel-2);border:1px solid #3a3e44;border-radius:8px;
    padding:10px 16px;margin-bottom:6px;
  }
  .credit strong{color:var(--brass);font-weight:500;letter-spacing:.05em;}

  .layout{
    display:grid;
    grid-template-columns: 280px 1fr 320px;
    gap:20px;
    margin-top:22px;
    align-items:start;
  }
  @media (max-width:1050px){ .layout{grid-template-columns:1fr;} }

  .panel{
    background:linear-gradient(180deg,var(--steel-2),var(--steel-1));
    border:1px solid #3a3e44;border-radius:10px;padding:16px;
  }
  .panel h3{
    margin:0 0 12px;font-size:11.5px;letter-spacing:.2em;text-transform:uppercase;
    color:var(--brass);border-bottom:1px solid #3a3e44;padding-bottom:8px;
    display:flex;justify-content:space-between;
  }
  .panel h3 span.count{color:#6c7178;font-family:'Share Tech Mono',monospace;}

  /* ---- Call panel ---- */
  .call-grid{display:flex;flex-direction:column-reverse;gap:5px;}
  .call-row{
    display:flex;align-items:center;justify-content:space-between;
    background:var(--steel-3);border-radius:6px;padding:5px 9px;
  }
  .call-row.here{outline:1px solid var(--green);}
  .call-row .fnum{font-family:'Share Tech Mono',monospace;font-size:12.5px;color:#c8ccd1;width:24px;}
  .call-btns{display:flex;gap:6px;}
  .cbtn{
    width:25px;height:25px;border-radius:50%;
    border:1px solid #565b62;background:#202327;cursor:pointer;position:relative;
    display:flex;align-items:center;justify-content:center;
  }
  .cbtn svg{width:11px;height:11px;fill:#7d838a;}
  .cbtn.active{background:radial-gradient(circle,var(--amber),#a86f00);border-color:var(--amber);}
  .cbtn.active svg{fill:#241800;}
  .cbtn.served{background:radial-gradient(circle,var(--green),#1f8a52);border-color:var(--green);}
  .cbtn.served svg{fill:#052312;}

  /* ---- Shaft ---- */
  .shaft-panel{padding:16px 16px 20px;}
  .shaft{
    background:var(--shaft);border-radius:8px;border:1px solid #26292d;
    padding:10px 14px;display:flex;flex-direction:column-reverse;gap:4px;position:relative;overflow:hidden;
  }
  .floor-row{display:grid;grid-template-columns:26px 1fr 78px;align-items:center;height:40px;gap:10px;}
  .floor-row .flabel{font-family:'Share Tech Mono',monospace;color:#565b62;font-size:11.5px;text-align:right;}
  .track{position:relative;height:100%;border-top:1px dashed #202327;}
  .floor-row:last-child .track{border-top:none;}
  .car{
    position:absolute;left:0;right:0;height:36px;top:0;border-radius:4px;
    background:linear-gradient(180deg,#4a4e55,#2b2e33);border:1px solid #63676e;
    box-shadow:inset 0 0 0 1px #1b1d20, 0 4px 10px rgba(0,0,0,.5);
    transition: transform 850ms cubic-bezier(.65,0,.35,1);
    display:flex;align-items:center;justify-content:center;gap:3px;
  }
  .door{height:26px;width:46%;background:linear-gradient(180deg,#8a7248,#5f4c28);border:1px solid #3f331b;border-radius:2px;transition:width 480ms ease;}
  .car.open .door{width:2%;}
  .car.stuck .door{width:20% !important;}
  .status-chip{font-family:'Share Tech Mono',monospace;font-size:9.5px;padding:2px 5px;border-radius:4px;text-align:center;border:1px solid transparent;}

  .shaft-legend{display:flex;gap:16px;margin-top:10px;font-family:'Share Tech Mono',monospace;font-size:10.5px;color:#6c7178;flex-wrap:wrap;}
  .shaft-legend span{display:flex;align-items:center;gap:5px;}
  .dot{width:8px;height:8px;border-radius:50%;display:inline-block;}

  /* ---- Control panel ---- */
  .lcd{
    background:linear-gradient(180deg,#180f06,#0c0700);
    border:1px solid #3a2412;border-radius:6px;padding:14px;text-align:center;margin-bottom:12px;
  }
  .seg-display{display:flex;justify-content:center;gap:4px;margin-bottom:6px;}
  .digit{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(5,1fr);width:26px;height:44px;gap:2px;}
  .seg{background:var(--lcd-off);border-radius:1px;}
  .seg.on{background:var(--lcd-on);box-shadow:0 0 6px rgba(255,140,43,.7);}
  .seg-a{grid-column:1/4;grid-row:1;height:4px;align-self:start;}
  .seg-f{grid-column:1;grid-row:1/3;}
  .seg-b{grid-column:3;grid-row:1/3;}
  .seg-g{grid-column:1/4;grid-row:3;height:4px;}
  .seg-e{grid-column:1;grid-row:3/5;}
  .seg-c{grid-column:3;grid-row:3/5;}
  .seg-d{grid-column:1/4;grid-row:5;height:4px;align-self:end;}

  .dir{font-family:'Share Tech Mono',monospace;font-size:11px;letter-spacing:.2em;color:var(--amber);text-transform:uppercase;}
  .arrows{display:flex;justify-content:center;gap:14px;margin:6px 0;}
  .arrow{width:0;height:0;opacity:.2;}
  .arrow.up{border-left:6px solid transparent;border-right:6px solid transparent;border-bottom:10px solid var(--amber);}
  .arrow.down{border-left:6px solid transparent;border-right:6px solid transparent;border-top:10px solid var(--amber);}
  .arrow.lit{opacity:1;filter:drop-shadow(0 0 4px var(--amber));}

  .weight-box{margin-bottom:12px;}
  .weight-bar-bg{height:13px;background:#1c1f22;border-radius:7px;overflow:hidden;border:1px solid #3a3e44;}
  .weight-bar{height:100%;width:0%;background:linear-gradient(90deg,#3ddc84,#ffb703,#e84545);transition:width .3s;}
  .weight-text{display:flex;justify-content:space-between;font-family:'Share Tech Mono',monospace;font-size:10.5px;color:#9aa0a6;margin-top:5px;}
  .overload{margin-top:6px;text-align:center;font-family:'Share Tech Mono',monospace;font-size:10.5px;color:var(--red);letter-spacing:.12em;opacity:0;transition:opacity .2s;}
  .overload.show{opacity:1;animation:blink 1s steps(2) infinite;}
  @keyframes blink{50%{opacity:.2;}}

  .row-btns{display:flex;gap:7px;margin-bottom:10px;}
  .row-btns button{flex:1;background:var(--steel-3);border:1px solid #565b62;color:var(--paper);font-family:'Oswald';font-size:11.5px;padding:8px 3px;border-radius:6px;cursor:pointer;}
  .row-btns button:hover{border-color:var(--brass);}
  .row-btns button:disabled{opacity:.35;cursor:not-allowed;}

  .stats{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:12px;}
  .stat{background:var(--steel-3);border-radius:6px;padding:8px 10px;}
  .stat .v{font-family:'Share Tech Mono',monospace;font-size:18px;color:var(--green);}
  .stat .l{font-size:9.5px;color:#8a9099;text-transform:uppercase;letter-spacing:.1em;margin-top:2px;}

  .queue-box{margin-bottom:12px;}
  .queue-list{display:flex;flex-wrap:wrap;gap:6px;min-height:26px;}
  .qchip{
    font-family:'Share Tech Mono',monospace;font-size:10.5px;
    padding:3px 8px;border-radius:12px;border:1px solid var(--brass-dim);color:var(--brass);
  }
  .qchip.empty{color:#565b62;border-color:#3a3e44;font-style:italic;}

  .log{
    font-family:'Share Tech Mono',monospace;font-size:10.5px;color:#8a9099;
    background:#0c0d0f;border:1px solid #26292e;border-radius:6px;padding:8px 10px;
    height:150px;overflow-y:auto;line-height:1.6;
  }
  .log div.now{color:var(--green);}
  .log div.warn{color:var(--red);}

  /* ---- Explanation ---- */
  .explain{margin-top:32px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px;}
  @media (max-width:900px){.explain{grid-template-columns:1fr;}}
  .card{background:linear-gradient(180deg,var(--steel-2),var(--steel-1));border:1px solid #3a3e44;border-radius:10px;padding:18px;}
  .card .num{font-family:'Share Tech Mono',monospace;color:var(--brass-dim);font-size:12px;letter-spacing:.2em;}
  .card h4{margin:6px 0 8px;font-size:16.5px;}
  .card p{margin:0;color:#a9adb2;font-size:13.5px;line-height:1.55;}

  footer{margin-top:26px;color:#5c6167;font-size:12px;text-align:center;}
</style>
</head>
<body>
<div class="wrap">

  <header>
    <div>
      <div class="eyebrow">Vertical Transport / Cab 01 / SCAN Dispatcher</div>
      <h1>Elevator Control System</h1>
      <p class="sub">Full dispatch simulation across 11 floors — live request queue, weight sensing, door interlocks, and arrival chime. Press call buttons, or let the system handle a burst of simultaneous requests.</p>
    </div>
    <button class="rush-btn" id="rushBtn">▶ Simulate Rush Hour</button>
  </header>

  <div class="credit">
    <span><strong>Name:</strong> Asuquo, Destiny Bassey</span>
    <span><strong>Reg No:</strong> 23/EG/CV/069</span>
    <span><strong>Department:</strong> Civil Engineering</span>
  </div>

  <div class="layout">

    <!-- CALL PANEL -->
    <div class="panel">
      <h3>Landing Calls <span class="count" id="callCount">0 active</span></h3>
      <div class="call-grid" id="callGrid"></div>
    </div>

    <!-- SHAFT -->
    <div class="panel shaft-panel">
      <h3>Shaft — Cab Position</h3>
      <div class="shaft" id="shaft"></div>
      <div class="shaft-legend">
        <span><span class="dot" style="background:var(--green)"></span> stopped / serving</span>
        <span><span class="dot" style="background:var(--brass)"></span> queued stop</span>
        <span><span class="dot" style="background:#4a4e55"></span> idle</span>
      </div>
    </div>

    <!-- CONTROL PANEL -->
    <div class="panel">
      <h3>Car Controller</h3>

      <div class="lcd">
        <div class="seg-display" id="segDisplay"></div>
        <div class="arrows">
          <div class="arrow up" id="arrowUp"></div>
          <div class="arrow down" id="arrowDown"></div>
        </div>
        <div class="dir" id="dirText">IDLE</div>
      </div>

      <div class="weight-box">
        <div class="weight-bar-bg"><div class="weight-bar" id="weightBar"></div></div>
        <div class="weight-text"><span id="weightNum">0 / 680 kg</span><span id="weightPct">0%</span></div>
        <div class="overload" id="overloadMsg">⚠ OVERLOAD — DOORS HELD OPEN</div>
      </div>

      <div class="row-btns">
        <button id="addPerson">+ Passenger</button>
        <button id="removePerson">− Passenger</button>
        <button id="obstructBtn">Block Door</button>
      </div>

      <div class="stats">
        <div class="stat"><div class="v" id="statTrips">0</div><div class="l">Stops served</div></div>
        <div class="stat"><div class="v" id="statPeople">0</div><div class="l">People carried</div></div>
      </div>

      <div class="queue-box">
        <h3 style="margin-bottom:8px;">Pending Queue (SCAN order)</h3>
        <div class="queue-list" id="queueList"></div>
      </div>

      <h3>Event Log</h3>
      <div class="log" id="log"></div>
    </div>
  </div>

  <!-- EXPLANATION -->
  <div class="explain">
    <div class="card">
      <div class="num">01 — Call Registration</div>
      <h4>How a request gets remembered</h4>
      <p>Pressing a landing button sets a flag for that floor in the controller's request table, tagged with the wanted direction. The car polls this table continuously — the button light itself is just a reflection of the flag, which is why it stays lit until the stop is actually served.</p>
    </div>
    <div class="card">
      <div class="num">02 — SCAN Dispatch</div>
      <h4>Why calls aren't served in press order</h4>
      <p>The car keeps moving in its current direction, collecting every flagged floor along that path, and only reverses once nothing remains ahead. Watch the queue panel during "Rush Hour" — floors get reordered live to match the car's direction of travel, not the order they were requested.</p>
    </div>
    <div class="card">
      <div class="num">03 — Arrival Decision</div>
      <h4>The check made at every floor</h4>
      <p>On passing each floor, the controller asks: is this floor flagged, and does it match my current direction (or is it the last flag left)? If yes, deceleration starts early enough to land level with the sill, doors open, and the flag clears — logged live on the right.</p>
    </div>
    <div class="card">
      <div class="num">04 — Load Sensing</div>
      <h4>What the weight sensor does</h4>
      <p>A strain gauge under the cabin floor reports total mass continuously. This cab is rated 680 kg (~10 adults). Past 100% capacity, the doors refuse to close and the overload alarm fires — moving an overweight car risks brake slip and cable overstress.</p>
    </div>
    <div class="card">
      <div class="num">05 — Door Safety Interlocks</div>
      <h4>Open, sense, close</h4>
      <p>Doors only unlock once the cab is mechanically leveled with the floor. A photo-eye beam across the doorway holds them open if broken — try "Block Door" to simulate someone stepping through as they close.</p>
    </div>
    <div class="card">
      <div class="num">06 — Idle Parking</div>
      <h4>Where it rests between calls</h4>
      <p>With no pending calls the motor simply stops driving and the car holds its last position, rather than returning to floor 1 — parking at the last-used floor minimizes the average wait for whichever call comes next.</p>
    </div>
  </div>

  <footer>Simulation only — timings compressed for demonstration. Real systems add jerk-limited acceleration curves and independent safety governors not modeled here.</footer>
</div>

<script>
const FLOORS = 11;
const FLOOR_HEIGHT = 44;
const CAPACITY_KG = 680;
const PERSON_KG = 68;

let currentFloor = 1;
let targetQueue = new Map(); // floor -> true
let direction = 0;
let moving = false;
let doorsOpen = false;
let passengers = 0;
let stopsServed = 0;
let peopleCarried = 0;
let doorObstructedNext = false;

const shaftEl = document.getElementById('shaft');
const callGrid = document.getElementById('callGrid');
const logEl = document.getElementById('log');
const segDisplay = document.getElementById('segDisplay');
const dirTextEl = document.getElementById('dirText');
const arrowUp = document.getElementById('arrowUp');
const arrowDown = document.getElementById('arrowDown');
const weightBar = document.getElementById('weightBar');
const weightNum = document.getElementById('weightNum');
const weightPct = document.getElementById('weightPct');
const overloadMsg = document.getElementById('overloadMsg');
const callCountEl = document.getElementById('callCount');
const statTrips = document.getElementById('statTrips');
const statPeople = document.getElementById('statPeople');
const queueList = document.getElementById('queueList');
const rushBtn = document.getElementById('rushBtn');

// ---- 7-segment display (supports 1-11) ----
const SEGMAP = {
  '0':['a','b','c','d','e','f'], '1':['b','c'], '2':['a','b','g','e','d'],
  '3':['a','b','g','c','d'], '4':['f','g','b','c'], '5':['a','f','g','c','d'],
  '6':['a','f','g','e','c','d'], '7':['a','b','c'], '8':['a','b','c','d','e','f','g'],
  '9':['a','b','c','d','f','g']
};
function buildDigit(){
  const d = document.createElement('div');
  d.className = 'digit';
  ['a','b','c','d','e','f','g'].forEach(s=>{
    const seg = document.createElement('div');
    seg.className = `seg seg-${s}`;
    seg.dataset.seg = s;
    d.appendChild(seg);
  });
  return d;
}
function setSegDisplay(num){
  segDisplay.innerHTML = '';
  const str = String(num);
  const digits = str.length===1 ? [str] : str.split('');
  digits.forEach(ch=>{
    const d = buildDigit();
    segDisplay.appendChild(d);
    const active = SEGMAP[ch]||[];
    d.querySelectorAll('.seg').forEach(seg=>{
      seg.classList.toggle('on', active.includes(seg.dataset.seg));
    });
  });
}

// Build shaft rows
for(let f=1; f<=FLOORS; f++){
  const row = document.createElement('div');
  row.className = 'floor-row';
  row.innerHTML = `
    <div class="flabel">${f}</div>
    <div class="track" id="track-${f}"></div>
    <div class="status-chip" id="chip-${f}" style="color:#4a4e55;">—</div>
  `;
  shaftEl.appendChild(row);
}
const carEl = document.createElement('div');
carEl.className = 'car';
carEl.innerHTML = `<div class="door left"></div><div class="door right"></div>`;
document.getElementById('track-1').appendChild(carEl);

// Build call buttons
for(let f=FLOORS; f>=1; f--){
  const row = document.createElement('div');
  row.className = 'call-row';
  row.id = `callrow-${f}`;
  row.innerHTML = `
    <span class="fnum">${f.toString().padStart(2,'0')}</span>
    <div class="call-btns">
      ${f < FLOORS ? `<button class="cbtn" data-floor="${f}" data-dir="up" title="Call up">${upSVG()}</button>` : ''}
      ${f > 1 ? `<button class="cbtn" data-floor="${f}" data-dir="down" title="Call down">${downSVG()}</button>` : ''}
    </div>
  `;
  callGrid.appendChild(row);
}
function upSVG(){return `<svg viewBox="0 0 24 24"><path d="M12 4l8 8h-6v8h-4v-8H4z"/></svg>`;}
function downSVG(){return `<svg viewBox="0 0 24 24"><path d="M12 20l-8-8h6V4h4v8h6z"/></svg>`;}

document.querySelectorAll('.cbtn').forEach(btn=>{
  btn.addEventListener('click', ()=> callFloor(parseInt(btn.dataset.floor), btn));
});
document.getElementById('addPerson').addEventListener('click', ()=>{
  if((passengers+1)*PERSON_KG > CAPACITY_KG*1.4) return;
  passengers++; peopleCarried++; updateWeight(); updateStats();
  log(`Passenger boarded — cabin now ${passengers} people.`);
});
document.getElementById('removePerson').addEventListener('click', ()=>{
  if(passengers>0){passengers--; updateWeight(); log(`Passenger exited — cabin now ${passengers} people.`);}
});
document.getElementById('obstructBtn').addEventListener('click', ()=>{
  doorObstructedNext = true;
  log('Door-edge sensor primed — next door close will detect an obstruction.', true);
});
rushBtn.addEventListener('click', simulateRush);

function updateWeight(){
  const kg = passengers*PERSON_KG;
  const pct = Math.round((kg/CAPACITY_KG)*100);
  weightBar.style.width = Math.min(100,pct)+'%';
  weightNum.textContent = `${kg} / ${CAPACITY_KG} kg`;
  weightPct.textContent = pct+'%';
  const overloaded = kg > CAPACITY_KG;
  
