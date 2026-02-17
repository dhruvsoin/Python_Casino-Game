
import streamlit as st
import random
import time
import config
import state

def play_slot_machine():
    st.header("🎰 The Lucky Slots")
    st.markdown("""
    Spin the reels to win big!
    - **3 Matching Symbols**: Win **5x** your bet!
    - **2 Matching Symbols**: Win **2x** your bet!
    """)
    
    current_balance = state.get_balance()
    st.metric("Current Balance", state.format_currency(current_balance))

    if current_balance < config.MIN_BET:
        st.error("You don't have enough money to play!")
        if st.button("Reset Balance"):
            state.reset_game()
            st.rerun()
        return

    # Bet Input
    with st.form("slot_machine_form"):
        bet_amount = st.number_input(
            "Bet Amount ($)", 
            min_value=config.MIN_BET, 
            max_value=current_balance, 
            value=config.MIN_BET,
            step=10
        )
        spin_button = st.form_submit_button("SPIN! 🎰")
    
    if spin_button:
        if not state.place_bet(int(bet_amount)):
             st.error("Insufficient funds for this bet.")
             return
             
        # Placeholder for reels
        col1, col2, col3 = st.columns(3)
        with col1:
             p1 = st.empty()
        with col2:
             p2 = st.empty()
        with col3:
             p3 = st.empty()
        
        # Animation loop
        for _ in range(10):
            p1.markdown(f"# {random.choice(config.SLOT_SYMBOLS)}")
            p2.markdown(f"# {random.choice(config.SLOT_SYMBOLS)}")
            p3.markdown(f"# {random.choice(config.SLOT_SYMBOLS)}")
            time.sleep(0.1)
            
        # Final Result
        result_reels = [random.choice(config.SLOT_SYMBOLS) for _ in range(3)]
        p1.markdown(f"# {result_reels[0]}")
        p2.markdown(f"# {result_reels[1]}")
        p3.markdown(f"# {result_reels[2]}")
        
        # Check Win Conditions
        unique_symbols = len(set(result_reels))
        
        if unique_symbols == 1:
            # Jackpot!
            winnings = bet_amount * config.SLOT_PAYOUT_3_MATCH
            state.update_balance(winnings)
            st.balloons()
            st.success(f"### JACKPOT! 🎉 You won {state.format_currency(winnings)}!")
        elif unique_symbols == 2:
            # 2 Match
            winnings = bet_amount * config.SLOT_PAYOUT_2_MATCH
            state.update_balance(winnings)
            st.success(f"### Nice! 2 Matches! You won {state.format_currency(winnings)}!")
        else:
            # Loss
            st.error(f"Better luck next time. You lost {state.format_currency(bet_amount)}.")
            
        st.info(f"New Balance: {state.format_currency(state.get_balance())}")
