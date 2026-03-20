from flask import Flask
import os

app = Flask(__name__)

# This is the message template we want to format
messages = "Hello {name}! Welcome to Flask."

@app.route('/')
def wish():
    return messages.format(name=os.getenv("NAME", "John"))

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)