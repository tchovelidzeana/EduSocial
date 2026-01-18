from flask_wtf import FlaskForm
from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, TextAreaField, SubmitField, SelectField, BooleanField, PasswordField
from wtforms.validators import DataRequired, Optional, EqualTo


class PostForm(FlaskForm):
    content = TextAreaField('Caption', validators=[DataRequired()])
    image = FileField('Image', validators=[
        FileAllowed(['jpg', 'png', 'jpeg', 'pdf'], 'Images or PDFs only!')
    ])
    is_public = BooleanField('Make this post public?')
    post_type = SelectField('Post Type',
                            choices=[('regular', 'Regular Post'), ('program', 'University Program')],
                            default='regular')
    program_title = StringField('Program Title', validators=[Optional()])
    deadline = StringField('Deadline', validators=[Optional()])
    location = StringField('Location', validators=[Optional()])
    fee = StringField('Fee', validators=[Optional()])
    submit = SubmitField('Post')

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')
    email = StringField('Email', validators=[DataRequired()])

class RegisterForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    confirm_password = PasswordField('Confirm Password',
                         validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Register')
    email = StringField('Email Address', validators=[DataRequired()])