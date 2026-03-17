from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/create')
def create():
    return render_template('form.html')

@app.route('/generate', methods=['POST'])
def generate():
    # Récupération sécurisée des champs
    name = request.form.get('name', '')
    job = request.form.get('job', '')
    skills = request.form.get('skills', '')
    email = request.form.get('email', '')
    phone = request.form.get('phone', '')
    address = request.form.get('address', '')
    profile = request.form.get('profile', '')
    experience = request.form.get('experience', '')
    education = request.form.get('education', '')

    return render_template('result.html', 
                           name=name, job=job, skills=skills,
                           email=email, phone=phone, address=address,
                           profile=profile, experience=experience,
                           education=education)

if __name__ == "__main__":
    app.run(debug=True)
