from flask import Flask, send_from_directory
import os

app = Flask(__name__, static_folder='report')

@app.route('/')
def index():

    return send_from_directory('report', 'multiqc_report.html')

if __name__ == '__main__':
    app.run(port=5000)