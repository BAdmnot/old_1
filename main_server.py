from flask import Flask, render_template, request, redirect
from flask_bootstrap import Bootstrap
from datetime import timezone, timedelta, datetime

app = Flask(__name__)
Bootstrap(app)


@app.route('/')
def main_page():
    return 'test'


@app.route('/all_cells')
def return_data():
    with open('all_cells.txt', 'r') as file:
        data = file.read()
    return data


@app.route('/add_cells', methods=['GET', 'POST'])
def update_data():
    x = request.form.get('x')
    y = request.form.get('y')
    color = request.form.get('color')
    print(x, y, color)
    with open('all_cells.txt', 'a+') as file:
        file.write(x+'  '+y+'  '+color+'\n')
    return 'successful'


if __name__ == '__main__':
    app.run(debug=True)