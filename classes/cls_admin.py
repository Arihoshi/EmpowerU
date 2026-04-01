import sys
sys.path.append("./classes")
from cls_user import User
class Admin(User):
    def __init__(self, admin_id, email, password):
        super().__init__(admin_id,email, password)
