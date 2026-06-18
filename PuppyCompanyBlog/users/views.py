# register
# login
# logout
# account (Update userform)
# #user's list of blog posts

from flask import render_template,url_for,flash,redirect,request,Blueprint, current_app
from flask_login import login_user,logout_user,login_required, current_user
from PuppyCompanyBlog import db
from PuppyCompanyBlog.models import Users, BlogPost
from PuppyCompanyBlog.users.forms import RegistrationForm, LoginForm, UpdateUserForm
from PuppyCompanyBlog.users.picture_handler import add_profile_pic
from wtforms import ValidationError
import os


users=Blueprint('users',__name__)

#Logout
@users.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("core.index"))


#register
@users.route('/register',methods=['GET','POST'])
def register():
    form= RegistrationForm()
    
    if form.validate_on_submit():
        user=Users(email=form.email.data,
                  username=form.username.data,
                  password=form.password.data)
        
        db.session.add(user)
        db.session.commit()
        flash('Thanks for registration!')
        return redirect(url_for('users.login'))
    return render_template('register.html',form=form)


#Login
@users.route('/login',methods=['GET','POST'])
def login():
    form=LoginForm()
    if form.validate_on_submit():
        user:Users =Users.query.filter_by(email=form.email.data).first()
        if user is not None and user.checkPassword(form.password.data):
            login_user(user)
            flash('Login Sucess')
            next= request.args.get('next')
            
            if next==None or not next[0]=='/':
                next=url_for('core.index')
                
            return redirect(next)
        flash('Invalid email or password.') 
    return render_template('login.html',form=form)
    
    
#Account
@users.route('/profile',methods=['GET','POST'])
@login_required
def account():
    form=UpdateUserForm()
    user1:Users=current_user
    if form.validate_on_submit():
        old_username = user1.username
        old_image_name = user1.profile_image
        
        # 2. Update the text data in your database model
        user1.username = form.username.data
        user1.email = form.email.data
        
        # Case A: User uploaded a brand-new picture
        if form.picture.data:
            pic = add_profile_pic(form.picture.data, user1.username)
            user1.profile_image = pic
            
        # Case B: User changed username, but kept their old picture
        elif form.username.data != old_username and old_image_name != 'default_profile.png':
            # Get the file extension (.png, .jpg) from the old filename
            ext_type = old_image_name.split(".")[-1]
            new_image_name = f"{user1.username}.{ext_type}"
            
            # Build the old file path and new file path on your computer
            old_path = os.path.join(current_app.root_path, 'static', 'profile_pics', old_image_name)
            new_path = os.path.join(current_app.root_path, 'static', 'profile_pics', new_image_name)
            
            # Rename the actual file on your hard drive!
            if os.path.exists(old_path):
                os.rename(old_path, new_path)
                
            # Update the filename in the database
            user1.profile_image = new_image_name
            
        db.session.commit()
        flash('User Profile Updated')
        return redirect(url_for('users.account'))
        
    elif request.method=='GET':
        form.username.data=user1.username
        form.email.data=user1.email
    profile_image=url_for('static',filename='profile_pics/' + user1.profile_image)
    return render_template('account.html', profile_image=profile_image,form=form)


@users.route("/author/<username>")
def user_posts(username):
    page=request.args.get('page',1,type=int)
    user=Users.query.filter_by(username=username).first_or_404()
    blog_posts=BlogPost.query.filter_by(author=user).order_by(BlogPost.date.desc()).paginate(page=page, per_page=5)
    return render_template('user_blog_posts.html',blog_posts=blog_posts,user=user)