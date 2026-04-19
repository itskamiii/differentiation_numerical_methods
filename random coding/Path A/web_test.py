from flask import Flask

app = Flask(__name__)

@app.route('/')

def home():
    return "<h1>Welcome to Cainta Customs</h1><p>We are open for business!</p>"

@app.route("/mechanic")
def mechanic():
    return "<h2>Mechanic on Duty: Jandell Ang</h2>"

if __name__ == "__main__":
    app.run(debug=True)