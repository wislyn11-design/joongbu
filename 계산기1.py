from flask import Flask, request

app = Flask(__name__)


# 1. 입력 화면
@app.route('/')
def home():
    return """
    <h1>🧮 간단 계산기</h1>
    <form action="/result">
        숫자1: <input type="text" name="num1"><br><br>
        숫자2: <input type="text" name="num2"><br><br>

        <select name="op">
            <option value="add">더하기 (+)</option>
            <option value="sub">빼기 (-)</option>
            <option value="mul">곱하기 (*)</option>
            <option value="div">나누기 (/)</option>
        </select>

        <br><br>
        <input type="submit" value="계산하기">
    </form>
    """


# 2. 결과 처리
@app.route('/result')
def result():
    num1 = request.args.get('num1')
    num2 = request.args.get('num2')
    op = request.args.get('op')

    try:
        num1 = float(num1)
        num2 = float(num2)

        if op == 'add':
            res = num1 + num2
        elif op == 'sub':
            res = num1 - num2
        elif op == 'mul':
            res = num1 * num2
        elif op == 'div':
            res = num1 / num2

        return f"<h2>결과: {res}</h2><a href='/'>다시 계산</a>"

    except:
        return "<h2>❌ 입력이 올바르지 않습니다</h2><a href='/'>다시 입력</a>"


# 서버 실행
if __name__ == '__main__':
    app.run(debug=True)