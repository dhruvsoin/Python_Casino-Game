
# 🎰 Python Casino Game

A production-ready Casino Game web application built with Python and Streamlit.
Inspired by classic casino games, this app features a shared balance system, robust betting logic, and a premium dark-themed UI.

## 🎮 Games Included

1.  **Guess the Number**
    *   Guess a number between 1 and 5.
    *   Win 2x your bet if correct!
2.  **Slot Machine**
    *   Spin the reels with emojis.
    *   Match 3 symbols for 5x payout.
    *   Match 2 symbols for 2x payout.
3.  **European Roulette**
    *   Bet on numbers 1-36.
    *   Win 35x your bet per winning number.

## 🛠 Tech Stack

*   **Python 3.10+**
*   **Streamlit** (Frontend & Backend)
*   **UV** (Dependency Management)

## 🚀 Installation & Running

### Prerequisites

*   Python 3.10 or higher
*   `uv` installed (recommended) or `pip`

### Steps

1.  **Clone the repository** (if you haven't already).
2.  **Install dependencies**:
    ```bash
    uv sync
    # OR with pip
    pip install streamlit
    ```
3.  **Run the application**:
    ```bash
    streamlit run app.py
    ```

## 📂 Project Structure

```
├── app.py                # Main entry point and navigation
├── config.py             # Configuration constants (balance, payouts)
├── state.py              # Session state management helper
├── games/                # Game modules
│   ├── guess_number.py   # Guess the Number logic
│   ├── slot_machine.py   # Slot Machine logic
│   └── roulette.py       # Roulette logic
└── README.md             # This file
```

## ⚙️ Configuration

You can adjust game settings in `config.py`:
*   `STARTING_BALANCE`: Initial player money.
*   `MIN_BET` / `MAX_BET`: Betting limits.
*   `SLOT_SYMBOLS`: Customize the slot machine emojis.

## 🤝 Contributing

Feel free to fork and submit PRs!

---
Made with ❤️ by Antigravity
