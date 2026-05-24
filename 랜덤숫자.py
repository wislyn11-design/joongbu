from flask import Flask
import random

app = Flask(__name__)

@app.route('/')
def home():
    return "메인 페이지 (  주소창에 /random을 추가로 입력해주세요 )"

@app.route('/random')
def random_number():
    number = random.randint(1, 100)
    return f"랜덤 숫자는: {number}"

if __name__ == '__main__':
    app.run(debug=True)