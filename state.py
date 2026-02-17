
import streamlit as st
import config

def init_session_state():
    """Initializes the session state for the user."""
    if "balance" not in st.session_state:
        st.session_state.balance = config.STARTING_BALANCE
    if "games_played" not in st.session_state:
        st.session_state.games_played = 0
    if "total_wins" not in st.session_state:
        st.session_state.total_wins = 0

def get_balance() -> int:
    """Returns the current balance."""
    return st.session_state.get("balance", config.STARTING_BALANCE)

def update_balance(amount: int):
    """Updates the balance by adding the amount (positive for win, negative for loss/bet)."""
    st.session_state.balance += amount
    if amount > 0:
        st.session_state.total_wins += amount

def can_afford(bet: int) -> bool:
    """Checks if the user can afford the bet."""
    return config.MIN_BET <= bet <= get_balance()

def reset_game():
    """Resets the game state (balance, stats)."""
    st.session_state.balance = config.STARTING_BALANCE
    st.session_state.games_played = 0
    st.session_state.total_wins = 0
    st.success(f"Balance has been reset to ${config.STARTING_BALANCE}!")

def place_bet(bet_amount: int) -> bool:
    """
    Attempts to place a bet.
    Returns True if successful (balance deducted), False otherwise.
    """
    if not can_afford(bet_amount):
        return False
    
    update_balance(-bet_amount)
    st.session_state.games_played += 1
    return True

def handle_game_over():
    """Checks if balance is <= 0 and displays Game Over screen."""
    balance = get_balance()
    if balance <= 0:
        st.error("Game Over! You have run out of money.")
        st.image("https://media.giphy.com/media/l2Je2skq1W5rJm7de/giphy.gif", caption="Better luck next time!", width=300)
        if st.button("Reset Balance & Play Again"):
            reset_game()
            st.rerun()
        return True
    return False

def format_currency(amount):
    return f"${amount:,}"
