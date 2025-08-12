from sqlalchemy.exc import IntegrityError
from models import Owners, session 



def login():
    print("--------- Login ---------")
    email = input("Email: ")
    password = input("Password: ")

    user = session.query(Owners).where(Owners.email==email).first() 

    if user and user.password == password: 
        print('Successfully logged in')
        print(f'welcome back {user.name}')
        return user
    else:
        print('invalid username or password.')




def register():
    print("---------Welcome! Fill out the following to register---------")
    name = input("Name: ")
    email = input("Email: ")
    password = input("Password: ")
    phone = input("Phone: ")
    try:
        new_owner = Owners(name=name, email=email, password=password, phone=phone)
        session.add(new_owner)
        session.commit()
        print(f"Welcome {name}!")
        return new_owner
    except IntegrityError:
        print("This email is associated with another account.")
    except Exception as e:
        print("Issue creating this account")
        print(e)



