from flask import Flask


@app.route('/')
def home():
    return "welcome to cafe app";

if __name__ =="__main__":
    app.run(debug=True)