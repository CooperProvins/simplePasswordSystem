import hashlib
import hmac
import secrets
import csv

def createUser(username, password):
    passwordBytes = password.encode("utf-8")
    salt = secrets.token_bytes(16)
    saltedBytes = passwordBytes + salt
    saltedPasswordHash = hashlib.sha3_256(saltedBytes).hexdigest()
    with open("database.csv", mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([username, salt.hex(), saltedPasswordHash])

def loginUser(username, password):
    with open("database.csv", mode="r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        found = False
        for iRow in reader:
            if (iRow[0] == username):
                row = iRow
                found = True
                break
    if not found:
        print("username not found")
        return False
    passwordBytes = password.encode("utf-8")
    salt = bytes.fromhex(row[1])
    saltedBytes = passwordBytes + salt
    saltedPasswordHash = hashlib.sha3_256(saltedBytes).hexdigest()

    return hmac.compare_digest(saltedPasswordHash, row[2])