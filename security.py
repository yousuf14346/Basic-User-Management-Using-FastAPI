from pwdlib import PasswordHash
hash_password=PasswordHash.recommended()
password1="yousuf14346"
hashed_password=hash_password.hash(password1)
print(hashed_password)
def check_password(password:str,hashed_password:str):
    return hash_password.verify(password,hashed_password)
password:str=input("Enter your password:")
print(check_password(password,hashed_password))