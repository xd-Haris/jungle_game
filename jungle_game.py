import streamlit as st

st.set_page_config(page_title="Jungle Survival", page_icon="🌴")

# ---- Initialize session state ----
if "stage" not in st.session_state:
    st.session_state.stage = "intro"
if "name" not in st.session_state:
    st.session_state.name = ""


def go_to(stage):
    st.session_state.stage = stage


def restart():
    st.session_state.stage = "intro"
    st.session_state.name = ""


st.title("🌴 Jungle Survival")

# ---- INTRO / NAME ----
if st.session_state.stage == "intro":
    st.write(
        "You wake up in a jungle, surrounded by trees and the sounds of "
        "wildlife. You have no memory of how you got here, but you know "
        "you need to find a way out."
    )
    name = st.text_input("What is your name?", value=st.session_state.name)
    if st.button("Continue") and name.strip():
        st.session_state.name = name.strip()
        go_to("choice1")
        st.rerun()

# ---- CHOICE 1: Stay or Explore ----
elif st.session_state.stage == "choice1":
    st.write(f"Welcome, **{st.session_state.name.title()}**!")
    col1, col2 = st.columns(2)
    if col1.button("Stay"):
        go_to("dead_stay")
        st.rerun()
    if col2.button("Explore"):
        go_to("choice2")
        st.rerun()

elif st.session_state.stage == "dead_stay":
    st.error("Nobody comes to rescue you and you die.")
    if st.button("Play again"):
        restart()
        st.rerun()

# ---- CHOICE 2: Battery or Something Else ----
elif st.session_state.stage == "choice2":
    st.success("Congratulations! You find a flare gun.")
    st.warning("OH NO! The flare gun is broken.")
    col1, col2 = st.columns(2)
    if col1.button("Battery"):
        go_to("saved_flare")
        st.rerun()
    if col2.button("Something Else"):
        go_to("choice3")
        st.rerun()

elif st.session_state.stage == "saved_flare":
    st.success(
        f"Congratulations! You fixed the flare gun and shot it up. "
        f"{st.session_state.name.title()} has been saved!"
    )
    if st.button("Play again"):
        restart()
        st.rerun()

# ---- CHOICE 3: Caves A, B, C ----
elif st.session_state.stage == "choice3":
    st.write("You found a phone. But there is no sim card.")
    st.write("You decide to roam around the island and come across 3 caves.")
    col1, col2, col3 = st.columns(3)
    if col1.button("Cave A"):
        go_to("dead_lion")
        st.rerun()
    if col2.button("Cave B"):
        go_to("saved_sim")
        st.rerun()
    if col3.button("Cave C"):
        go_to("dead_pit")
        st.rerun()

elif st.session_state.stage == "dead_lion":
    st.error("You're eaten by a lion.")
    if st.button("Play again"):
        restart()
        st.rerun()

elif st.session_state.stage == "dead_pit":
    st.error("You fall in a deep pit and die.")
    if st.button("Play again"):
        restart()
        st.rerun()

elif st.session_state.stage == "saved_sim":
    st.success("You have found the sim card!")
    st.success("You call for help and you are saved!")
    if st.button("Play again"):
        restart()
        st.rerun()
