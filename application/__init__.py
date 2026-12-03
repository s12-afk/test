import os
from flask import Flask
from .database import db
from . import models

def create_app():
    app=Flask(__name__,instance_relative_config=True)

    os.makedirs(app.instance_path,exist_ok=True)

    database_path=os.path.join(app.instance_path,'emp.db')
    app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///'+database_path.replace('\\','/')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False
    db.init_app(app)
    with app.app_context():
        db.create_all()
    return app