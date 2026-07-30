from flask import Flask
app = Flask( name ) @app.route("/")
def home():
    return "Hello! Welcome to Render PaaS." @app.route("/about")
def about():
    return "This application is deployed on Render." 
if  name	== " main ":
    app.run(host="0.0.0.0", port=5000)