import os
from PIL import Image
from flask import url_for, current_app

def add_profile_pic(pic_upload,username):
    filename=pic_upload.filename
    #print(f"DEBUG: Image uploaded successfully! Filename is {filename}")
    ext_type=filename.split(".")[-1]
    storage_filename=str(username)+"."+ext_type
    filpath = os.path.join(current_app.root_path, 'static', 'profile_pics', storage_filename)
    
    output_size=(200,200)
    pic=Image.open(pic_upload)
    pic.thumbnail(output_size)
    pic.save(filpath)
    
    return storage_filename