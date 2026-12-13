
# Solana Paper Trading Bot

import time
from datetime import datetime

# Configuration
MIN_LIQUIDITY = 10000
MIN_VOLUME = 5000
MIN_TRANSACTIONS = 20

def start_bot():
    print("Solana Paper Trading Bot démarré !")
    print("Mode : SIMULATION")
    print("Liquidité minimale :", MIN_LIQUIDITY)
    print("Volume minimal :", MIN_VOLUME)
    print("Transactions minimales :", MIN_TRANSACTIONS)
    print("Heure de démarrage :", datetime.now())

if __name__ == "__main__":
    start_bot()
