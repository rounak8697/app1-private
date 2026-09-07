from flask import Flask, jsonify
app = Flask(__name__)

@app.get("/")
def hello():
    return jsonify({
        "message": "Hello from app1-private",
        "version": "1.0.0",
        "name": "app1-private"
        })
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)