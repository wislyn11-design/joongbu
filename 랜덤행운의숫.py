from flask import Flask
import random

# 1. 서버의 심장 (이 줄이 없으면 NameError: 'app' is not defined 에러가 납니다)
app = Flask(__name__)


# [메인 홈 주소] http://127.0.0.1:5000/
@app.route('/')
def home():
    return '''
        <h1>🎉 행운의 숫자 서버가 가동 중입니다!</h1>
        <p>아래 링크를 클릭하거나 주소창 뒤에 <b>/lotto</b>를 붙여보세요.</p>
        <a href="/lotto" style="font-size: 20px; color: blue;">[여기를 클릭해서 행운의 숫자 뽑기]</a>
    '''


# [로또 주소] http://127.0.0.1:5000/lotto (낫파운드 방지용 핵심 경로!)
@app.route('/lotto')
def get_lotto_numbers():
    # 1부터 45까지 숫자 중 6개를 중복 없이 랜덤으로 선택
    lucky_numbers = random.sample(range(1, 46), 6)
    lucky_numbers.sort()  # 보기 좋게 정렬

    return f'''
        <div style="text-align: center; margin-top: 50px; font-family: sans-serif;">
            <h1 style="color: #ff4500;">🍀 이번 주 행운의 번호</h1>
            <h2 style="background-color: #fffacd; display: inline-block; padding: 15px; border-radius: 10px; border: 2px dashed #ffa500;">
                {lucky_numbers}
            </h2>
            <br><br>
            <p>오늘의 운세를 믿어보세요!</p>
            <button onclick="location.reload()" style="padding: 10px 20px; cursor: pointer;">다시 뽑기</button>
            <br><br>
            <a href="/">[홈으로 돌아가기]</a>
        </div>
    '''


# 2. 서버 실제 가동 (이 코드가 있어야 파이참에 빨간색 '멈춤' 버튼이 생깁니다)
if __name__ == '__main__':
    app.run(debug=True)