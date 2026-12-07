import random

def register_user(name, username, password, email, phone, age, city, users):

    if username in users:
        return False

    users[username] = {
        "name": name,
        "username": username,
        "password": password,
        "email": email,
        "phone": phone,
        "age": age,
        "city": city
    }

    return True


def login(username, password, users):

    if username in users and users[username]["password"] == password:
        return True
    else:
        return False


def user_data(username, users):
    return users[username]


def generate_otp():
    return str(random.randint(100000, 999999))


def update_password(username, new_password, users):
    users[username]["password"] = new_password
    return users
