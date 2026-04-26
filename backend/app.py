from flask import Flask
from flask_cors import CORS
from routes.timetable import timetable_bp
from routes.data import data_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(timetable_bp, url_prefix='/api/timetable')
app.register_blueprint(data_bp, url_prefix='/api/data')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
