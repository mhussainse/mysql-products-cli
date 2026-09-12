from flask import Flask

app = Flask(__name__)

@app.route("/health")
def health():
    result = {
        'api_run': True,
        'status': 200
    }
    return result

app.run()