from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo
from wtforms import ValidationError
from flask_wtf.file import FileField, FileAllowed
from flask_login import current_user
from PuppyCompanyBlog.models import Users

class LoginForm(FlaskForm):
    email=StringField('Email',validators=[DataRequired(),Email()])
    password=PasswordField('Password',validators=[DataRequired()])
    submit=SubmitField('Log In')
    
class RegistrationForm(FlaskForm):
    email=StringField('Email',validators=[DataRequired(),Email()])
    username=StringField('Username',validators=[DataRequired()])
    pass_confirm=PasswordField('Confirm Password',validators=[DataRequired()])
    password=PasswordField('Password',validators=[DataRequired(),EqualTo('pass_confirm',message="Passwords must match")])
    submit=SubmitField('Register')
    reset = SubmitField('Reset') 
    
    def validate_email(self,email):
        if Users.query.filter_by(email=self.email.data).first():
            raise ValidationError("Your email has been registered already!!!")
    

    def validate_username(self,username):
        if Users.query.filter_by(username=self.username.data).first():
            raise ValidationError("Your Username already exists!!!")


class UpdateUserForm(FlaskForm):
    email=StringField('Email',validators=[DataRequired(),Email()])
    username=StringField('Username',validators=[DataRequired()])
    picture=FileField('Update Profile Picture',validators=[FileAllowed(["jpg","png"])])
    submit=SubmitField('Update')
    
    def validate_email(self,email):
        if self.email.data != current_user.email:
            if Users.query.filter_by(email=self.email.data).first():
                raise ValidationError("Given email has been registered with others!!!")
    

    def validate_username(self,username):
        if self.username.data != current_user.username:
            if Users.query.filter_by(username=self.username.data).first():
                raise ValidationError("Given Username already exists with another user!!!")