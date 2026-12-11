import os, json, requests
from flask import Flask, request, jsonify
app = Flask(__name__)
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL = "qwen2.5:3b"
BASE_DIR = os.path.expanduser("~/L318-OMEGA")
os.makedirs(os.path.join(BASE_DIR, "outputs"), exist_ok=True)
MEMORY_FILE = os.path.join(BASE_DIR, "memory.json")
def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []
def save_memory(text):
    data = load_memory()
    data.append(text)
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
def ask_ollama(prompt):
    memory_text = " ".join(load_memory()[-5:])
    full_prompt = "Sen Maftuna san. Faqat oddiy ozbek tilida gapir. Qisqa javob ber, 2 ta gapdan oshma. Namuna: Savol: Salom, kim san? Javob: Salom! Men Maftuna, sizning yordamchingizman. Savol: " + prompt + " Javob:"
    try:
        r = requests.post(OLLAMA_URL, json={"model": MODEL, "prompt": full_prompt, "stream": False, "options": {"temperature": 0.3}}, timeout=120)
        return r.json().get("response", "Javob kelmadi").strip()
    except Exception as e:
        return f"Ollama'ga ulanmadi: {e}"
@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "L318 OMEGA ishlayapti", "model": MODEL})
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True)
    msg = data.get("message", "")
    if not msg:
        return jsonify({"error": "message bosh"}), 400
    if msg.startswith("/ls"):
        path = msg.replace("/ls", "").strip() or BASE_DIR
        try:
            return jsonify({"reply": "\n".join(os.listdir(path))})
        except Exception as e:
            return jsonify({"reply": f"Xato: {e}"})
    if msg.startswith("/esla "):
        save_memory(msg.replace("/esla ", ""))
        return jsonify({"reply": "Eslab qoldim"})
    return jsonify({"reply": ask_ollama(msg)})
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=False)
