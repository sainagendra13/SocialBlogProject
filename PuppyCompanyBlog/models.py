from PuppyCompanyBlog import db, login_manager
from sqlalchemy import Column, Integer, String, Text, DateTime
from werkzeug.security import generate_password_hash,check_password_hash
from flask_login import UserMixin
import uuid
import datetime

@login_manager.user_loader
def load_user(user_id):
    return Users.query.get(user_id)
    
def generate_uuid():
    return uuid.uuid4().hex

def get_utc_now():
    return datetime.datetime.now(datetime.UTC).replace(tzinfo=None)

class Users(db.Model,UserMixin):
    __tablename__="users"
    
    id=Column(String(32),primary_key=True,default=generate_uuid)
    profile_image=Column(String(64),nullable=False,default="default_profile.png")
    email=Column(String(64),unique=True,index=True)
    username=Column(String(64),unique=True,index=True)
    password_hash=Column(String(128))
    posts=db.relationship('BlogPost',back_populates='author',lazy=True)
    
    def __init__(self,email,username,password):
        self.email=email
        self.username=username
        self.password_hash=generate_password_hash(password)
    
    def checkPassword(self,password):
        return check_password_hash(self.password_hash,password)
    
    def __repr__(self):
        return f"Username: {self.username}"

class BlogPost(db.Model):
    __tablename__="posts"
    
    id=Column(String(32),primary_key=True,default=generate_uuid)
    user_id=Column(String(32),db.ForeignKey("users.id", ondelete="CASCADE"),nullable=False)
    date=Column(DateTime,nullable=False,default=get_utc_now)
    title=Column(String(100), nullable=False)
    text=Column(Text,nullable=False)
    author=db.relationship('Users',back_populates='posts',lazy=True)
    
    def __init__(self,title,text,user_id):
        self.title=title
        self.text=text
        self.user_id=user_id
        
    def __repr__(self):
        return f"Id: {self.id} and Date: {self.date}"