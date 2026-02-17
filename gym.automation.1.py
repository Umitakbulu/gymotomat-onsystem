import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk


# -------------------- MEMBER CLASS --------------------
class Member:
    def __init__(self, no, name, surname, regisdate, enddate):
        self.no = no
        self.name = name
        self.surname = surname
        self.regisdate = regisdate
        self.enddate = enddate


# -------------------- GYM CLASS --------------------
class Gym:
    def __init__(self):
        self.members = []


# -------------------- GUI CLASS --------------------
class GymGUI:
    def __init__(self, root):
        self.gym = Gym()

        # Screen size
        width = root.winfo_screenwidth()
        height = root.winfo_screenheight()

        root.title("Gym Automation System")
        root.geometry(f"{width}x{height}")

        # Background Image (PATH DÜZENLE!)
        self.bg_img = Image.open("C:/resim/gym.jpg")
        self.bg_img = self.bg_img.resize((width, height))
        self.bg_photo = ImageTk.PhotoImage(self.bg_img)

        # Canvas
        self.canvas = tk.Canvas(root, width=width, height=height)
        self.canvas.pack(fill="both", expand=True)

        self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        # Title
        self.title = tk.Label(
            root,
            text="Gym Automation System",
            font=("Arial", 36),
            bg="black",
            fg="white"
        )

        self.canvas.create_window(width//2, 80, window=self.title)

        # Buttons
        btn_style = {
            "font": ("Arial", 14),
            "bg": "black",
            "fg": "white",
            "width": 20,
            "height": 2
        }

        self.add_btn = tk.Button(root, text="Add Member", command=self.add_member, **btn_style)
        self.show_btn = tk.Button(root, text="Show Members", command=self.show_members, **btn_style)
        self.update_btn = tk.Button(root, text="Update Member", command=self.update_member, **btn_style)
        self.delete_btn = tk.Button(root, text="Delete Member", command=self.delete_member, **btn_style)
        self.exit_btn = tk.Button(root, text="Exit", command=root.quit, **btn_style)

        self.canvas.create_window(width//2, 200, window=self.add_btn)
        self.canvas.create_window(width//2, 270, window=self.show_btn)
        self.canvas.create_window(width//2, 340, window=self.update_btn)
        self.canvas.create_window(width//2, 410, window=self.delete_btn)
        self.canvas.create_window(width//2, 480, window=self.exit_btn)

    # ---------------- ADD MEMBER ----------------
    def add_member(self):

        def save():
            name = name_e.get()
            surname = surname_e.get()
            reg = reg_e.get()
            end = end_e.get()

            if not (name and surname and reg and end):
                messagebox.showerror("Error", "All fields required!")
                return

            no = len(self.gym.members) + 1

            member = Member(no, name, surname, reg, end)
            self.gym.members.append(member)

            messagebox.showinfo("Success", "Member Added")
            win.destroy()

        win = tk.Toplevel()
        win.title("Add Member")

        tk.Label(win, text="Name").pack()
        name_e = tk.Entry(win)
        name_e.pack()

        tk.Label(win, text="Surname").pack()
        surname_e = tk.Entry(win)
        surname_e.pack()

        tk.Label(win, text="Register Date").pack()
        reg_e = tk.Entry(win)
        reg_e.pack()

        tk.Label(win, text="End Date").pack()
        end_e = tk.Entry(win)
        end_e.pack()

        tk.Button(win, text="Save", command=save).pack(pady=10)

    # ---------------- SHOW MEMBERS ----------------
    def show_members(self):

        if not self.gym.members:
            messagebox.showinfo("Info", "No members")
            return

        win = tk.Toplevel()
        win.title("Members")

        listbox = tk.Listbox(win, width=80, height=20)
        listbox.pack()

        listbox.insert(tk.END, "No   Name        Surname     RegDate     EndDate")
        listbox.insert(tk.END, "-" * 70)

        for m in self.gym.members:
            txt = f"{m.no:<4} {m.name:<12} {m.surname:<12} {m.regisdate:<10} {m.enddate}"
            listbox.insert(tk.END, txt)

    # ---------------- UPDATE MEMBER ----------------
    def update_member(self):

        def update():

            try:
                no = int(no_e.get())
            except:
                messagebox.showerror("Error", "Invalid number")
                return

            for m in self.gym.members:
                if m.no == no:
                    m.name = name_e.get()
                    m.surname = surname_e.get()
                    m.regisdate = reg_e.get()
                    m.enddate = end_e.get()

                    messagebox.showinfo("Success", "Updated")
                    win.destroy()
                    return

            messagebox.showerror("Error", "Member not found")

        win = tk.Toplevel()
        win.title("Update Member")

        tk.Label(win, text="Member No").pack()
        no_e = tk.Entry(win)
        no_e.pack()

        tk.Label(win, text="Name").pack()
        name_e = tk.Entry(win)
        name_e.pack()

        tk.Label(win, text="Surname").pack()
        surname_e = tk.Entry(win)
        surname_e.pack()

        tk.Label(win, text="Reg Date").pack()
        reg_e = tk.Entry(win)
        reg_e.pack()

        tk.Label(win, text="End Date").pack()
        end_e = tk.Entry(win)
        end_e.pack()

        tk.Button(win, text="Update", command=update).pack(pady=10)

    # ---------------- DELETE MEMBER ----------------
    def delete_member(self):

        def delete():

            try:
                no = int(no_e.get())
            except:
                messagebox.showerror("Error", "Invalid number")
                return

            for m in self.gym.members:
                if m.no == no:
                    self.gym.members.remove(m)

                    messagebox.showinfo("Success", "Deleted")
                    win.destroy()
                    return

            messagebox.showerror("Error", "Not found")

        win = tk.Toplevel()
        win.title("Delete Member")

        tk.Label(win, text="Member No").pack()
        no_e = tk.Entry(win)
        no_e.pack()

        tk.Button(win, text="Delete", command=delete).pack(pady=10)


# ---------------- MAIN ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = GymGUI(root)
    root.mainloop()
