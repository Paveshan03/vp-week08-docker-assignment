from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Docker Web App</title>
        <style>
            body { font-family: Arial, sans-serif; background: #f2f6fc;
                   text-align: center; padding: 70px 20px; }
            .card { background: white; max-width: 620px; margin: auto;
                    padding: 35px; border-radius: 14px;
                    box-shadow: 0 5px 18px #00000018; }
            h1 { color: #1769aa; }
            p { color: #444; font-size: 18px; }
            .status { color: #16803c; font-weight: bold; }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Hello from Docker!</h1>
            <p>My Week 08 DevOps assignment is running successfully.</p>
            <p class="status">Application status: Running</p>
            <p>Python + Flask inside a Docker container</p>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
