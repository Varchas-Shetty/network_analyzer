from flask import Flask
import psutil

app = Flask(__name__)

@app.route("/")

def home():

    net = psutil.net_io_counters()

    return f"""
    <h1>Smart Network Congestion Analyzer</h1>

    <p>Total Upload: {net.bytes_sent/1024/1024:.2f} MB</p>

    <p>Total Download: {net.bytes_recv/1024/1024:.2f} MB</p>
    """

app.run(debug=True)