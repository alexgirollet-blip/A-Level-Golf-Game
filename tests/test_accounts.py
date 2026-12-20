import sys
from pathlib import Path

# Add the parent directory of the current file to the system path so that i can import modules from the game package
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import os
from game.accounts import makeSalt, hashPassword, saveUsers, loadUsers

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
