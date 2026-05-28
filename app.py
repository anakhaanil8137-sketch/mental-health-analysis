from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/quiz')
def quiz():
    return render_template('quiz.html')

@app.route('/analyze', methods=['POST'])
def analyze():

    sleep = int(request.form['sleep'])
    stress = int(request.form['stress'])
    exercise = request.form['exercise']
    anxiety = request.form['anxiety']
    water = int(request.form['water'])
    screen = int(request.form['screen'])

    score = 100
    advice = []

    if sleep < 6:
        score -= 20
        advice.append("Improve your sleep schedule.")

    if stress > 7:
        score -= 25
        advice.append("Practice meditation daily.")

    if exercise == "no":
        score -= 15
        advice.append("Exercise for at least 30 minutes.")

    if anxiety == "yes":
        score -= 15
        advice.append("Take regular breaks and talk with trusted people.")

    if water < 2:
        score -= 10
        advice.append("Drink more water.")

    if screen > 6:
        score -= 15
        advice.append("Reduce screen time before sleep.")

    return render_template(
        'quiz.html',
        score=score,
        advice=advice
    )

if __name__ == '__main__':
    app.run(debug=True)