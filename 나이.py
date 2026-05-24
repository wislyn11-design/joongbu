from flask import Flask, request

app = Flask(__name__)
@app.route('/check/<int:age>')

def check_age(age):

    if age >= 20:

        return "성인입니다."  # A 경로로 분기

    else:

        return "미성년자입니다."

if __name__ == '__main__':
        app.run(debug=True)

