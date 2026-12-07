import streamlit as st
import random
import time
# Page title
st.title("(☞ﾟヮﾟ)☞Rock,Paper,Scissors")
st.write("Choose your move and play aganist the computer")
#Store the possible choice
choices=["rock","paper","scissor"]
if "player_score" not in st.session_state:
    st.session_state.player_score=0
if "computer_score" not in st.session_state:
    st.session_state.computer_score=0
#player chooses
player_choice=st.radio(
    "Choose your move:",
    choices,
    horizontal=True
)
# play button
if st.button("play"):
    computer_choice= random.choice(choices)

    st.write("### Your choice:",player_choice)

    computer_decision_box=st.empty()
    for i in range(20):
        flicker=random.choice(choices)
        computer_decision_box.write(f"### Computer is thinking...{flicker}")
        time.sleep(0.08 + i * 0.02)
    
    #YOU NEED TO DISPLAY COMPUTER CHOICE HERE...
    
    if ((player_choice=="" and computer_choice=="")
         or
         (player_choice=="" and computer_choice=="")
         or
         (player_choice=="" and computer_choice=="")):
         st.success("U WIN")
    elif player_choice==computer_choice:
          st.info("DRAW")
    else:
         st.error("U LOSE")

    
