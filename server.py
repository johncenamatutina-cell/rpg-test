from flask import Flask, send_from_directory, jsonify, request
import subprocess
import sys
import os

app = Flask(__name__, static_folder='')

BASE = os.path.dirname(os.path.abspath(__file__))

@app.route('/')
def index():
    return send_from_directory(BASE, 'index.html')

@app.route('/<path:path>')
def static_proxy(path):
    # Serve static files from the project root
    return send_from_directory(BASE, path)

@app.route('/generate', methods=['POST'])
def generate_icons():
    # Run the generator script using the same Python executable
    script = os.path.join(BASE, 'tools', 'generate_icons.py')
    if not os.path.exists(script):
        return jsonify({'status':'error','message':'generator script not found'}), 400

    try:
        proc = subprocess.run([sys.executable, script], capture_output=True, text=True, cwd=BASE, timeout=30)
        out = proc.stdout + "\n" + proc.stderr
        return jsonify({'status':'ok','output': out})
    except subprocess.TimeoutExpired:
        return jsonify({'status':'error','message':'generator timed out'}), 500
    except Exception as e:
        return jsonify({'status':'error','message': str(e)}), 500

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
