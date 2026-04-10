from flask import Flask, request
import csv

# create flask app
app = Flask(__name__)

# home route
@app.route('/')
def home():
    return "Flask CSV Backend Running"

# add data route
@app.route('/add', methods=['POST'])
def add_data():
    data = request.form

    with open('data.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([
            data['name'],
            data['experience'],
            data['schooling'],
            data['cgpa'],
            data['dept'],
            data['currently_working'],
            data['address'],
            data['projects']
        ])

    return "Data Added Successfully"

# get data
@app.route('/get')
def get_data():
    with open('data.csv', 'r') as file:
        return file.read()

# run app
if __name__ == '__main__':
    app.run(debug=True)