import sqlite3
from tkinter import *
from tkinter import messagebox, simpledialog

DB_NAME = "fantasy_cricket.db"

# ---------------- DATABASE ----------------
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""CREATE TABLE IF NOT EXISTS stats(
        player TEXT PRIMARY KEY,
        matches INT,
        runs INT,
        hundreds INT,
        fifties INT,
        value INT,
        category TEXT
    )""")

    cur.execute("""CREATE TABLE IF NOT EXISTS match(
        player TEXT,
        runs INT,
        balls INT,
        fours INT,
        sixes INT,
        overs REAL,
        maidens INT,
        runs_given INT,
        wickets INT,
        catches INT,
        stumpings INT,
        runouts INT
    )""")

    cur.execute("""CREATE TABLE IF NOT EXISTS teams(
        name TEXT,
        players TEXT,
        score INT
    )""")

    conn.commit()
    conn.close()


def insert_data():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("DELETE FROM stats")
    cur.execute("DELETE FROM match")

    players = [
        ("Virat Kohli",200,12000,43,60,10,"BAT"),
        ("Rohit Sharma",180,10000,30,50,9,"BAT"),
        ("KL Rahul",120,5000,10,30,9,"BAT"),
        ("Shubman Gill",80,3000,5,15,8,"BAT"),
        ("David Warner",150,7000,20,40,9,"BAT"),

        ("Jasprit Bumrah",120,200,0,0,9,"BWL"),
        ("Mohammed Shami",110,150,0,0,9,"BWL"),
        ("Bhuvneshwar Kumar",130,200,0,0,8,"BWL"),
        ("Trent Boult",140,180,0,0,9,"BWL"),
        ("Pat Cummins",130,500,1,5,9,"BWL"),

        ("Hardik Pandya",100,3000,5,10,8,"AR"),
        ("Ravindra Jadeja",150,2500,2,20,9,"AR"),
        ("Ben Stokes",140,4000,10,25,9,"AR"),
        ("Shakib Al Hasan",160,3500,5,30,9,"AR"),
        ("Glenn Maxwell",130,3500,4,20,9,"AR"),

        ("MS Dhoni",250,10000,10,70,8,"WK"),
        ("Rishabh Pant",90,2500,5,15,8,"WK"),
        ("Jos Buttler",120,4500,8,25,9,"WK"),
        ("Quinton de Kock",130,5000,10,30,9,"WK"),
        ("KL Rahul (WK)",120,5000,10,30,9,"WK"),
    ]

    matches = [
        ("Virat Kohli",80,60,8,2,0,0,0,0,1,0,0),
        ("Rohit Sharma",120,70,10,5,0,0,0,0,0,0,0),
        ("KL Rahul",60,50,5,1,0,0,0,0,0,0,0),
        ("Shubman Gill",45,40,4,1,0,0,0,0,0,0,0),
        ("David Warner",70,55,6,2,0,0,0,0,0,0,0),

        ("Jasprit Bumrah",10,5,1,0,4,1,20,3,0,0,0),
        ("Mohammed Shami",5,3,0,0,4,0,25,2,0,0,0),
        ("Bhuvneshwar Kumar",8,6,1,0,4,1,18,2,1,0,0),
        ("Trent Boult",6,5,0,0,4,0,22,3,0,0,0),
        ("Pat Cummins",15,10,2,0,4,0,30,2,0,0,0),

        ("Hardik Pandya",40,30,3,2,4,0,30,2,1,0,0),
        ("Ravindra Jadeja",35,28,2,1,4,1,25,2,1,0,0),
        ("Ben Stokes",55,35,4,2,4,0,28,1,1,0,0),
        ("Shakib Al Hasan",50,40,4,1,4,1,26,2,0,0,0),
        ("Glenn Maxwell",65,30,5,4,2,0,20,1,1,0,0),

        ("MS Dhoni",50,40,4,2,0,0,0,0,2,1,1),
        ("Rishabh Pant",45,30,5,2,0,0,0,0,1,0,0),
        ("Jos Buttler",75,45,6,3,0,0,0,0,0,0,0),
        ("Quinton de Kock",60,50,5,2,0,0,0,0,1,0,0),
        ("KL Rahul (WK)",55,45,4,1,0,0,0,0,0,0,0),
    ]

    cur.executemany("INSERT INTO stats VALUES (?,?,?,?,?,?,?)", players)
    cur.executemany("INSERT INTO match VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", matches)

    conn.commit()
    conn.close()


# ---------------- APP ----------------
class FantasyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🏏 Fantasy Cricket Game")
        self.root.geometry("800x500")
        self.root.configure(bg="#f5f6fa")

        self.team_name = ""

        Label(root,
              text="🏏 Fantasy Cricket Game",
              font=("Arial", 22, "bold"),
              fg="#2c3e50",
              bg="#f5f6fa").pack(pady=10)

        self.score_label = Label(root,
                                 text="Score: 0",
                                 font=("Arial", 12),
                                 bg="#f5f6fa")
        self.score_label.pack(pady=5)

        main_frame = Frame(root, bg="#f5f6fa")
        main_frame.pack(pady=10)

        # LEFT
        left = Frame(main_frame)
        left.grid(row=0, column=0, padx=20)

        Label(left, text="Available Players").pack()
        self.lb1 = Listbox(left, width=30, height=15, bd=2, relief="solid")
        self.lb1.pack()

        self.lb1.bind("<Double-Button-1>", self.show_player_details)

        # MIDDLE
        mid = Frame(main_frame)
        mid.grid(row=0, column=1)

        Button(mid, text="➕ Add", width=12,
               bg="#2ecc71", fg="white",
               font=("Arial", 10, "bold"),
               bd=0, cursor="hand2",
               command=self.add_player).pack(pady=10)

        Button(mid, text="➖ Remove", width=12,
               bg="#e74c3c", fg="white",
               font=("Arial", 10, "bold"),
               bd=0, cursor="hand2",
               command=self.remove_player).pack(pady=10)

        # RIGHT
        right = Frame(main_frame)
        right.grid(row=0, column=2, padx=20)

        Label(right, text="Selected Team").pack()
        self.lb2 = Listbox(right, width=30, height=15, bd=2, relief="solid")
        self.lb2.pack()

        # CATEGORY BUTTONS
        cat_frame = Frame(root, bg="#f5f6fa")
        cat_frame.pack(pady=15)

        btn_style = {
            "width": 10,
            "bg": "#1e90ff",
            "fg": "white",
            "font": ("Arial", 10, "bold"),
            "bd": 0,
            "activebackground": "#0f75d3",
            "cursor": "hand2"
        }

        Button(cat_frame, text="🏏 BAT", command=lambda: self.load_players("BAT"), **btn_style).pack(side=LEFT, padx=10)
        Button(cat_frame, text="🎯 BWL", command=lambda: self.load_players("BWL"), **btn_style).pack(side=LEFT, padx=10)
        Button(cat_frame, text="⚡ AR", command=lambda: self.load_players("AR"), **btn_style).pack(side=LEFT, padx=10)
        Button(cat_frame, text="🧤 WK", command=lambda: self.load_players("WK"), **btn_style).pack(side=LEFT, padx=10)

        # MENU
        menubar = Menu(root)
        menu = Menu(menubar, tearoff=0)

        menu.add_command(label="New Team", command=self.new_team)
        menu.add_command(label="Save Team", command=self.save_team)
        menu.add_command(label="Evaluate Score", command=self.evaluate)

        menubar.add_cascade(label="Manage Teams", menu=menu)
        root.config(menu=menubar)

    def new_team(self):
        self.team_name = simpledialog.askstring("Team Name","Enter Team Name")
        self.lb2.delete(0, END)

    def load_players(self,cat):
        self.lb1.delete(0, END)
        conn=sqlite3.connect(DB_NAME)
        cur=conn.cursor()
        cur.execute("SELECT player FROM stats WHERE category=?", (cat,))
        for p in cur.fetchall():
            self.lb1.insert(END,p[0])
        conn.close()

    def add_player(self):
        if self.lb2.size()>=11:
            messagebox.showerror("Error","Max 11 players")
            return
        player=self.lb1.get(ACTIVE)
        if player and player not in self.lb2.get(0,END):
            self.lb2.insert(END,player)
            self.update_score()

    def remove_player(self):
        self.lb2.delete(ACTIVE)
        self.update_score()

    def show_player_details(self, event):
        player = self.lb1.get(ACTIVE)
        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()
        cur.execute("SELECT * FROM stats WHERE player=?", (player,))
        data = cur.fetchone()
        conn.close()

        if data:
            info = f"""
