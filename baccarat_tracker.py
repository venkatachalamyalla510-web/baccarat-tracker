import streamlit as st
import random
import pandas as pd

# --- Baccarat Card Probabilities Tracker (8 Decks) ---
# Initialize decks
@st.cache_data
def init_shoe():
    ranks = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
    deck = []
    for rank in ranks:
        if rank == 'A':
            value = 1
        elif rank in ['10', 'J', 'Q', 'K']:
            value = 0
        else:
            value = int(rank)
        deck.append({'rank': rank, 'value': value})
    shoe = deck * 4 * 8  # 4 suits × 8 decks
    return shoe

if "shoe" not in st.session_state:
    st.session_state.shoe = init_shoe()
if "history" not in st.session_state:
    st.session_state.history = []

st.title("🎴 Baccarat 8-Deck Probability Tracker")

# --- Show current status ---
st.write(f"**Cards remaining:** {len(st.session_state.shoe)}")

# --- Add dealt card manually ---
rank = st.selectbox("Select a card that was dealt:", 
                    ['A','2','3','4','5','6','7','8','9','10','J','Q','K'])
if st.button("Remove Card from Shoe"):
    for i, card in enumerate(st.session_state.shoe):
        if card['rank'] == rank:
            st.session_state.shoe.pop(i)
            break
    st.success(f"Removed one {rank} from the shoe.")

# --- Simulate next round ---
if st.button("Play Next Round"):
    if len(st.session_state.shoe) < 6:
        st.warning("Not enough cards to deal another round.")
    else:
        # Deal cards
        random.shuffle(st.session_state.shoe)
        player = [st.session_state.shoe.pop(), st.session_state.shoe.pop()]
        banker = [st.session_state.shoe.pop(), st.session_state.shoe.pop()]
        player_score = sum(c['value'] for c in player) % 10
        banker_score = sum(c['value'] for c in banker) % 10
        if player_score > banker_score:
            outcome = "PLAYER"
        elif banker_score > player_score:
            outcome = "BANKER"
        else:
            outcome = "TIE"
        st.session_state.history.append(outcome)
        st.success(f"Round result: {outcome}")

# --- Display trend (Big Road style) ---
st.subheader("📊 Outcome Trend")
if st.session_state.history:
    df = pd.DataFrame(st.session_state.history, columns=["Outcome"])
    st.line_chart(df["Outcome"].apply(lambda x: 1 if x=="BANKER" else (-1 if x=="PLAYER" else 0)))
else:
    st.info("No rounds played yet.")

# --- Reset button ---
if st.button("Reset Game"):
    st.session_state.shoe = init_shoe()
    st.session_state.history = []
    st.success("Shoe and history reset successfully!")
