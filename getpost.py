from flask import Flask, request

app = Flask(__name__)


# 하나의 주소('/login')에서 GET과 POST를 모두 처리합니다.
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # 1. POST 방식: 택배 상자(Body)에서 데이터를 꺼냅니다.
        user_id = request.form.get('userID')
        return f"<h1>[POST 성공]</h1> {user_id}님, 비밀스럽게 로그인이 완료되었습니다!"

    else:
        # 2. GET 방식: 로그인할 수 있는 화면(HTML)을 보내줍니다.
        return '''
            <form method="post">
                <p>아이디를 입력하세요: <input type="text" name="userID"></p>
                <button type="submit">로그인 하기</button>
            </form>
            <p>※ 현재 브라우저의 접속 방식은 <b>GET</b>입니다.</p>
        '''


if __name__ == '__main__':
    app.run(debug=True)