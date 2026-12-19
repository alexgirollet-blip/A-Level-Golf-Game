import hashlib
import json
import os
import random

MIN_USER, MAX_USER = 3, 15
MIN_PASS, MAX_PASS = 5, 15
SALT_CHARS = "abcdefghijklmnopqrstuvwxyz0123456789"
SALT_LENGTH = 16