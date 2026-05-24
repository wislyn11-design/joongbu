from flask import Flask

app = Flask(__name__)

# <int:age>는 주소창의 값을 '정수형'으로 받아오겠다는 약속입니다.
@app.route('/check/<int:age>')
def check_age(age):
    if age >= 20:
        # 조건에 맞는 A 경로로 분기
        return f"<h1>나이: {age}</h1><p>결과: 성인입니다. 입장 가능합니다.</p>"
    else:
        # 조건에 맞는 B 경로로 분기
        return f"<h1>나이: {age}</h1><p>결과: 미성년자입니다. 보호자가 필요합니다.</p>"

# 서버 실행부 (이게 없으면 프로그램이 바로 종료됩니다)
if __name__ == '__main__':
    app.run(debug=True)