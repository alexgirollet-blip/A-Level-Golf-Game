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