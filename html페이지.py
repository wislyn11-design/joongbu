from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1 style='color:blue;'>Flask 웹페이지</h1>
    <p>이건 진짜 웹입니다 😎</p>
    """

if __name__ == '__main__':
    app.run(debug=True의)