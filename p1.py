from flask import Flask

# 1. 플라스크 서버 객체 생성 (app 변수 정의)
app = Flask(__name__)

# 2. 메인 페이지 설정 (기본 주소)
@app.route('/')
def hello_pybo():
    return '''
    <div style="text-align: center; margin-top: 50px;">
        <h1>🚀 나의 첫 플라스크 홈페이지</h1>
        <p>파이썬으로 웹사이트를 만들고 있어요!</p>
        <hr>
        <a href="/hello" style="font-size: 20px; color: blue;">[비밀 메뉴로 이동하기]</a>
    </div>
    '''

# 3. 비밀 메뉴 페이지 설정 (추가 주소)
@app.route('/hello')
def hello():
    return '''
    <div style="text-align: center; margin-top: 50px;">
        <h1>🔑 비밀 메뉴에 도착하셨습니다!</h1>
        <p>aaa 새로운 웹 페이지를 성공적으로 연결하셨네요.</p>
        <hr>
        <a href="/" style="font-size: 20px; color: green;">[홈으로 돌아가기]</a>
    </div>
    '''

# 4. 서버 실행 설정 (디버그 모드 활성화)
if __name__ == '__main__':
    app.run(debug=True)