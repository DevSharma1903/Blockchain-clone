# Mini Blockchain (Flask)

A tiny proof-of-work blockchain with a simple API and optional frontend.

Each mined block:
- runs PoW (hash must start with `0000`)
- includes pending transactions
- gives miner reward = 1 coin

## Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt