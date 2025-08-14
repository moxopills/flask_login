from flask import Flask,Blueprint,render_template

#Blueprint -> 객체 생성이 왜 갑자기 나왔을까?
#'user'라는 blp 만들것이며 __name__ 은 현재 파일 이름, url_prefix는 접두 경로
user_bp = Blueprint('user',__name__,url_prefix='/user')

#라우터 정의
@user_bp.route('/<username>')
def profile(username):
    return render_template('user.html',username=username)