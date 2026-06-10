from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash

from database.DatabaseConnector import databaseConnect
import hashlib

def authenticate_user(username, password):
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    print(hashed_password)
    database = databaseConnect()

    if database.get_database("MES-Lite_DEV").get_collection("users").find_one({"username": username}):
        user = database.get_database("MES-Lite_DEV").get_collection("users").find_one({"username": username})
        if user and user["password"] == hashed_password:
            return True
        else:
            return False
    return None

