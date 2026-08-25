from flask import Flask
app=Flask(__name__)
@app.route("/")
def home():
     return """<html><head><body><center><h1>I AM NAVYASRI</h1><br><h2>I AM FROM RANGAREDDY</h2>"""
if __name__=="__main__":
     app.run(host="0.0.0.0",port=5000)
