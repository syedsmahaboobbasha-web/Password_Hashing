import hashlib

class Password:
    def __init__(self, pwd):
        self.pwd = pwd

    def hash_password(self):
        hashed = hashlib.sha256(self.pwd.encode()).hexdigest()
        return hashed

user_pwd = input("Enter your password: ")
p1 = Password(user_pwd)
print("Hashed password:", p1.hash_password())
