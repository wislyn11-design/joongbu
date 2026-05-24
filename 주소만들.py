from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "홈 페이지입니다"

@app.route('/hi')
def hi():
    return "여기는 /hi 페이지입니다!"

@app.route('/student')
def student():
    return "학생 페이지입니다"
@app.route('/jb')
def jb():
    return "중부대학교 페이지입니다"
if __name__ == '__main__':
    app.run(debug=True)