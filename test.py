import html
import random

import streamlit as st


st.set_page_config(page_title="작은 용사와 슬라임", page_icon="⚔️", layout="centered")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Gowun+Dodum&family=Jua&display=swap');
    .stApp { background: radial-gradient(ellipse at top, #26384a 0%, #121b29 55%, #0d1420 100%); color: #f5f0df; }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stSidebar"] { background: #172332; }
    h1, h2, h3, .hero-title { font-family: 'Jua', sans-serif !important; }
    p, div, label { font-family: 'Gowun Dodum', sans-serif; }
    .hero { text-align:center; padding: 2.2rem 1.5rem 1.4rem; border: 1px solid #637c81;
            border-radius: 24px; background: linear-gradient(135deg, #263b48dd, #1a2938dd);
            box-shadow: 0 18px 50px #0005; margin-bottom: 1.2rem; }
    .hero-title { color:#f5d98a; font-size:2.65rem; margin:0; }
    .hero-sub { color:#c2d0c7; margin-top:.5rem; font-size:1.05rem; }
    .card { background:#1d2b39; border:1px solid #405663; border-radius:18px; padding:1.1rem 1.25rem; }
    .monster { text-align:center; font-size:4.5rem; line-height:1.2; padding:.2rem; }
    .caption { color:#c5d0cb; text-align:center; margin-bottom:.8rem; }
    .stButton > button { border-radius:12px; min-height:3rem; font-weight:700; border:1px solid #71827d; }
    .stButton > button[kind="primary"] { background:#b68743; color:#161d22; border:0; }
    [data-testid="stProgress"] > div > div { background-color:#70c58b; }
    .log { background:#111b27; border-left:3px solid #d3ad62; border-radius:8px; padding:.65rem .9rem;
           margin:.45rem 0; color:#e7e3d6; }
    .win { color:#a6e3ac; font-family:'Jua',sans-serif; font-size:1.7rem; text-align:center; }
    .lose { color:#f19b92; font-family:'Jua',sans-serif; font-size:1.7rem; text-align:center; }
    </style>
    <div class="hero">
      <div class="hero-title">⚔️ 작은 용사와 슬라임</div>
      <div class="hero-sub">안개 숲의 첫 번째 모험 · 용기를 내어 전투를 시작하세요</div>
    </div>
    """,
    unsafe_allow_html=True,
)


def start_battle(name):
    st.session_state.player = {"name": name.strip() or "용사", "hp": 40, "max_hp": 40, "attack": 9, "potions": 3}
    st.session_state.monster = {"name": "슬라임", "hp": 30, "max_hp": 30, "attack": 6}
    st.session_state.log = [f"{st.session_state.player['name']} 앞에 야생 슬라임이 나타났다!"]
    st.session_state.phase = "battle"


def enemy_turn():
    player = st.session_state.player
    monster = st.session_state.monster
    damage = random.randint(monster["attack"] - 2, monster["attack"] + 2)
    player["hp"] = max(0, player["hp"] - damage)
    st.session_state.log.append(f"슬라임의 반격! {player['name']}이(가) {damage}의 피해를 입었다.")
    if player["hp"] <= 0:
        st.session_state.phase = "lost"


if "phase" not in st.session_state:
    st.session_state.phase = "ready"

if st.session_state.phase == "ready":
    warrior_col, slime_col = st.columns(2)
    with warrior_col:
        st.image("assets/warrior_cute.png", use_container_width=True)
    with slime_col:
        st.markdown('<div class="monster" style="padding-top:2.5rem">🟢</div><div class="caption">야생 슬라임</div>', unsafe_allow_html=True)
    st.markdown('<div class="caption">작은 용사 앞을 가로막은 야생 슬라임</div>', unsafe_allow_html=True)
    st.write("")
    with st.form("start_form"):
        name = st.text_input("용사의 이름", placeholder="이름을 입력하세요 (비워두면 ‘용사’)")
        st.caption("체력 40 · 공격력 9 · 회복 물약 3개")
        start = st.form_submit_button("모험 시작하기  ✨", type="primary", use_container_width=True)
    if start:
        start_battle(name)
        st.rerun()
else:
    player = st.session_state.player
    monster = st.session_state.monster
    warrior_col, slime_col = st.columns(2)
    with warrior_col:
        st.image("assets/warrior_cute.png", use_container_width=True)
        st.markdown('<div class="caption">작은 용사</div>', unsafe_allow_html=True)
    with slime_col:
        st.markdown('<div class="monster" style="padding-top:2.5rem">🟢</div><div class="caption">야생 슬라임</div>', unsafe_allow_html=True)
    st.write("")
    left, right = st.columns(2)
    with left:
        st.markdown(f"**🛡️ {player['name']}**　　❤️ {player['hp']} / {player['max_hp']}")
        st.progress(player["hp"] / player["max_hp"])
        st.caption(f"🧪 회복 물약 {player['potions']}개")
    with right:
        st.markdown(f"**🟢 {monster['name']}**　　💚 {monster['hp']} / {monster['max_hp']}")
        st.progress(monster["hp"] / monster["max_hp"])
        st.caption(f"공격력 {monster['attack']}")

    if st.session_state.phase == "battle":
        attack_col, potion_col, run_col = st.columns(3)
        with attack_col:
            if st.button("⚔️ 공격하기", type="primary", use_container_width=True):
                damage = random.randint(player["attack"] - 2, player["attack"] + 3)
                monster["hp"] = max(0, monster["hp"] - damage)
                st.session_state.log.append(f"{player['name']}의 공격! 슬라임에게 {damage}의 피해를 줬다.")
                if monster["hp"] <= 0:
                    st.session_state.phase = "won"
                else:
                    enemy_turn()
                st.rerun()
        with potion_col:
            if st.button("🧪 물약 마시기", disabled=player["potions"] == 0 or player["hp"] == player["max_hp"], use_container_width=True):
                player["potions"] -= 1
                heal = min(15, player["max_hp"] - player["hp"])
                player["hp"] += heal
                st.session_state.log.append(f"물약을 마셔 체력을 {heal} 회복했다.")
                enemy_turn()
                st.rerun()
        with run_col:
            if st.button("🏃 도망가기", use_container_width=True):
                st.session_state.log.append("용사는 무사히 도망쳤다. 다음 모험에서 만나요!")
                st.session_state.phase = "escaped"
                st.rerun()

    if st.session_state.phase == "won":
        st.markdown('<div class="win">🎉 승리! 슬라임을 물리쳤어요!</div>', unsafe_allow_html=True)
        st.success("경험치 10과 골드 5를 얻었다.")
    elif st.session_state.phase == "lost":
        st.markdown(f'<div class="lose">💫 {html.escape(player["name"])}은(는) 쓰러졌다...</div>', unsafe_allow_html=True)
    elif st.session_state.phase == "escaped":
        st.info("숲을 빠져나왔습니다. 다음 모험에서 만나요!")

    st.markdown("#### 📜 전투 기록")
    for entry in reversed(st.session_state.log[-6:]):
        st.markdown(f'<div class="log">{html.escape(entry)}</div>', unsafe_allow_html=True)

    if st.session_state.phase != "battle":
        if st.button("🔄 다시 모험하기", type="primary", use_container_width=True):
            st.session_state.phase = "ready"
            st.rerun()