Player Name : {data[0]}
Matches     : {data[1]}
Runs        : {data[2]}
100s        : {data[3]}
50s         : {data[4]}
Value       : {data[5]}
Category    : {data[6]}
"""
            messagebox.showinfo("Player Details", info)

    def calculate_score(self,p):
        conn=sqlite3.connect(DB_NAME)
        cur=conn.cursor()
        cur.execute("SELECT * FROM match WHERE player=?", (p,))
        d=cur.fetchone()
        conn.close()

        if not d:
            return 0

        runs,balls,fours,sixes,wkts,catches=d[1],d[2],d[3],d[4],d[8],d[9]
        score=runs//2 + fours + sixes*2 + wkts*10 + catches*10

        if runs>=50: score+=5
        if runs>=100: score+=10

        if balls>0:
            sr=(runs/balls)*100
            if sr>100: score+=4
            elif sr>=80: score+=2

        return score

    def update_score(self):
        total=sum(self.calculate_score(p) for p in self.lb2.get(0,END))
        self.score_label.config(text=f"Score: {total}")

    def evaluate(self):
        total=sum(self.calculate_score(p) for p in self.lb2.get(0,END))
        messagebox.showinfo("Score",f"Team Score: {total}")

    def save_team(self):
        if not self.team_name:
            messagebox.showerror("Error","Create team first")
            return
        players=",".join(self.lb2.get(0,END))
        conn=sqlite3.connect(DB_NAME)
        cur=conn.cursor()
        cur.execute("INSERT INTO teams VALUES (?,?,?)",(self.team_name,players,0))
        conn.commit()
        conn.close()
        messagebox.showinfo("Saved","Team saved")


# ---------------- RUN ----------------
if __name__=="__main__":
    init_db()
    insert_data()

    root=Tk()
    app=FantasyApp(root)
    root.mainloop()