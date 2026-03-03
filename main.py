from app.auth import register, login

def menu():
        print("1. Register")
        print("2. Login")
        choice = input("Select option: ")

        username = input("Username: ")
        password = input("Password: ")

        if choice == "1":
                register(username, password)
                print("User registered.")
        elif choice == "2":
                user = login(username, password)
                if user:
                        print("Login Success")
                else:
                        print("Login Failed")

if __name__=="__main__":
        menu()