
import streamlit as st
import config
import state
import random
import time

def parse_bet_numbers(input_str):
    try:
        numbers = [int(x.strip()) for x in input_str.split(",") if x.strip()]
        valid_numbers = [n for n in numbers if n in config.ROULETTE_NUMBERS]
        if len(numbers) != len(valid_numbers):
             return None, "Some numbers are out of range (1-36)."
        if not numbers:
             return None, "Please enter at least one number."
        return numbers, None
    except ValueError:
        return None, "Invalid format. Please enter numbers separated by commas (e.g., 1, 2, 3)."

def play_roulette():
    st.header("🎡 European Roulette")
    st.markdown("""
    Bet on numbers between **1** and **36**.
    Winning pays **35x** your bet per number!
    Your total bet is split evenly across your chosen numbers.
    """)
    
    current_balance = state.get_balance()
    st.metric("Current Balance", state.format_currency(current_balance))

    if current_balance < config.MIN_BET:
        st.error("You don't have enough money to play!")
        if st.button("Reset Balance"):
            state.reset_game()
            st.rerun()
        return

    # Inputs
    with st.form("roulette_form"):
        col1, col2 = st.columns(2)
        
        with col1:
             bet_amount = st.number_input(
                "Total Bet Amount ($)", 
                min_value=config.MIN_BET, 
                max_value=current_balance, 
                value=config.MIN_BET,
                step=10
            )
            
        with col2:
             bet_numbers_str = st.text_input(
                "Your Numbers (1-36)", 
                help="Enter numbers separated by commas, e.g., '5, 12, 18'",
                placeholder="5, 12, 18"
            )
        
        spin_button = st.form_submit_button("SPIN! 🎡")
    
    if spin_button:
        # Validate Numbers
        chosen_numbers, error = parse_bet_numbers(bet_numbers_str)
        if error:
             st.error(error)
             return

        # Validate Balance
        if not state.place_bet(int(bet_amount)):
             st.error("Insufficient funds for this bet.")
             return
             
        # Calculate bet per number
        bet_per_number = bet_amount / len(chosen_numbers)
        
        # Animation
        result_placeholder = st.empty()
        result_placeholder.markdown("### 🎲 Ball is spinning...")
        time.sleep(1)
        
        for _ in range(10):
            result_placeholder.markdown(f"## {random.randint(1, 36)}")
            time.sleep(0.1)
            
        winning_number = random.randint(1, 36)
        result_placeholder.markdown(f"# 🎯 {winning_number}")
        
        # Check Winner
        if winning_number in chosen_numbers:
             winnings = bet_per_number * config.ROULETTE_PAYOUT
             total_payout = start_balance_plus_winnings = bet_amount + winnings # Wait, payout logic: logic is net profit or total return?
             # Standard roulette: if you bet $1 on a number and win, you get $35 profit + $1 back = $36 total.
             # My logic:
             # state.place_bet deducted the bet.
             # So I need to add back the bet amount (if logic is net return) + winnings.
             # The user prompt: "If the winning number is among chosen numbers, pay 35x per winning number (standard roulette style), otherwise the bet is lost."
             # It means profit is 35x. So total return is 36x.
             # But here bet is split.
             # Example: Bet $10 on one number. Win. Profit $350. Total return $360.
             # Example 2: Bet $10 on 2 numbers ($5 each). One wins.
             # Winning number gets 35 * $5 = $175. Plus original $5?
             # Standard: yes. You get your chip back plus 35 chips.
             # So payout = (bet_per_number * 35) + bet_per_number = bet_per_number * 36.
             
             total_return = bet_per_number * 36
             state.update_balance(int(total_return))
             
             st.balloons()
             st.success(f"### You Won on {winning_number}! Payout: {state.format_currency(int(total_return))}")
             st.caption(f"Payout Calculation: ${bet_per_number:.2f} (Bet per number) × 36 = ${total_return:.2f}")
        else:
             st.error(f"### No Match. Winning number was {winning_number}.")
             st.info(f"You checked: {', '.join(map(str, chosen_numbers))}")
             st.error(f"You lost {state.format_currency(bet_amount)}.")
        
        st.info(f"New Balance: {state.format_currency(state.get_balance())}")
