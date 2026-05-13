from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "Taxi API is running on Flask"})

@app.route('/predict')
def predict():
    return jsonify({"prediction": "Taxi fare will be 250 rupees"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)

