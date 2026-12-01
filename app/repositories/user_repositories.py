from sqlalchemy.orm import Session

from models.user import User

class UserRepository:
    def __init__(self,db:Session):
        self.db = db

    def check_user(self,name:str)->bool:
        return self.db.query(User).filter(User.username==name).first()

    def add_user(self,new_user:User):
        try:
            self.db.add(new_user)
            self.db.commit()
            self.db.refresh(new_user)
        except Exception:
            self.db.rollback()
            raise