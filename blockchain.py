import hashlib
import json
from time import time
from textwrap import dedent
from uuid import uuid4
from flask_cors import CORS

from flask import Flask, jsonify, request

class Blockchain(object):
    def __init__(self):
        self.chain = []
        self.curr_transactions = []

        self.new_block(prev_hash=1, proof=100)

    def new_block(self, proof, prev_hash=None):
        
        block = {
            'index':len(self.chain)+1,
            'timestamp':time(),
            'transactions':self.curr_transactions,  # Creating a new block to add to chain
            'proof':proof,
            'previous_hash':prev_hash,
        }

        self.curr_transactions = []
        self.chain.append(block)
        return block

    def new_transaction(self, sender, recipient, amount):
        

        self.curr_transactions.append({ #Creates a new transaction to add to the list
            'sender':sender,
            'recipient':recipient,
            'amount':amount,
        })

        return self.last_block['index'] + 1


    @staticmethod
    def hash(block):
        
        block_string = json.dumps(block, sort_keys=True).encode() #Hashes a block
        return hashlib.sha256(block_string).hexdigest()

    @property
    def last_block(self):
       
        return self.chain[-1]  #Returns the last block in the chain


    def proof_of_work(self, last_proof):
        proof = 0
        while self.valid_proof(last_proof, proof) is False:
            proof+=1
        return proof
    
    @staticmethod
    def valid_proof(last_proof, proof):
        guess = f'{last_proof}{proof}'.encode()
        guess_hash = hashlib.sha256(guess).hexdigest()
        return guess_hash[:4] == "0000"

# Instantiate our node:
app = Flask(__name__)
CORS(app)


node_id = str(uuid4()).replace('-', '') #Global unique address:


blockchain = Blockchain() #Instantiation of the blockchain

@app.route('/mine', methods=['GET'])
def mine():
    
    last_block = blockchain.last_block #PoW aglos to get the next proof
    last_proof = last_block['proof']
    proof = blockchain.proof_of_work(last_proof)

    
    blockchain.new_transaction(sender=0, recipient=node_id, amount=1) #Reward for proof found

    
    prev_hash = blockchain.hash(last_block)
    block = blockchain.new_block(proof, prev_hash) #Forging the new block

    response = {
        'message': "New Block Forged",
        'index': block['index'],
        'transactions': block['transactions'],
        'proof': block['proof'],
        'previous_hash': block['previous_hash'],
    }

    return jsonify(response), 200

@app.route('/transactions/new', methods=["POST"])
def new_transaction():
    values = request.get_json()

    required = ['sender', 'recipient', 'amount']
    if not all(k in values for k in required):
        return 'Missing values', 400
    
    
    index = blockchain.new_transaction(values['sender'], values['recipient'], values['amount']) #Create a new transaction

    response = {'message': f'Transaction will be added to the Block{index}'}
    return jsonify(response),201

@app.route('/chain', methods=['GET'])
def full_chain():
    response = {
        'chain':blockchain.chain,
        'length':len(blockchain.chain)
    }
    return jsonify(response), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

