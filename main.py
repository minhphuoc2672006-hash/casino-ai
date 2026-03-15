from flask import Flask
import threading
import time

app = Flask(__name__)

@app.route("/")
def home():
    return "Casino AI Running"

def ai():
    while True:
        print("AI đang phân tích cầu...")
        time.sleep(10)

threading.Thread(target=ai).start()

app.run(host="0.0.0.0", port=3000)
