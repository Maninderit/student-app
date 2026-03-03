from flask import Flask
app = Flask(__name__)


@app.route("/")
def hello():
   return "CloudAN Classes Manual build running with AWS EC2 & Docker🚀"


if __name__ == "__main__":
   app.run(host="0.0.0.0", port=5000)
