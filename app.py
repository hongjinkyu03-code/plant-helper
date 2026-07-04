import threading
import webbrowser
from pathlib import Path

from flask import Flask, send_from_directory

BASE = Path(__file__).resolve().parent
app = Flask(__name__)

PORT = 5050

# index.html이 data 폴더의 json을 직접 읽는 구조라
# 서버는 파일을 건네주기만 하면 된다 (GitHub Pages와 동일한 동작).


@app.route("/")
def home():
    return send_from_directory(BASE, "index.html")


@app.route("/data/<path:name>")
def data_file(name):
    return send_from_directory(BASE / "data", name)


if __name__ == "__main__":
    threading.Timer(1.2, lambda: webbrowser.open(f"http://127.0.0.1:{PORT}")).start()
    app.run(host="127.0.0.1", port=PORT, debug=False)
