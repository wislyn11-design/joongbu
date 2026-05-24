from flask import Flask

# 1. 'app'이라는 이름으로 플라스크 서버를 생성합니다 (이 줄이 꼭 있어야 합니다!)
app = Flask(__name__)

# 2. 메인 페이지 설정
@app.route('/')
def hello_pybo():
    return '''
    <h1>나의 첫 플라스크 홈페이지</h1>
    <p>파이썬으로 웹사이트를 만들고 있어요!</p>
    <a href="/hello">비밀 메뉴로 이동하기</a>
    '''

# 3. 비밀 메뉴 페이지 설정 (위의 링크를 누르면 이쪽으로 옵니다)
@app.route('/hello')
def hello():
    return '<h1>bbb</h1><p>비밀 메뉴에 무사히 도착하셨습니다.</p><a href="/">홈으로 돌아가기</a>'

# 4. 서버 실행 설정
if __name__ == '__main__':
    app.run(debug=True)