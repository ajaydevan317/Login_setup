
import time
from data import register_user, login, user_data, generate_otp, update_password

users = {}

while True:

    print("\nWELCOME")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    option = input("\nSelect option: ")

    if option == "1":

        print("\nREGISTRATION PAGE")

        name = input("Enter your name: ")
        username = input("Create username: ")
        password = input("Create password: ")
        email = input("Enter email: ")
        phone = int(input("Enter phone number: "))
        age = int(input("Enter age: "))
        city = input("Enter city: ")

        if register_user(name, username, password, email, phone, age, city, users):
            print("\nRegistration successful!")
        else:
            print("\nUsername already exists! Try another username.")

    elif option == "2":

        print("\nLOGIN PAGE")

        username = input("Enter username: ")

        if username not in users:
            print("\nUsername not found!")
            continue

        password = input("Enter password: ")

        if login(username, password, users):

            print("\nLogin successful!")

            profile = user_data(username, users)

            print("\nUSER PROFILE")
            print("Name     :", profile["name"])
            print("Username :", profile["username"])
            print("Email    :", profile["email"])
            print("Phone    :", profile["phone"])
            print("Age      :", profile["age"])
            print("City     :", profile["city"])

        else:

            print("\nIncorrect password!")

            while True:

                print("\n1. Re-enter password")
                print("2. Forgot password")
                print("3. Back to main menu")

                choice = input("\nSelect option: ")

                if choice == "1":

                    password = input("Enter password again: ")

                    if login(username, password, users):

                        print("\nLogin successful!")

                        profile = user_data(username, users)

                        print("\nUSER PROFILE")
                        print("Name     :", profile["name"])
                        print("Username :", profile["username"])
                        print("Email    :", profile["email"])
                        print("Phone    :", profile["phone"])
                        print("Age      :", profile["age"])
                        print("City     :", profile["city"])

                        break

                    else:
                        print("\nIncorrect password!")

                elif choice == "2":

                    otp = generate_otp()
                    print("\nYour OTP is:", otp)

                    entered_otp = input("Enter OTP: ")

                    if entered_otp == otp:

                        print("\nOTP verified!")

                        new_password = input("Enter new password: ")
                        confirm_password = input("Confirm new password: ")

                        if new_password == confirm_password and len(new_password) >= 4:

                            update_password(username, new_password, users)

                            print("\nPassword updated successfully!")
                            print("Please login again.")

                        else:
                            print("\nPassword mismatch or too short!")

                    else:
                        print("\nInvalid OTP!")

                    break

                elif choice == "3":
                    break

                else:
                    print("\nInvalid option!")

    elif option == "3":

        print("\nThank you for using our application!")
        break

    else:
        print("\nInvalid option!")
