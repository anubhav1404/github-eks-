from flask import Flask, request, jsonify
from transformers import pipeline

app = Flask(__name__)
generator = pipeline("text-generation", model="distilgpt2")

@app.route("/")
def index():
    return {"status": "LLM Inference Running"}

@app.route("/generate", methods=["POST"])
def generate():
    prompt = request.json.get("prompt", "")
    result = generator(prompt, max_length=50, num_return_sequences=1)
    return jsonify(result[0])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

