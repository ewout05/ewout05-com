from flask import Flask, render_template
import random

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about', methods=['GET', 'POST'])
def about():
    return render_template('about.html')

@app.route('/projects')
def projects():
    return render_template('projects.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')


# Generate a single random "code-art" line
def generate_code_line(lenght_lines=1):
    # Random values for the line width and color
    accepted_width = [24, 32, 40, 48, 56, 64]#, 72, 80, 96]
    width = random.choice(accepted_width)  # Random width
    width_gray = random.choice(accepted_width)
    times = 5
    colors = ["bg-green-500"] * times + ["bg-blue-500"] * times + ["bg-gray-500"]
    color = random.choice(colors)


    
    return f'<div class="{color} h-2 w-{width}"></div>'+f'<div class="bg-gray-500 h-2 w-{width_gray}"></div>'*lenght_lines

@app.route('/code_design/<times>')
def code_design(times="20"):
    # Generate a number of random code lines
    code_lines = [generate_code_line() for _ in range(int(times))]

    # print(code_lines)

    # Render the HTML with the random lines
    return render_template("code_design.html", code_lines=code_lines)


if __name__ == '__main__':
    # Run the Flask app on 0.0.0.0 so it is reachable from outside the container
    app.run(host='0.0.0.0', port=8080)  # Make sure to use the correct port