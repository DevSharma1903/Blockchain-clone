# Mini Blockchain (Flask)

A tiny proof-of-work blockchain with a API and frontend.

Each mined block:
- runs PoW 
- includes pending transactions
- gives reward = 1 coin

## Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt