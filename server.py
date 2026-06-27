from flask import Flask, render_template
from datetime import datetime

app=Flask(__name__)

@app.route("/")
def hello():
    cyear= datetime.now().year
    return render_template("index.html",year=cyear)

if __name__=="__main__":
    app.run()