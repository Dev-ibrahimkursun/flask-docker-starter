from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello from Dockerized App! Environment: " + os.environ.get('ENV', 'Development')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)