from flask import Flask
import random

app = Flask(__name__)

@app.route('/')
def home():
    return "오늘의 운세는 /fortune 에서 확인하세요!"

@app.route('/fortune')
def fortune():
    fortunes = ["대박!", "보통", "조심하세요", "행운 가득!", "오늘은 쉬세요"]
    return random.choice(fortunes)

if __name__ == '__main__':
    app.run(debug기=True)