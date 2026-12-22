import sys
from pathlib import Path

# Add the parent directory of the current file to the system path so that i can import modules from the game package
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import os
from game.accounts import makeSalt, hashPassword, saveUsers, loadUsers, createUser, login

PATH = "testUsers.txt"
LEN_U = "username must be between 3 and 15 characters long"
LEN_P = "password must be between 5 and 15 characters long"
SPACES = "username and password must not contain spaces"


def newFile():
    if os.path.exists(PATH):
        os.remove(PATH)


def testMakeSalt():
    salt = makeSalt()
    rows = [["1a", len(salt), 16], ["1b", makeSalt() != salt, True]]
    for row in rows:
        if row[1] == row[2]:
            print(f"makeSalt test {row[0]} passed")
        else:
            print(f"makeSalt test {row[0]} FAILED: got {row[1]}, expected {row[2]}")

testMakeSalt()

def testHashPassword():
    rows = [
        ["1a", hashPassword("golf123", "abc") == hashPassword("golf123", "abc"), True],
        ["1b", hashPassword("golf123", "abc") == hashPassword("golf123", "abd"), False],
        ["1c", len(hashPassword("golf123", "abc")), 64],
    ]
    for row in rows:
        if row[1] == row[2]:
            print(f"hashPassword test {row[0]} passed")
        else:
            print(f"hashPassword test {row[0]} FAILED: got {row[1]}, expected {row[2]}")

testHashPassword()

def testSaveLoadRoundTrip():
    newFile()
    users = {"zoë": {"password": "x"}}
    saveUsers(users, PATH)
    temp = loadUsers(PATH)
    if temp == users:
        print("saveUsers test 1 passed")
    else:
        print(f"saveUsers test 1 FAILED: got {temp}, expected {users}")

def testLoadBadFile():
    # each row is [testID, what is in the file]. None means the file does not exist.
    rows = [["1", None], ["2", ""], ["3", "{alexg: broken"], ["4", "[1, 2, 3]"]]
    for row in rows:
        newFile()
        if row[1] != None:
            with open(PATH, "w") as userFile:
                userFile.write(row[1])
        users = loadUsers(PATH)
        if users == {}:
            print(f"loadUsers test {row[0]} passed")
        else:
            print(f"loadUsers test {row[0]} FAILED: got {users}, expected {{}}")

testSaveLoadRoundTrip()
testLoadBadFile()

def testCreateUser():
    # Each row: [testID, username, password, expected]
    rows = [
        ["1", "alexg", "golf123", "success"],
        ["3a", "abc", "golf123", "success"],
        ["3b", "a" * 15, "golf123", "success"],
        ["3c", "ab", "golf123", LEN_U],
        ["3d", "a" * 16, "golf123", LEN_U],
        ["4a", "alexg", "a" * 5, "success"],
        ["4b", "alexg", "a" * 15, "success"],
        ["4c", "alexg", "abcd", LEN_P],
        ["4d", "alexg", "a" * 16, LEN_P],
        ["5a", "al exg", "golf123", SPACES],
        ["5b", "alexg", "golf 123", SPACES],
        ["6a", "", "golf123", LEN_U],
        ["6b", "alexg", "", LEN_P],
    ]
    for row in rows:
        newFile()
        user = createUser(row[1], row[2], PATH)
        if user == row[3]:
            print(f"createUser test {row[0]} passed")
        else:
            print(f"createUser test {row[0]} FAILED: got {user}, expected {row[3]}")


def testCreateUserExtras():
    newFile()
    createUser("userA", "golf123", PATH)
    again = createUser("userA", "golf123", PATH)
    createUser("userB", "golf123", PATH)
    users = loadUsers(PATH)
    rows = [
        ["2", again, "user already exists, try again."],
        ["7a", users["userA"]["password"] == "golf123", False],
        ["7b", users["userA"]["password"] == users["userB"]["password"], False],
        ["8a", users["userA"]["stats"]["totalShots"], 0],
        ["8b", users["userA"]["settings"]["textSize"], 20],
    ]
    for row in rows:
        if row[1] == row[2]:
            print(f"createUser test {row[0]} passed")
        else:
            print(f"createUser test {row[0]} FAILED: got {row[1]}, expected {row[2]}")

testCreateUser()
testCreateUserExtras()

def testLogin():
    # each row is [testID, username, password, expected]
    rows = [
        ["1", "alexg", "golf123", "success"],
        ["2", "alexg", "wrong", "incorrect password"],
        ["3", "nobody", "golf123", "username not found"],
        ["4", "ALEXG", "golf123", "username not found"],
        ["5", "", "", "username not found"],
    ]
    newFile()
    createUser("alexg", "golf123", PATH)
    for row in rows:
        result = login(row[1], row[2], PATH)
        if result == row[3]:
            print(f"login test {row[0]} passed")
        else:
            print(f"login test {row[0]} FAILED: got {result}, expected {row[3]}")
    newFile()

testLogin()
