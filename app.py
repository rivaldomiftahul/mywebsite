from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Halo Alzio 🚀</h1><p>Website pertama saya!</p>"

if __name__ == "__main__":
    app.run ()
