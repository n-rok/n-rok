from flask import Flask, request, jsonify
import time

app = Flask(__name__)

messages_queue = {}

@app.route('/')
def index():
    return "N-Rok Server Active", 200

@app.route('/send', methods=['POST'])
def send_message():
    try:
        data = request.json
        target_id = data.get('to')
        packet = {
            "sender": data.get('sender'),
            "content": data.get('content'),
            "timestamp": int(time.time())
        }
        if target_id not in messages_queue:
            messages_queue[target_id] = []
        messages_queue[target_id].append(packet)
        return jsonify({"status": "ok"}), 200
    except:
        return jsonify({"status": "error"}), 400

@app.route('/get/<user_id>', methods=['GET'])
def get_messages(user_id):
    if user_id in messages_queue:
        msgs = messages_queue.pop(user_id)
        return jsonify({"messages": msgs}), 200
    return jsonify({"messages": []}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
