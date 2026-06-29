from flask import Flask


app = Flask(__name__)


@app.route("/")
def home():
        return "Hello Manoj"
    
app.run(debug=True, host="0.0.0.0", port=5000)
    
    