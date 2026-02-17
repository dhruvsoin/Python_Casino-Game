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

# Custom CSS for Premium Casino Theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=Inter:wght@400;600;700&display=swap');
    
    /* Main App Background */
    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        color: #ffffff;
    }
    
    /* Main content area */
    .main {
        background: transparent;
    }
    
    /* All text should be visible */
    body, p, div, span, label {
        color: #ffffff !important;
    }
    
    /* Premium Button Styling */
    .stButton>button {
        background: linear-gradient(135deg, #d4af37 0%, #f4d03f 100%);
        color: #000000 !important;
        border: 2px solid #ffd700;
        border-radius: 12px;
        font-weight: 700;
        font-family: 'Inter', sans-serif;
        padding: 12px 32px;
        font-size: 16px;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        box-shadow: 0 4px 15px rgba(212, 175, 55, 0.4);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #ffd700 0%, #ffed4e 100%);
        transform: translateY(-2px) scale(1.05);
        box-shadow: 0 6px 25px rgba(212, 175, 55, 0.6);
        border-color: #fff;
    }
    
    /* Sidebar Styling */
    .stSidebar {
        background: linear-gradient(180deg, #0f1419 0%, #1a1a2e 100%);
        border-right: 2px solid rgba(212, 175, 55, 0.3);
    }
    
    /* Headers with Glow */
    h1 {
        color: #ffd700 !important;
        font-family: 'Playfair Display', serif !important;
        font-weight: 900 !important;
        text-align: center;
        font-size: 3rem !important;
        text-shadow: 0 0 20px rgba(255, 215, 0, 0.6);
        letter-spacing: 2px;
        margin-bottom: 1.5rem;
    }
    
    h2 {
        color: #dc143c !important;
        font-family: 'Playfair Display', serif !important;
        font-weight: 700 !important;
        font-size: 1.8rem !important;
        text-shadow: 0 0 15px rgba(220, 20, 60, 0.5);
        letter-spacing: 1.5px;
    }
    
    h3 {
        color: #d4af37 !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 600 !important;
        text-shadow: 0 0 10px rgba(212, 175, 55, 0.4);
    }
    
    /* Metric Cards */
    .stMetric {
        background: linear-gradient(135deg, rgba(26, 10, 26, 0.6) 0%, rgba(10, 14, 39, 0.6) 100%);
        padding: 20px;
        border-radius: 16px;
        border: 2px solid rgba(212, 175, 55, 0.3);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
        transition: all 0.3s ease;
    }
    
    .stMetric:hover {
        transform: translateY(-5px);
        border-color: rgba(255, 215, 0, 0.6);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.5);
    }
    
    .stMetric label {
        color: #d4af37 !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stMetric [data-testid="stMetricValue"] {
        color: #ffd700 !important;
        font-family: 'Playfair Display', serif !important;
        font-weight: 700 !important;
        font-size: 2rem !important;
    }
    
    .stMetric [data-testid="stMetricDelta"] {
        color: #32cd32 !important;
    }
    
    /* Radio Buttons */
    .stRadio > label {
        color: #d4af37 !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stRadio label {
        color: #ffffff !important;
    }
    
    /* Input Fields */
    .stNumberInput > div > div > input,
    .stSelectbox > div > div > select {
        background: rgba(26, 10, 26, 0.6) !important;
        color: #ffd700 !important;
        border: 2px solid rgba(212, 175, 55, 0.3) !important;
        border-radius: 8px;
        font-family: 'Inter', sans-serif;
        font-weight: 600;
    }
    
    .stNumberInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus {
        border-color: #ffd700 !important;
        box-shadow: 0 0 15px rgba(255, 215, 0, 0.3);
    }
    
    /* Warning Box */
    .stAlert {
        background: linear-gradient(135deg, rgba(220, 20, 60, 0.2) 0%, rgba(139, 0, 0, 0.2) 100%);
        border-left: 4px solid #dc143c;
        border-radius: 8px;
        color: #ffffff !important;
    }
    
    /* Success Box */
    .stSuccess {
        background: linear-gradient(135deg, rgba(50, 205, 50, 0.2) 0%, rgba(34, 139, 34, 0.2) 100%);
        border-left: 4px solid #32cd32;
        border-radius: 8px;
        color: #ffffff !important;
    }
    
    /* Divider */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, rgba(212, 175, 55, 0.5), transparent);
        margin: 2rem 0;
    }
    
    /* Image Styling */
    .stImage {
        border-radius: 16px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.6);
        border: 2px solid rgba(212, 175, 55, 0.2);
    }
    
    /* Markdown Text */
    .stMarkdown {
        font-family: 'Inter', sans-serif;
        line-height: 1.8;
        color: #ffffff !important;
    }
    
    .stMarkdown p {
        color: #e0e0e0 !important;
    }
    
    .stMarkdown strong {
        color: #ffd700 !important;
    }
    
    .stMarkdown em {
        color: #d4af37 !important;
    }
    
    /* Columns */
    [data-testid="column"] {
        background: rgba(26, 10, 26, 0.3);
        padding: 20px;
        border-radius: 12px;
        border: 1px solid rgba(212, 175, 55, 0.2);
        transition: all 0.3s ease;
    }
    
    [data-testid="column"]:hover {
        background: rgba(26, 10, 26, 0.5);
        border-color: rgba(212, 175, 55, 0.4);
        box-shadow: 0 8px 24px rgba(212, 175, 55, 0.1);
    }
</style>
""", unsafe_allow_html=True)

# Initialize Session State
state.init_session_state()

# Sidebar Navigation
with st.sidebar:
    st.markdown("""
    <h1 style='text-align: center; color: #ffd700; font-family: "Playfair Display", serif; 
               font-size: 2.5rem; text-shadow: 0 0 20px rgba(255, 215, 0, 0.8); 
               margin-bottom: 0;'>
        🎰 CASINO<br/>ROYALE 🎰
    </h1>
    """, unsafe_allow_html=True)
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
    st.title("🎰 WELCOME TO CASINO ROYALE �")
    st.markdown("""
    <div style='text-align: center; font-size: 1.2rem; color: #d4af37; margin-bottom: 2rem;'>
        <em>Where Fortune Favors the Bold</em>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    ### 🎯 PREMIUM GAMING EXPERIENCE
    
    Step into the world of high-stakes entertainment with our exclusive collection of casino classics:
    
    🎲 **Guess the Number** - Test your intuition and win big!  
    🎰 **Slot Machine** - Spin the reels for massive jackpots!  
    🔴 **European Roulette** - Place your bets on the wheel of fortune!
    
    """)
    
    st.markdown("---")
    st.markdown("### 📊 YOUR PERFORMANCE")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("🎮 Games Played", st.session_state.games_played)
    with col2:
        st.metric("💰 Total Winnings", state.format_currency(st.session_state.total_wins))
    with col3:
        profit = st.session_state.balance - config.STARTING_BALANCE
        st.metric("📈 Net Profit", state.format_currency(profit), delta=state.format_currency(profit))
        
    st.markdown("---")
    st.image("https://images.unsplash.com/photo-1596838132731-3301c3fd4317?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80", caption="🌟 High Stakes, Bigger Rewards 🌟")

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
