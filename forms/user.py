from flask_wtf import FlaskForm
from wtforms import PasswordField, StringField, TextAreaField, SubmitField, EmailField, BooleanField, SelectField
from wtforms.validators import DataRequired


class RegisterForm(FlaskForm):
    email = EmailField('Почта', validators=[DataRequired()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    password_again = PasswordField('Повторите пароль', validators=[DataRequired()])
    name = StringField('Имя пользователя', validators=[DataRequired()])
    about = TextAreaField("Немного о себе")
    submit = SubmitField('Зарегистрироваться')


class LoginForm(FlaskForm):
    email = EmailField('Почта', validators=[DataRequired()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    remember_me = BooleanField('Запомнить меня')
    submit = SubmitField('Войти')


class Glav(FlaskForm):
    submit = SubmitField('Вход')


class CreateProj(FlaskForm):
    title = StringField('Название', validators=[DataRequired()])
    theme = SelectField('Тема', choices=['музыка', 'дизайн/рисование', 'литература', 'юмор',
                                         'разработка', 'другое'])
    about = TextAreaField('Описание')
    submit = SubmitField('Создать')
