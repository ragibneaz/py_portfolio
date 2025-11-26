from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    projects = [
        {
            "title": "Chatbot CLI",
            "description": "A simple command-line chatbot built with Python.",
            "link": "https://github.com/ragibneaz/chat_bot"
        },
        {
            "title": "Portfolio Website",
            "description": "This responsive portfolio website built with Flask.",
            "link": "#"
        }
    ]
    return render_template('index.html', projects=projects)

if __name__ == '__main__':
    app.run(debug=True)
