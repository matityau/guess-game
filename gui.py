import tkinter as tk
from tkinter import messagebox
import random
import json
from pathlib import Path
import customtkinter


class GuessGame:
    def __init__(self, root):
        self.root = root
        self.root.title("משחק הניחושים הגדול")
        self.root.geometry("400x350")
        self.root.configure(bg="#f0f0f0")

        # לוגיקת המשחק
        self.secret_number = random.randint(1, 500)
        self.counter = 0
        self.lb_path = Path("leaderboard.json")

        # אלמנטים גרפיים
        self.create_widgets()

    def create_widgets(self):
        # כותרת
        tk.Label(self.root, text="נחשו מספר בין 1 ל-500", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=20)

        # תיבת קלט
        self.entry = tk.Entry(self.root, font=("Arial", 14), justify="center")
        self.entry.pack(pady=10)
        self.entry.bind('<Return>', lambda e: self.check_guess())  # מאפשר ללחוץ Enter

        # כפתור בדיקה
        self.check_button = tk.Button(self.root, text="בדוק ניחוש", command=self.check_guess,
                                      bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), width=15)
        self.check_button.pack(pady=10)

        # הודעת משוב
        self.feedback = tk.Label(self.root, text="בהצלחה!", font=("Arial", 12), bg="#f0f0f0")
        self.feedback.pack(pady=20)

        # תצוגת ניסיונות
        self.attempts_label = tk.Label(self.root, text="ניסיונות: 0", font=("Arial", 10), bg="#f0f0f0")
        self.attempts_label.pack(side="bottom", pady=10)

    def check_guess(self):
        try:
            guess = int(self.entry.get())
            self.counter += 1
            self.attempts_label.config(text=f"ניסיונות: {self.counter}")

            if guess == self.secret_number:
                self.feedback.config(text="כל הכבוד! ניצחת!", fg="green")
                self.save_score()
                messagebox.showinfo("ניצחון!", f"ניחשת נכון ב-{self.counter} ניסיונות!")
                self.reset_game()
            elif guess < self.secret_number:
                self.feedback.config(text="נמוך מדי! נסה שוב 👇", fg="blue")
            else:
                self.feedback.config(text="גבוה מדי! נסה שוב 👆", fg="red")

            self.entry.delete(0, tk.END)  # ניקוי התיבה
        except ValueError:
            messagebox.showwarning("שגיאה", "אנא הכנס מספר בלבד")

    def save_score(self):
        # טעינה ושמירה של שיא (פשטנו את זה לקובץ JSON אחד)
        data = {"top_score": float('inf')}
        if self.lb_path.exists():
            with open(self.lb_path, "r") as f:
                data = json.load(f)

        if self.counter < data.get("top_score", float('inf')):
            data["top_score"] = self.counter
            with open(self.lb_path, "w") as f:
                json.dump(data, f)

    def reset_game(self):
        self.secret_number = random.randint(1, 500)
        self.counter = 0
        self.attempts_label.config(text="ניסיונות: 0")
        self.feedback.config(text="משחק חדש התחיל!", fg="black")


# הרצת האפליקציה
if __name__ == "__main__":
    root = tk.Tk()
    app = GuessGame(root)
    root.mainloop()