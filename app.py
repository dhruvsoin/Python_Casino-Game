
import streamlit as st
import config
import state
from games import guess_number, slot_machine, roulette

# Page Config
st.set_page_config(
    page_title=config.APP_TITLE,
    page_icon=config.APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for Premium Look
st.markdown("""
<style>
    .stApp {
        background-color: #0e1117;
        color: #ffffff;
    }
    .stButton>button {
        background-color: #d4af37;
        color: #000000;
        border-radius: 10px;
        font-weight: bold;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        background-color: #ffd700;
        transform: scale(1.05);
    }
    .stSidebar {
        background-color: #161b22;
    }
    h1, h2, h3 {
        color: #d4af37;
        font-family: 'Helvetica Neue', sans-serif;
    }
    .stMetric {
        background-color: #1f2937;
        padding: 10px;
        border-radius: 8px;
        border: 1px solid #374151;
    }
</style>
""", unsafe_allow_html=True)

# Initialize Session State
state.init_session_state()

# Sidebar Navigation
with st.sidebar:
    st.title(f"{config.APP_ICON} Casino Royale")
    st.markdown("---")
    
    # Display Balance
    st.metric(
        label="💰 Your Balance", 
        value=state.format_currency(state.get_balance()),
        delta=state.get_balance() - config.STARTING_BALANCE if state.get_balance() != config.STARTING_BALANCE else None
    )
    
    st.markdown("---")
    
    menu = st.radio(
        "Navigation",
        ["Home", "Guess the Number", "Slot Machine", "Roulette", "How to Play", "Settings"],
        index=0,
    )
    
    st.markdown("---")
    st.warning("Play Responsibly! This is just a simulation.")

# Main Application Logic
if menu == "Home":
    st.title("Welcome to the Python Casino! 🎲")
    st.markdown("""
    ### Choose a game from the sidebar to start playing.
    
    **Current Features:**
    - verify your luck with **Guess the Number**
    - Spin the **Slot Machine**
    - Bet on **European Roulette**
    
    ### Your Stats
    """)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Games Played", st.session_state.games_played)
    with col2:
        st.metric("Total Winnings", state.format_currency(st.session_state.total_wins))
        
    st.image("https://images.unsplash.com/photo-1596838132731-3301c3fd4317?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80", caption="High Stakes, Big Rewards")

elif menu == "Guess the Number":
    guess_number.play_guess_number()

elif menu == "Slot Machine":
    slot_machine.play_slot_machine()

elif menu == "Roulette":
    roulette.play_roulette()

elif menu == "How to Play":
    st.title("📜 Rules of the House")
    
    st.subheader("1. Guess the Number")
    st.markdown("""
    - **Goal:** Guess the number between 1 and 5.
    - **Payout:** 2x your bet.
    - **Odds:** 1 in 5 chance.
    """)
    
    st.subheader("2. Slot Machine")
    st.markdown("""
    - **Goal:** Spin and match symbols.
    - **Payouts:**
        - 3 Matching Symbols: **5x** bet
        - 2 Matching Symbols: **2x** bet
    """)
    
    st.subheader("3. European Roulette")
    st.markdown("""
    - **Goal:** Predict which number the ball will land on (1-36).
    - **Payout:** **35x** your bet per winning number.
    - **Note:** Bets are split evenly if you choose multiple numbers.
    """)

elif menu == "Settings":
    st.title("⚙️ Settings")
    
    st.write("Current Configuration:")
    new_balance = st.number_input("Reset Balance Amount", value=config.STARTING_BALANCE)
    
    if st.button("Reset Game Data"):
        state.reset_game()
        st.success("Game has been reset!")
        st.rerun()

# Global Game Over Check
if state.handle_game_over():
    st.stop()
