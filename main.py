from flask import *
from data import db_session
from data.users import User
from data.news import News
from flask_login import LoginManager
from forms.user import RegisterForm, LoginForm, Glav, CreateProj
from flask_login import login_user, login_required
from .env import token

app = Flask(__name__)
app.config['SECRET_KEY'] = 'yandexlyceum_secret_key'
login_manager = LoginManager()
login_manager.init_app(app)
now_us = None
now_proj = None


def main():
    db_session.global_init("db/blogs.db")
    app.run()


@login_manager.user_loader
def load_user(user_id):
    db_sess = db_session.create_session()
    return db_sess.query(User).get(user_id)


@app.route('/', methods=['GET', 'POST'])
def glav():
    global now_us
    if now_us is not None:
        reg = 'Кабинет'
    else:
        reg = 'Регистрация'
    form = Glav()
    if request.method == "POST":
        return redirect('/register')
    return render_template('art.html', form=form, reg=reg)


@app.route('/register', methods=['GET', 'POST'])
def reqister():
    global now_us
    if now_us is not None:
        return redirect('/cabinet')
    form = RegisterForm()
    if form.validate_on_submit():
        if form.password.data != form.password_again.data:
            return render_template('register.html', title='Регистрация',
                                   form=form,
                                   message="Пароли не совпадают")
        db_sess = db_session.create_session()
        if db_sess.query(User).filter(User.email == form.email.data).first():
            return render_template('register.html', title='Регистрация',
                                   form=form,
                                   message="Такой пользователь уже есть")
        user = User(
            name=form.name.data,
            email=form.email.data,
            about=form.about.data
        )
        user.set_password(form.password.data)
        now_us = user
        db_sess.add(user)
        db_sess.commit()
        return redirect('/login')
    return render_template('register.html', title='Регистрация', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    global now_us
    form = LoginForm()
    if form.validate_on_submit():
        db_sess = db_session.create_session()
        user = db_sess.query(User).filter(User.email == form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember_me.data)
            now_us = user
            return redirect("/cabinet")
        return render_template('login.html',
                               message="Неправильный логин или пароль",
                               form=form)
    return render_template('login.html', title='Авторизация', form=form)


@login_required
@app.route('/cabinet', methods=['GET', 'POST'])
def cabinet():
    global now_us
    return render_template('cabinet.html', title='Авторизация', user=now_us)


@app.route('/newproject', methods=['GET', 'POST'])
@login_required
def newproject():
    global now_proj
    form = CreateProj()
    if form.validate_on_submit():
        db_sess = db_session.create_session()
        user = db_sess.query(User).filter(User.email == now_us.email).first()
        project = News()
        project.title = form.title.data
        project.theme = form.theme.data
        project.content = form.about.data
        now_proj = form.title.data
        user.news.append(project)
        db_sess.merge(user)
        db_sess.commit()
        return redirect('/done')
    return render_template('newproj.html', form=form)


@app.route('/done', methods=['GET', 'POST'])
def done():
    global now_proj
    return render_template('done.html', name=now_proj)

@app.route('/myprojects')
def myprojects():
    db_sess = db_session.create_session()
    pro1 = []
    pro = db_sess.query(News).filter(News.user_id == now_us.id).all()
    for i in range(len(pro)):
        pro1.append([pro[i].title, pro[i].theme, pro[i].content])
    return render_template('myprojects.html', pro=pro1)


@app.route('/allprojects')
def allprojects():
    db_sess = db_session.create_session()
    pro1 = []
    pro = db_sess.query(News).all()
    for i in range(len(pro)):
        pro1.append([pro[i].title, pro[i].theme, pro[i].content])
    return render_template('allproj.html', pro=pro1)


@app.route('/allusers')
def allusers():
    db_sess = db_session.create_session()
    pro1 = []
    pro = db_sess.query(User).all()
    for i in range(len(pro)):
        pro1.append([pro[i].name, pro[i].about, pro[i].email])
    return render_template('allusers.html', pro=pro1)


if __name__ == '__main__':
    main()

# dimonpatisson@gmail.com
