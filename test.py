import html
import random

import streamlit as st


st.set_page_config(page_title="달빛 원정대 · 픽셀 로그라이트", page_icon="⚔️", layout="centered")
st.components.v1.html(
    "<script>window.parent.document.documentElement.lang = 'ko';</script>",
    height=0,
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Gowun+Dodum&family=Jua&display=swap');
    :root { --ink:#edf2df; --muted:#a9b79f; --panel:#18251f; --line:#405344; --gold:#f2c66d; }
    .stApp { background:radial-gradient(ellipse at 50% -15%,#355344 0%,#1b2a24 43%,#101a18 100%); color:var(--ink); }
    [data-testid="stHeader"] { background:transparent; }
    h1,h2,h3,.title,.pixel { font-family:'Jua',sans-serif !important; }
    p,div,label { font-family:'Gowun Dodum',sans-serif; }
    .titlebox { text-align:center; padding:1.5rem 1rem 1.2rem; margin:.2rem 0 1rem; border:1px solid #64775d;
      border-radius:18px; background:linear-gradient(145deg,#263d32,#192820); box-shadow:0 12px 35px #0005; }
    .title { color:var(--gold); font-size:2.2rem; letter-spacing:.04em; }
    .subtitle { color:#c5d1bd; margin-top:.35rem; }
    .eyebrow { color:#b4c39d; font-size:.78rem; letter-spacing:.18em; text-transform:uppercase; }
    .scene { text-align:center; border:1px solid var(--line); border-radius:16px; padding:1.1rem; margin:.3rem 0 1rem;
      background:linear-gradient(180deg,#24392c,#17231e); }
    .scene-icon { font-size:4rem; line-height:1.2; filter:drop-shadow(0 5px 3px #0007); }
    .scene-name { color:var(--gold); font-family:'Jua',sans-serif; font-size:1.3rem; margin-top:.25rem; }
    .scene-copy { color:var(--muted); font-size:.92rem; margin-top:.2rem; }
    .statbox { border:1px solid var(--line); background:#192720; border-radius:12px; padding:.75rem .9rem; margin:.35rem 0; }
    .resource { font-weight:700; }
    .hp-text { color:#ff8d83; }
    .mp-text { color:#78c8ff; }
    .resource-meter { margin:.42rem 0 .72rem; }
    .resource-meter-head { display:flex; justify-content:space-between; align-items:center; font-size:.88rem; font-weight:700; margin-bottom:.28rem; }
    .resource-track { height:12px; border-radius:99px; overflow:hidden; box-shadow:inset 0 1px 3px #0008; }
    .resource-fill { height:100%; border-radius:99px; transition:width .25s ease; }
    .hp-track { background:#4a2929; border:1px solid #794441; }
    .hp-fill { background:linear-gradient(90deg,#d95750,#ff9180); box-shadow:0 0 9px #f36b5b88; }
    .mp-track { background:#20364a; border:1px solid #3b6685; }
    .mp-fill { background:linear-gradient(90deg,#328fd0,#73d4ff); box-shadow:0 0 9px #48baff88; }
    .skill-desc { min-height:3.2rem; display:flex; align-items:flex-end; justify-content:center; text-align:center; line-height:1.35; }
    .log { border-left:3px solid #d5ad5c; background:#14201a; border-radius:5px; padding:.55rem .75rem; margin:.35rem 0; color:#dce4d3; }
    .stButton>button { border-radius:9px; min-height:2.8rem; font-weight:700; border:1px solid #687962; background:#26382d; color:#f0f2df; }
    .stButton>button:disabled { color:#d5ddca !important; -webkit-text-fill-color:#d5ddca !important; opacity:1 !important; background:#344238 !important; border-color:#596a59 !important; }
    .stButton>button[kind="primary"] { background:#e5b95d; color:#1c251d; border:0; }
    .result { text-align:center; color:var(--gold); font:1.5rem 'Jua',sans-serif; padding:.5rem; }
    </style>
    <div class="titlebox"><div class="eyebrow">A tiny turn-based adventure</div>
      <div class="title">🌙 달빛 원정대</div><div class="subtitle">숲의 심장부로 향하는 픽셀 로그라이트 모험</div>
    </div>
    """, unsafe_allow_html=True,
)

ROOMS = [
    {"name": "이끼 낀 오솔길", "icon": "🌲", "foe": "숲 슬라임", "emoji": "🟢", "hp": 26, "atk": 5,
     "copy": "축축한 이끼 사이로 작은 그림자가 튀어나왔다."},
    {"name": "부서진 제단", "icon": "🪨", "foe": "이끼 골렘", "emoji": "🗿", "hp": 38, "atk": 7,
     "copy": "오래 잠들어 있던 수호자가 돌가루를 털어낸다."},
    {"name": "달빛 샘터", "icon": "🌙", "foe": "밤까마귀", "emoji": "🐦‍⬛", "hp": 32, "atk": 8,
     "copy": "푸른 샘 위로 날카로운 울음소리가 메아리친다."},
]

JOBS = {
    "warrior": {
        "name": "전사", "icon": "⚔️", "hp": 52, "mp": 20, "atk": 11,
        "intro": "높은 체력과 강한 근접 공격으로 버티는 직업",
        "skills": [
            {"id": "power_strike", "name": "강타", "mp": 4, "desc": "강한 일격 · 20~27 피해", "kind": "damage", "low": 20, "high": 27},
            {"id": "shield_wall", "name": "방패 막기", "mp": 5, "desc": "다음 반격 피해 절반", "kind": "guard"},
            {"id": "second_wind", "name": "전투의지", "mp": 6, "desc": "체력 14 회복", "kind": "heal", "amount": 14},
            {"id": "quake", "name": "대지 가르기", "mp": 8, "desc": "묵직한 일격 · 26~34 피해", "kind": "damage", "low": 26, "high": 34},
        ],
    },
    "mage": {
        "name": "마법사", "icon": "🔮", "hp": 38, "mp": 36, "atk": 7,
        "intro": "낮은 체력 대신 풍부한 마나와 강력한 주문을 사용",
        "skills": [
            {"id": "fireball", "name": "화염구", "mp": 6, "desc": "불꽃 폭발 · 18~25 피해", "kind": "damage", "low": 18, "high": 25},
            {"id": "ice_lance", "name": "얼음 창", "mp": 4, "desc": "날카로운 냉기 · 14~20 피해", "kind": "damage", "low": 14, "high": 20},
            {"id": "arcane_bolt", "name": "비전 탄환", "mp": 3, "desc": "빠른 마력탄 · 11~16 피해", "kind": "damage", "low": 11, "high": 16},
            {"id": "moon_heal", "name": "달빛 치유", "mp": 7, "desc": "체력 18 회복", "kind": "heal", "amount": 18},
        ],
    },
    "archer": {
        "name": "궁수", "icon": "🏹", "hp": 44, "mp": 24, "atk": 10,
        "intro": "균형 잡힌 체력과 정확한 연속 사격으로 적을 제압",
        "skills": [
            {"id": "aimed_shot", "name": "조준 사격", "mp": 5, "desc": "빈틈을 노린다 · 18~25 피해", "kind": "damage", "low": 18, "high": 25},
            {"id": "double_shot", "name": "연속 사격", "mp": 7, "desc": "화살 두 발 · 각 9~14 피해", "kind": "multi", "low": 9, "high": 14, "hits": 2},
            {"id": "piercing_arrow", "name": "관통 화살", "mp": 6, "desc": "방어를 꿰뚫는다 · 16~23 피해", "kind": "damage", "low": 16, "high": 23},
            {"id": "evasive_step", "name": "회피 기동", "mp": 5, "desc": "다음 적의 공격 회피", "kind": "evade"},
        ],
    },
}


def begin_run(name, job_id):
    job = JOBS[job_id]
    st.session_state.hero = {"name": name.strip() or "용사", "job": job["name"], "job_id": job_id,
                             "hp": job["hp"], "max_hp": job["hp"], "mp": job["mp"], "max_mp": job["mp"],
                             "atk": job["atk"], "potions": 3, "mp_potions": 2, "coins": 0,
                             "guard": False, "evade": False}
    st.session_state.room = 0
    st.session_state.phase = "battle"
    st.session_state.log = ["원정이 시작됐다. 숲의 기척이 가까워진다."]
    spawn_enemy()


def spawn_enemy():
    room = ROOMS[st.session_state.room]
    st.session_state.enemy = {"name": room["foe"], "emoji": room["emoji"], "hp": room["hp"], "max_hp": room["hp"], "atk": room["atk"]}
    st.session_state.log.append(f"{room['foe']}이(가) 길을 막아섰다!")


def enemy_turn():
    hero, foe = st.session_state.hero, st.session_state.enemy
    damage = random.randint(max(1, foe["atk"] - 2), foe["atk"] + 1)
    if hero["evade"]:
        damage = 0
        hero["evade"] = False
        st.session_state.log.append("회피 기동 성공! 적의 공격을 피했다.")
    elif hero["guard"]:
        damage = (damage + 1) // 2
        hero["guard"] = False
        st.session_state.log.append("수호의 룬이 반격을 막아 피해를 절반으로 줄였다!")
    hero["hp"] = max(0, hero["hp"] - damage)
    st.session_state.log.append(f"{foe['name']}의 반격! {hero['name']}은(는) {damage} 피해를 입었다.")
    if hero["hp"] == 0:
        st.session_state.phase = "lost"


def use_skill(skill):
    hero, foe = st.session_state.hero, st.session_state.enemy
    hero["mp"] -= skill["mp"]
    kind = skill["kind"]
    if kind in ("damage", "multi"):
        hits = skill.get("hits", 1)
        damages = []
        for _ in range(hits):
            if foe["hp"] <= 0:
                break
            damage = min(foe["hp"], random.randint(skill["low"], skill["high"]))
            foe["hp"] -= damage
            damages.append(damage)
        damage_text = " + ".join(map(str, damages))
        st.session_state.log.append(f"{skill['name']}! {foe['name']}에게 {damage_text} 피해. (MP -{skill['mp']})")
        if foe["hp"] == 0:
            hero["coins"] += 3
            st.session_state.log.append("적을 물리쳤다! 3G를 획득했다.")
            st.session_state.phase = "cleared"
        else:
            enemy_turn()
    elif kind == "heal":
        heal = min(skill["amount"], hero["max_hp"] - hero["hp"])
        hero["hp"] += heal
        st.session_state.log.append(f"{skill['name']}! 체력을 {heal} 회복했다. (MP -{skill['mp']})")
        enemy_turn()
    elif kind == "guard":
        hero["guard"] = True
        st.session_state.log.append(f"{skill['name']}! 다음 반격 피해가 절반이 된다. (MP -{skill['mp']})")
        enemy_turn()
    elif kind == "evade":
        hero["evade"] = True
        st.session_state.log.append(f"{skill['name']}! 다음 적의 공격을 회피한다. (MP -{skill['mp']})")
        enemy_turn()


def advance_room():
    if st.session_state.room >= len(ROOMS) - 1:
        st.session_state.phase = "won"
        return
    st.session_state.room += 1
    hero = st.session_state.hero
    hero["hp"] = min(hero["max_hp"], hero["hp"] + 8)
    hero["mp"] = min(hero["max_mp"], hero["mp"] + 5)
    hero["coins"] += 5
    st.session_state.log.append("전리품 5G와 야영 회복(HP 8 · MP 5)을 얻었다.")
    st.session_state.phase = "battle"
    spawn_enemy()


if "phase" not in st.session_state:
    st.session_state.phase = "ready"

if st.session_state.phase == "ready":
    st.markdown('<div class="scene"><div class="scene-icon">🧝🏻‍♂️　🌲　🌙</div><div class="scene-name">초승달 숲 원정</div><div class="scene-copy">세 구역을 돌파하고 숲의 평화를 되찾으세요.</div></div>', unsafe_allow_html=True)
    st.markdown("#### 원정대원 등록")
    with st.form("start_form"):
        name = st.text_input("용사 이름", placeholder="이름을 입력하세요")
        job_id = st.selectbox("직업 선택", list(JOBS), format_func=lambda key: f"{JOBS[key]['icon']} {JOBS[key]['name']}")
        job = JOBS[job_id]
        st.caption(f"{job['intro']} · HP {job['hp']} · MP {job['mp']} · 공격력 {job['atk']}")
        st.caption("HP 물약 3개 · MP 물약 2개 · 직업 전용 스킬 4종 · 총 3개 구역")
        start = st.form_submit_button("원정 출발하기", type="primary", use_container_width=True)
    if start:
        begin_run(name, job_id)
        st.rerun()
else:
    hero = st.session_state.hero
    foe = st.session_state.enemy
    room = ROOMS[st.session_state.room]
    st.markdown(f'<div class="scene"><div class="eyebrow">구역 {st.session_state.room + 1} / {len(ROOMS)}</div><div class="scene-icon">{room["icon"]}　{foe["emoji"]}</div><div class="scene-name">{room["name"]}</div><div class="scene-copy">{room["copy"]}</div></div>', unsafe_allow_html=True)
    left, right = st.columns(2)
    with left:
        st.markdown(f'''<div class="statbox"><b>{JOBS[hero["job_id"]]["icon"]} {html.escape(hero["name"])} · {hero["job"]}</b>
          <div class="resource-meter"><div class="resource-meter-head"><span class="hp-text">♥ HP</span><span>{hero["hp"]} / {hero["max_hp"]}</span></div>
          <div class="resource-track hp-track"><div class="resource-fill hp-fill" style="width:{hero["hp"] / hero["max_hp"] * 100:.1f}%"></div></div></div>
          <div class="resource-meter"><div class="resource-meter-head"><span class="mp-text">✦ MP</span><span>{hero["mp"]} / {hero["max_mp"]}</span></div>
          <div class="resource-track mp-track"><div class="resource-fill mp-fill" style="width:{hero["mp"] / hero["max_mp"] * 100:.1f}%"></div></div></div>
          <div>⚔️ 공격 {hero["atk"]}<br>🧪 HP 물약 {hero["potions"]}　🔵 MP 물약 {hero["mp_potions"]}</div></div>''', unsafe_allow_html=True)
    with right:
        st.markdown(f'<div class="statbox"><b>{foe["emoji"]} {foe["name"]}</b><br>💜 {foe["hp"]} / {foe["max_hp"]}<br>⚔️ 공격 {foe["atk"]}</div>', unsafe_allow_html=True)
        st.progress(foe["hp"] / foe["max_hp"])

    if st.session_state.phase == "battle":
        a, b, c, d = st.columns(4)
        with a:
            if st.button("⚔️ 기본 공격", type="primary", use_container_width=True):
                damage = random.randint(hero["atk"] - 2, hero["atk"] + 3)
                foe["hp"] = max(0, foe["hp"] - damage)
                st.session_state.log.append(f"{hero['name']}의 공격! {foe['name']}에게 {damage} 피해.")
                if foe["hp"] == 0:
                    hero["coins"] += 3
                    st.session_state.log.append("적을 물리쳤다! 3G를 획득했다.")
                    st.session_state.phase = "cleared"
                else:
                    enemy_turn()
                st.rerun()
        with b:
            if st.button("🧪 물약 사용", disabled=hero["potions"] == 0 or hero["hp"] == hero["max_hp"], use_container_width=True):
                hero["potions"] -= 1
                heal = min(16, hero["max_hp"] - hero["hp"])
                hero["hp"] += heal
                st.session_state.log.append(f"물약을 마셔 체력을 {heal} 회복했다.")
                enemy_turn()
                st.rerun()
        with c:
            if st.button("🔵 MP 물약", disabled=hero["mp_potions"] == 0 or hero["mp"] == hero["max_mp"], use_container_width=True):
                hero["mp_potions"] -= 1
                restore = min(12, hero["max_mp"] - hero["mp"])
                hero["mp"] += restore
                st.session_state.log.append(f"MP 물약을 마셔 마나를 {restore} 회복했다.")
                enemy_turn()
                st.rerun()
        with d:
            if st.button("🏳️ 원정 포기", use_container_width=True):
                st.session_state.phase = "escaped"
                st.session_state.log.append("용사는 숲을 빠져나왔다.")
                st.rerun()

        job_skills = JOBS[hero["job_id"]]["skills"]
        st.markdown(f"##### ✦ {hero['job']} 전용 스킬")
        skill_cols = st.columns(len(job_skills))
        for col, skill in zip(skill_cols, job_skills):
            with col:
                st.markdown(f'<div class="skill-desc">{skill["desc"]}<br>비용 {skill["mp"]} MP</div>', unsafe_allow_html=True)
                disabled = hero["mp"] < skill["mp"]
                if skill["kind"] == "heal":
                    disabled = disabled or hero["hp"] == hero["max_hp"]
                if skill["kind"] == "guard":
                    disabled = disabled or hero["guard"]
                if skill["kind"] == "evade":
                    disabled = disabled or hero["evade"]
                if st.button(skill["name"], key=f"skill_{skill['id']}", disabled=disabled, use_container_width=True):
                    use_skill(skill)
                    st.rerun()

    if st.session_state.phase == "cleared":
        st.markdown('<div class="result">✨ 구역 돌파!</div>', unsafe_allow_html=True)
        label = "원정 결과 보기" if st.session_state.room == len(ROOMS) - 1 else "다음 구역으로 →"
        if st.button(label, type="primary", use_container_width=True):
            advance_room()
            st.rerun()
    elif st.session_state.phase == "won":
        st.markdown('<div class="result">🏆 숲의 평화를 되찾았다!</div>', unsafe_allow_html=True)
        st.success(f"원정 성공 · 획득 골드 {hero['coins']}G")
    elif st.session_state.phase == "lost":
        st.markdown('<div class="result">💤 용사의 여정이 끝났다</div>', unsafe_allow_html=True)
        st.info(f"이번 원정에서 {hero['coins']}G를 모았다.")
    elif st.session_state.phase == "escaped":
        st.info("원정을 마치고 안전하게 돌아왔다.")

    st.markdown("#### 📜 원정 기록")
    for entry in reversed(st.session_state.log[-5:]):
        st.markdown(f'<div class="log">{html.escape(entry)}</div>', unsafe_allow_html=True)
    if st.session_state.phase in ("won", "lost", "escaped"):
        if st.button("새 원정 시작", type="primary", use_container_width=True):
            st.session_state.phase = "ready"
            st.rerun()
