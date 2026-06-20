from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

@app.route('/')
def index():
    return "This is index page"

@app.route('/brew/<string:type>/')
def brew(type: str):
    return f"Executed: {escape(type)}"