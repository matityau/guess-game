import random
import json
from pathlib import Path

LB_PATH = Path("leaderboard.json")

def load_lb():
    if not LB_PATH.exists():
        return {"top_score": float('inf'), "top_player": None, "history": []}
    return json.loads(LB_PATH.read_text(encoding="utf-8"))

def save_score(player, score):
    lb = load_lb()
    if score < lb["top_score"]:
        lb["top_score"] = score
        lb["top_player"] = player
    lb["history"].append({"name": player, "score": score})
    LB_PATH.write_text(json.dumps(lb, indent=4), encoding="utf-8")
    return lb

# --- תחילת ריצה ---
user = input("מה שמך? ")
secret_number = random.randint(1, 500)
counter = 0

print(f"שלום {user}, נחש מספר בין 1 ל-500!")

while True:
    try:
        guess = int(input("הניחוש שלך: "))
        counter += 1
        if guess == secret_number:
            print(f"בול! ניצחת ב-{counter} ניסיונות.")
            break
        elif guess < secret_number:
            print("נמוך מדי...")
        else:
            print("גבוה מדי...")
    except ValueError:
        print("נא להזין מספר בלבד!")

# שמירה והצגת שיא
data = save_score(user, counter)
print(f"השיא הנוכחי שייך ל-{data['top_player']} עם {data['top_score']} ניחושים!")