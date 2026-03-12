from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# fake database
cars = [
    {
        "id": 1,
        "model": "BMW M3",
        "price": 150000
    },
    {
        "id": 2,
        "model": "Audi RS6",
        "price": 180000
    },
        {
        "id": 3,
        "model": "Outlander 3",
        "price": 1000000
    }
]

# GET all cars
@app.route('/cars', methods=['GET'])
def get_cars():
    return jsonify(cars)


# GET car by id
@app.route('/cars/<int:id>', methods=['GET'])
def get_car(id):
    for car in cars:
        if car["id"] == id:
            return jsonify(car)
    return jsonify({"error": "Car not found"}), 404


# ADD car
@app.route('/cars', methods=['POST'])
def add_car():
    data = request.json

    new_car = {
        "id": len(cars) + 1,
        "model": data["model"],
        "price": data["price"]
    }

    cars.append(new_car)

    return jsonify(new_car), 201


# UPDATE car
@app.route('/cars/<int:id>', methods=['PUT'])
def update_car(id):

    data = request.json

    for car in cars:
        if car["id"] == id:
            car["model"] = data["model"]
            car["price"] = data["price"]
            return jsonify(car)

    return jsonify({"error": "Car not found"}), 404


# DELETE car
@app.route('/cars/<int:id>', methods=['DELETE'])
def delete_car(id):

    for car in cars:
        if car["id"] == id:
            cars.remove(car)
            return jsonify({"message": "Car deleted"})

    return jsonify({"error": "Car not found"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)