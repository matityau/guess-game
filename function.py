import random
import csv
from datetime import datetime

number = random.randint(1, 501)
counter = 0
while True:
    guess = input("Guess a number between 1 and 500: ")
    counter += 1
    if int(guess) == number:
        print("correct!, you guessed it!")
        break
    elif int(guess) < number:
        print("Low number!")

    elif int(guess) > number:
        print("High number!")

from pathlib import Path
BEST_PATH = Path("guesses.txt")

def load_best():
     if not BEST_PATH.exists():
        return None
     text = BEST_PATH.read_text(encoding="utf-8").strip()
     return int(text) if text else None

def save_best(best):
    BEST_PATH.write_text(str(best), encoding="utf-8")
best = load_best()
if best is not None:
    print(best ,":שיא לנצח")

if best is None or counter < best:
  print(save_best(counter))

def load_users(path="users.txt"):
    users = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or ":" not in line:
                continue
            u, p = line.split(":", 1)
            users[u] = p
    return users
users = load_users()
u = input("Username: ")
p = input("Password: ")

if users.get(u) != p:
    raise ValueError("Authentication failed")

import csv

with open("people.csv", "w", newline="", encoding="utf-8") as f:
     w = csv.writer(f)
     w.writerow(["name", "age", "city"])
     w.writerow(["Bob", 47, "tlv"])

with open("people.csv", "r", newline="", encoding="utf-8") as f:
     r = csv.DictReader(f)
     for row in r:
        print(row["name"], row["city"])

FIELDS = ["timestamp", "secret", "count", "last_guess", "last_answer"]

def save_status(path, secret, count, last_guess, last_answer):
     with open(path, "w", newline="", encoding="utf-8") as f:
         w = csv.DictWriter(f, fieldnames=FIELDS)
         w.writeheader()
         w.writerow({
             "timestamp": datetime.now().isoformat(timespec="seconds"),
             "secret": secret,
             "count": count,
             "last_guess": last_guess,
             "last_answer": last_answer
             })
def load_status(path):
     try:
         with open(path, "r", newline="", encoding="utf-8") as f:
            r = csv.DictReader(f)
            rows = list(r)
            return rows[0] if rows else None
     except FileNotFoundError:
        return None


