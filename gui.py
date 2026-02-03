import customtkinter as ctk
import random
import json
from pathlib import Path

# הגדרות עיצוב כלליות
ctk.set_appearance_mode("dark")  # מצב כהה
ctk.set_default_color_theme("blue")


class ModernGuessGame(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("משחק הניחושים - גרסת ה-Pro")
        self.geometry("500x600")
        self.grid_columnconfigure(0, weight=1)

        # לוגיקה
        self.secret_number = random.randint(1, 500)
        self.counter = 0
        self.lb_path = Path("leaderboard.json")

        self.create_widgets()
        self.update_leaderboard_display()

    def create_widgets(self):
        # כותרת
        self.label = ctk.CTkLabel(self, text="נחש מספר בין 1 ל-500", font=("Arial", 24, "bold"))
        self.label.grid(row=0, column=0, pady=20)

        # תיבת קלט
        self.entry = ctk.CTkEntry(self, placeholder_text="הכנס ניחוש...", width=200, height=40, font=("Arial", 16))
        self.entry.grid(row=1, column=0, pady=10)
        self.entry.bind("<Return>", lambda e: self.check_guess())

        # כפתור בדיקה
        self.btn_check = ctk.CTkButton(self, text="בדוק ניחוש", command=self.check_guess, font=("Arial", 16, "bold"))
        self.btn_check.grid(row=2, column=0, pady=10)

        # הודעת משוב
        self.feedback = ctk.CTkLabel(self, text="מוכן להתחיל?", font=("Arial", 16), text_color="gray")
        self.feedback.grid(row=3, column=0, pady=15)

        # --- אזור טבלת שיאים ---
        self.lb_frame = ctk.CTkScrollableFrame(self, label_text="לוח תוצאות", width=350, height=200)
        self.lb_frame.grid(row=4, column=0, pady=20, padx=20)

    def check_guess(self):
        try:
            guess = int(self.entry.get())
            self.counter += 1

            if guess == self.secret_number:
                self.handle_win()
            elif guess < self.secret_number:
                self.feedback.configure(text=f"נמוך מדי! (ניסיון {self.counter})", text_color="#3498db")
            else:
                self.feedback.configure(text=f"גבוה מדי! (ניסיון {self.counter})", text_color="#e74c3c")

            self.entry.delete(0, 'end')
        except ValueError:
            self.feedback.configure(text="נא להזין מספר בלבד!", text_color="orange")

    def handle_win(self):
        self.feedback.configure(text=f"בול! {self.secret_number} ב-{self.counter} ניסיונות!", text_color="#2ecc71")
        # דיאלוג לקבלת שם המנצח
        dialog = ctk.CTkInputDialog(text="איזה מלך! הכנס שם ללוח השיאים:", title="ניצחון!")
        player_name = dialog.get_input() or "שחקן אנונימי"

        self.save_to_lb(player_name, self.counter)
        self.update_leaderboard_display()
        self.reset_game()

    def save_to_lb(self, name, score):
        lb = []
        try:
            if self.lb_path.exists():
                content = self.lb_path.read_text(encoding="utf-8")
                if content:  # בדיקה שהקובץ לא ריק
                    lb = json.loads(content)
                    # אם בטעות נשמר שם משהו שהוא לא רשימה, נאפס אותה
                    if not isinstance(lb, list):
                        lb = []
        except (json.JSONDecodeError, Exception):
            lb = []

        # הוספת התוצאה החדשה כמילון
        lb.append({"name": name, "score": score})

        # מיון (מהנמוך לגבוה) ושמירה של ה-10 הטובים ביותר
        lb = sorted(lb, key=lambda x: x.get("score", 999))[:10]

        with open(self.lb_path, "w", encoding="utf-8") as f:
            json.dump(lb, f, indent=4, ensure_ascii=False)
    def update_leaderboard_display(self):
        for widget in self.lb_frame.winfo_children():
            widget.destroy()

        if not self.lb_path.exists():
            return

        try:
            lb = json.loads(self.lb_path.read_text(encoding="utf-8"))
            for i, entry in enumerate(lb):
                # בדיקה ש-entry הוא אכן מילון ושמכיל את המפתחות הנכונים
                if isinstance(entry, dict) and "name" in entry and "score" in entry:
                    color = "#f1c40f" if i == 0 else "white"
                    txt = f"#{i+1} | {entry['name']} - {entry['score']} ניסיונות"
                    ctk.CTkLabel(self.lb_frame, text=txt, text_color=color).pack(pady=2, anchor="w")
        except Exception as e:
            print(f"Error loading leaderboard: {e}")

    def reset_game(self):
        self.secret_number = random.randint(1, 500)
        self.counter = 0


if __name__ == "__main__":
    app = ModernGuessGame()
    app.mainloop()