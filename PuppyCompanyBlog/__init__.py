from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os
from flask_login import LoginManager
from flask_migrate import Migrate
from dotenv import load_dotenv

load_dotenv(override=True)

app=Flask(__name__)

#########SECRET KEY#####################
app.config['SECRET_KEY']=os.getenv('SECRET_KEY','a-temporary-backup-key')
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

####### DataBase SetUp #################

basedir=os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///'+os.path.join(basedir,"data.sqlite")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db=SQLAlchemy(app)

#Flask Migrate
Migrate(app,db)


#######Login Manager ##################


login_manager=LoginManager()
login_manager.init_app(app)
login_manager.login_view='users.login'


###### BluePrint SetUp ######################

from PuppyCompanyBlog.core.views import core
from PuppyCompanyBlog.error_pages.handlers import error_pages
from PuppyCompanyBlog.users.views import users
from PuppyCompanyBlog.blog_posts.views import blog_posts

app.register_blueprint(core)
app.register_blueprint(error_pages)
app.register_blueprint(users)
app.register_blueprint(blog_posts)


