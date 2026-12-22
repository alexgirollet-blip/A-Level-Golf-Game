import hashlib
import json
import os
import random

MIN_USER, MAX_USER = 3, 15
MIN_PASS, MAX_PASS = 5, 15
SALT_CHARS = "abcdefghijklmnopqrstuvwxyz0123456789"
SALT_LENGTH = 16


def makeSalt():
    """Return a random string. Every user gets a different one."""
    salt = ""
    for i in range(SALT_LENGTH):
        salt = salt + random.choice(SALT_CHARS)
    return salt

def hashPassword(password, salt):
    """One way hash of the salt and password. Shared by createUser and login."""
    return hashlib.sha256((salt + password).encode()).hexdigest()

def saveUsers(users, path):
    """Write the users dictionary to the file as JSON."""
    with open(path, "w") as userFile:
        json.dump(users, userFile)

def loadUsers(path):
    """Return the users dictionary. A missing, empty or damaged file gives {}."""
    if not os.path.exists(path):
        saveUsers({}, path)
        return {}
    try:
        with open(path) as userFile:
            users = json.load(userFile)
    except ValueError:  # could mean a bad JSON
        print(f"users file is damaged: {path}")
        return {}
    if type(users) != dict:
        print(f"users file is not a dictionary: {path}")
        return {}
    return users

def createUser(username, password, path):
    """Return "success" or the error message. Nothing is saved if there is an error."""
    users = loadUsers(path)
    if username in users:
        return "user already exists, try again."
    if len(username) < MIN_USER or len(username) > MAX_USER:
        return f"username must be between {MIN_USER} and {MAX_USER} characters long"
    if len(password) < MIN_PASS or len(password) > MAX_PASS:
        return f"password must be between {MIN_PASS} and {MAX_PASS} characters long"
    if " " in username or " " in password:
        return "username and password must not contain spaces"
    salt = makeSalt()
    users[username] = {
        "salt": salt,
        "password": hashPassword(password, salt),
        "stats": {"totalShots": 0, "bestScores": {}, "levelsCompleted": {}},
        "settings": {"soundEnabled": True, "musicVolume": 0.5, "textSize": 20, "brightness": 1.0},
    }
    saveUsers(users, path)
    return "success"

def login(username, password, path):
    users = loadUsers(path)
    if username not in users:
        return "username not found"
    user = users[username]
    if hashPassword(password, user["salt"]) != user["password"]:
        return "incorrect password"
    return "success"
