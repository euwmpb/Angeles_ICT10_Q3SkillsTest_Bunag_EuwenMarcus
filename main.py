from pyscript import document
from js import window

def create_account():

    username = document.getElementById("username").value
    password = document.getElementById("password").value

    result = document.getElementById("output")

    if len(username) < 7:
        result.innerText = "Username must be at least 7 characters."

    elif len(password) < 10:
        result.innerText = "Password must be at least 10 characters."

    elif not any(c.isalpha() for c in password):
        result.innerText = "Password must contain at least one letter."

    elif not any(c.isdigit() for c in password):
        result.innerText = "Password must contain at least one number."

    else:
        result.innerText = "Account created successfully!"

window.create_account = create_account