from flask import Flask, render_template, request
import urllib.parse

app = Flask(__name__)

@app.route('/')
def home():

    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():

    prompt = request.form['prompt']

    encoded_prompt = urllib.parse.quote(prompt)

    image_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1024&height=1024&seed=1"

    return render_template(
        'index.html',
        image=image_url
    )

if __name__ == '__main__':

    app.run(debug=True)