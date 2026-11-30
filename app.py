from flask import Flask


@app.route('/')
def home():
    return "welcome to cafe app";

@app.route('/login')
def login():
    return "login successful"

if __name__ =="__main__":
    app.run(debug=True)