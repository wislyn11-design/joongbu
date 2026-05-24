from flask import Flask
import random

# 1. 서버 시동 준비 (가장 중요한 줄!)
app = Flask(__name__)

# [예제 1] 메인 홈 화면 (접속: 127.0.0.1:5000)
@app.route('/')
def index():
    return '''
        <h1>성공입니다! 실습 서버가 가동 중이에요.</h1>
        <p>아래 주소들을 주소창 뒤에 입력해서 테스트해보세요.</p>
        <ul>
            <li>이름 인사: /hel자lo/본인이름</li>
            <li>웹 계산기: /calc/숫자1/숫자2</li>
            <li>로또 번호: /lotto</li>
        </ul>
    '''

# [예제 2] 이름 인사하기 (접속: 127.0.0.1:5000/hello/이름)
@app.route('/hello/<name>')
def hello_user(name):
    return f'<h1>반가워요, {name}님!</h1><a href="/">홈으로 가기</a>'

# [예제 3] 웹 계산기 (접속: 127.0.0.1:5000/calc/10/20)
@app.route('/calc/<int:a>/<int:b>')
def calculate(a, b):
    result = a + b
    return f'<h2>계산 결과: {a} + {b} = {result}</h2><a href="/">홈으로 가기</a>'

# [예제 4] 로또 번호 (접속: 127.0.0.1:5000/lotto)
@app.route('/lotto')
def lotto():
    numbers = random.sample(range(1, 46), 6)
    numbers.sort()
    return f'<h1>🍀 이번 주 번호: {numbers}</h1><a href="/">홈으로 가기</a>'

# 2. 서버 실제 실행 (이 코드가 있어야 멈춤 버튼이 생깁니다)
if __name__ == '__main__':
    app.run(debug=True)