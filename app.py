from flask import Flask ,render_template , request , redirect , session
from db import Base , engine , sessionLocal
import models
import pypdf2
import docx
import json
app = Flask(__name__)

@app.route("/")
def home():
    return " app  is runing"
if __name__ == "__main__":
    app.run(debug=True)