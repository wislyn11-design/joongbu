from flask import Flask, request

app = Flask(__name__)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        return "로그인을 시도합니다."
    else:
        return "로그인 화면 get 방식 화면입니다"

# --- 이 아래 두 줄이 '전원 플러그' 역할을 합니다 ---
if __name__ == '__main__':
    app.run(debug=True)

