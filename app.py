from flask import Flask,Blueprint,render_template,session,jsonify,request,make_response
from flask.views import MethodView
from routes.user import user_bp
from routes.admin import admin_bp

app = Flask(__name__)
app.register_blueprint(user_bp)
app.register_blueprint(admin_bp)
app.secret_key = "minsoopassword" #직접 작성하지는 않고 난수를 발생시키는 기능을 이용하여 만든다



@app.route("/") #사용자로부터 받아온 URL에 해당하는 함수를 매칭해주기 위해서 사용됩니다.
def index():
    return render_template("index.html", name="민수")

@app.route('/set')
def set_cookie():
    resp = make_response("쿠키 설정 완료")
    resp.set_cookie('username','kim')
    return resp

@app.route('/get')
def get_cookie():
    #사용자의 요청(편지)에 붙어있는 쿠키(도장카드)를 확인합니다
    username = request.cookies.get('username')
    return f"지갑에서 꺼낸 쿠키: {username}"

@app.route("/users")
def users():
    data = {
        "title" : "사용자 목록",
        "users": [
            {"name": "지수", "age" : 30, "skills":["Python", "Flask"]},
            {"name": "민수", "age" : 22, "skills": []} 
        ]
    }
    return render_template("users.html", **data) #**data -> 언팩킹    { "title " : "사용자 목록", "users"}
# 리스트 안에 딕트, 딕트안에 리스트 딕트 -> 데이터 타입의 활용

@app.route('/login')
def login():
    session['username'] = 'hong' #dict 키와 벨류로 저장이된다. / username 키가 있으면 같이 바뀌고 없으면 키값을 생성하고 넣는다
    return '로그인 완료 : 세션에 저장됨'

@app.route('/status')
def status():
    username = session.get('username') #임의 값을 넣는다.
    return f"현재 사용자 : {username}"

@app.route('/logout')
def logout():
    session.pop('username',None) #session pop을 실행하면 key값이 session pop 에 없으면 에러 발생
    return "로그아웃 완료 : 세션에서 삭제됨"

@app.route('/check')
def check():
    if 'username' in session:
        return  f"{session['username']}님이 로그인 중입니다."
    return '로그인해주세요'

if __name__ == '__main__':
    app.run(debug=True)
