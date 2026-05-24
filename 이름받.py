from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "주소 뒤에 /name/이름 을 입력해보세요!"

@app.route('/name/<username>')
def name(username):
    return f"안녕하세요 {username}님!"

if __name__ == '__main__':
    app.run(debug=True)