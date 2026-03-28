import datetime 

# Calculating the hash
# in order to add digital
# fingerprints to the blocks
import hashlib

# To store data
# in our blockchain
import json

# Flask is for creating the web
# app and jsonify is for
# displaying the blockchain
from flask import Flask, jsonify, render_template_string


class Blockchain:

    # This function is created
    # to create the very first
    # block and set its hash to "0"
    def __init__(self):
        self.chain = []
        self.create_block(proof=1, previous_hash='0')

    # This function is created
    # to add further blocks
    # into the chain
    def create_block(self, proof, previous_hash):
        block = {'index': len(self.chain) + 1,
                 'timestamp': str(datetime.datetime.now()),
                 'proof': proof,
                 'previous_hash': previous_hash}
        self.chain.append(block)
        return block

    # This function is created
    # to display the previous block
    def print_previous_block(self):
        return self.chain[-1]

    # This is the function for proof of work
    # and used to successfully mine the block
    def proof_of_work(self, previous_proof):
        new_proof = 1
        check_proof = False

        while check_proof is False:
            hash_operation = hashlib.sha256(
                str(new_proof**2 - previous_proof**2).encode()).hexdigest()
            if hash_operation[:5] == '00000':
                check_proof = True
            else:
                new_proof += 1

        return new_proof

    def hash(self, block):
        encoded_block = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(encoded_block).hexdigest()

    def chain_valid(self, chain):
        previous_block = chain[0]
        block_index = 1

        while block_index < len(chain):
            block = chain[block_index]
            if block['previous_hash'] != self.hash(previous_block):
                return False

            previous_proof = previous_block['proof']
            proof = block['proof']
            hash_operation = hashlib.sha256(
                str(proof**2 - previous_proof**2).encode()).hexdigest()

            if hash_operation[:5] != '00000':
                return False
            previous_block = block
            block_index += 1

        return True


# Creating the Web
# App using flask
app = Flask(__name__)

# Create the object
# of the class blockchain
blockchain = Blockchain()


@app.route('/', methods=['GET'])
def home():
        page = """
        <!doctype html>
        <html lang="es">
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Mini Blockchain</title>
            <style>
                :root {
                    --bg: #f6f8ff;
                    --panel: #ffffff;
                    --text: #16203b;
                    --muted: #5e6a8a;
                    --primary: #006d77;
                    --accent: #ff8c42;
                    --border: #dbe2ff;
                }

                * { box-sizing: border-box; }

                body {
                    margin: 0;
                    font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
                    color: var(--text);
                    background: radial-gradient(circle at 10% 0%, #e7edff, transparent 30%),
                                            radial-gradient(circle at 90% 100%, #d8fff1, transparent 35%),
                                            var(--bg);
                    min-height: 100vh;
                    display: grid;
                    place-items: center;
                    padding: 24px;
                }

                .card {
                    width: min(900px, 100%);
                    background: var(--panel);
                    border: 1px solid var(--border);
                    border-radius: 16px;
                    box-shadow: 0 10px 35px rgba(22, 32, 59, 0.12);
                    overflow: hidden;
                }

                .top {
                    padding: 20px 24px;
                    border-bottom: 1px solid var(--border);
                    background: linear-gradient(90deg, #f3fff9, #eef2ff);
                }

                .top h1 {
                    margin: 0;
                    font-size: 1.4rem;
                }

                .top p {
                    margin: 6px 0 0;
                    color: var(--muted);
                }

                .actions {
                    display: flex;
                    flex-wrap: wrap;
                    gap: 10px;
                    padding: 16px 24px;
                    border-bottom: 1px solid var(--border);
                }

                button {
                    border: 0;
                    border-radius: 10px;
                    padding: 10px 14px;
                    font-size: 0.95rem;
                    font-weight: 600;
                    cursor: pointer;
                    transition: transform 0.12s ease, opacity 0.12s ease;
                }

                button:hover {
                    transform: translateY(-1px);
                    opacity: 0.95;
                }

                .mine { background: var(--accent); color: #fff; }
                .chain { background: var(--primary); color: #fff; }
                .valid { background: #2d6a4f; color: #fff; }

                .output {
                    padding: 16px 24px 24px;
                }

                pre {
                    margin: 0;
                    padding: 14px;
                    background: #0f172a;
                    color: #d7e1ff;
                    border-radius: 10px;
                    overflow-x: auto;
                    min-height: 220px;
                    line-height: 1.4;
                    font-size: 0.88rem;
                }
            </style>
        </head>
        <body>
            <main class="card">
                <section class="top">
                    <h1>Interfaz Mini Blockchain</h1>
                    <p>Usa los botones para minar, revisar la cadena y validar su integridad.</p>
                </section>

                <section class="actions">
                    <button class="mine" onclick="callApi('/mine_block')">Minar bloque</button>
                    <button class="chain" onclick="callApi('/get_chain')">Ver cadena</button>
                    <button class="valid" onclick="callApi('/valid')">Validar cadena</button>
                </section>

                <section class="output">
                    <pre id="result">Haz clic en un botón para empezar.</pre>
                </section>
            </main>

            <script>
                async function callApi(path) {
                    const output = document.getElementById('result');
                    output.textContent = 'Cargando...';

                    try {
                        const response = await fetch(path);
                        const data = await response.json();
                        output.textContent = JSON.stringify(data, null, 2);
                    } catch (err) {
                        output.textContent = 'Error al llamar a la API: ' + err;
                    }
                }
            </script>
        </body>
        </html>
        """
        return render_template_string(page)

# Mining a new block


@app.route('/mine_block', methods=['GET'])
def mine_block():
    previous_block = blockchain.print_previous_block()
    previous_proof = previous_block['proof']
    proof = blockchain.proof_of_work(previous_proof)
    previous_hash = blockchain.hash(previous_block)
    block = blockchain.create_block(proof, previous_hash)

    response = {'message': 'A block is MINED',
                'index': block['index'],
                'timestamp': block['timestamp'],
                'proof': block['proof'],
                'previous_hash': block['previous_hash']}

    return jsonify(response), 200

# Display blockchain in json format


@app.route('/get_chain', methods=['GET'])
def display_chain():
    response = {'chain': blockchain.chain,
                'length': len(blockchain.chain)}
    return jsonify(response), 200

# Check validity of blockchain


@app.route('/valid', methods=['GET'])
def valid():
    valid = blockchain.chain_valid(blockchain.chain)

    if valid:
        response = {'message': 'The Blockchain is valid.'}
    else:
        response = {'message': 'The Blockchain is not valid.'}
    return jsonify(response), 200


# Run the flask server locally
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)