
import config
import state
import streamlit as st
import random
import time

def play_guess_number():
    st.header("🎰 Guess the Number")
    st.markdown("""
    I'm thinking of a number between **1** and **5**.
    If you guess correctly, you win **2x** your bet!
    """)
    
    current_balance = state.get_balance()
    st.metric("Current Balance", state.format_currency(current_balance))

    if current_balance < config.MIN_BET:
        st.error("You don't have enough money to play!")
        if st.button("Reset Balance"):
            state.reset_game()
            st.rerun()
        return

    # Use a form to capture inputs
    with st.form("guess_number_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            bet_amount = st.number_input(
                "Bet Amount ($)", 
                min_value=config.MIN_BET, 
                max_value=min(current_balance, config.MAX_BET), 
                value=config.MIN_BET,
                step=10
            )
            
        with col2:
            guess = st.slider(
                "Your Guess", 
                min_value=config.GUESS_MIN, 
                max_value=config.GUESS_MAX, 
                value=3
            )
            
        submitted = st.form_submit_button("Place Bet & Guess")

    if submitted:
        # Validate Bet
        if not state.place_bet(int(bet_amount)):
             st.error("Insufficient funds for this bet.")
             return

        # Animation
        result_placeholder = st.empty()
        # Initial flashy text
        result_placeholder.markdown("### 🎲 Rolling the dice...")
        time.sleep(1)
        
        # Determine Outcome
        secret_number = random.randint(config.GUESS_MIN, config.GUESS_MAX)
        
        # Reveal
        if guess == secret_number:
            winnings = int(bet_amount * config.GUESS_MULTIPLIER)
            state.update_balance(winnings)
            
            result_placeholder.success(f"### 🎉 Correct! The number was {secret_number}!")
            st.balloons()
            st.success(f"You won **{state.format_currency(winnings)}**! New Balance: **{state.format_currency(state.get_balance())}**")
        else:
            result_placeholder.error(f"### ❌ Wrong! The number was {secret_number}.")
            st.error(f"You lost **{state.format_currency(bet_amount)}**. Better luck next time!")
            
        st.info(f"Your Guess: {guess} | Winning Number: {secret_number}")

if __name__ == "__main__":
    play_guess_number()
