from flask import Flask, request, jsonify
import util

app = Flask(__name__)

# VERY IMPORTANT
util.load_saved_artifacts()

@app.route('/')
def home():
    return 'Server is running!'

@app.route('/get_location_names')
def get_location_name():
    response = jsonify({
        'location': util.get_location_names()
    })
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response

@app.route('/predict_home_price', methods=['POST'])
def predict_home_price():
    total_sqft = float(request.form['total_sqft'])
    location_name = request.form['location_name']
    bhk = int(request.form['bhk'])
    bath = int(request.form['bath'])

    response = jsonify({
        'estimated_price': util.get_estimated_price(
            total_sqft, location_name, bhk, bath
        )
    })
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response

if __name__ == '__main__':
    print("Starting Python Flask Server For Home Price Prediction...")
    app.run()

