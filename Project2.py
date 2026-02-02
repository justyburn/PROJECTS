import tkinter as tk
from tkinter import ttk, messagebox


# -----------------------------
# DATA CLASSES
# -----------------------------
class Reading:
    def __init__(self, rtype, staff, station):
        self.rtype = rtype
        self.staff = staff
        self.station = station
        self.rl = None


class InstrumentSetup:
    def __init__(self, setup_id):
        self.setup_id = setup_id
        self.readings = []
        self.hoc = None

    def add_reading(self, reading):
        self.readings.append(reading)

    def compute(self, known_rl):
        bs = next((r for r in self.readings if r.rtype == "BS"), None)
        if not bs:
            raise ValueError("BS reading missing")

        self.hoc = known_rl + bs.staff

        for r in self.readings:
            r.rl = self.hoc - r.staff

        fs = next((r for r in self.readings if r.rtype == "FS"), None)
        if not fs:
            raise ValueError("FS reading missing")

        return fs.rl


# -----------------------------
# GUI APPLICATION
# -----------------------------
class LevellingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Digital Levelling Calculator (HOC Method)")
        self.root.geometry("850x500")

        self.current_rl = None
        self.setup_id = 1
        self.setup = InstrumentSetup(self.setup_id)

        self.create_widgets()

    def create_widgets(self):
        # TBM input
        tk.Label(self.root, text="Starting TBM RL").grid(row=0, column=0, padx=5, pady=5)
        self.tbm_entry = tk.Entry(self.root)
        self.tbm_entry.grid(row=0, column=1)

        tk.Button(self.root, text="Set TBM", command=self.set_tbm).grid(row=0, column=2)

        # Reading inputs
        tk.Label(self.root, text="Reading Type").grid(row=1, column=0)
        self.type_box = ttk.Combobox(self.root, values=["BS", "IS", "FS"])
        self.type_box.grid(row=1, column=1)

        tk.Label(self.root, text="Staff Reading").grid(row=2, column=0)
        self.staff_entry = tk.Entry(self.root)
        self.staff_entry.grid(row=2, column=1)

        tk.Label(self.root, text="Station Name").grid(row=3, column=0)
        self.station_entry = tk.Entry(self.root)
        self.station_entry.grid(row=3, column=1)

        tk.Button(self.root, text="Add Reading", command=self.add_reading).grid(row=4, column=1)

        # Table
        columns = ("Setup", "Station", "Type", "Staff", "HOC", "RL")
        self.table = ttk.Treeview(self.root, columns=columns, show="headings")

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, width=120)

        self.table.grid(row=5, column=0, columnspan=4, pady=20)

        # Buttons
        tk.Button(self.root, text="Finish Setup", command=self.finish_setup).grid(row=6, column=1)
        tk.Button(self.root, text="New Setup", command=self.new_setup).grid(row=6, column=2)

    def set_tbm(self):
        try:
            self.current_rl = float(self.tbm_entry.get())
            messagebox.showinfo("TBM Set", f"Starting RL set to {self.current_rl}")
        except ValueError:
            messagebox.showerror("Error", "Enter a valid TBM RL")

    def add_reading(self):
        try:
            rtype = self.type_box.get()
            staff = float(self.staff_entry.get())
            station = self.station_entry.get()

            if rtype not in ["BS", "IS", "FS"]:
                raise ValueError

            self.setup.add_reading(Reading(rtype, staff, station))

            self.staff_entry.delete(0, tk.END)
            self.station_entry.delete(0, tk.END)

        except:
            messagebox.showerror("Error", "Invalid reading input")

    def finish_setup(self):
        try:
            self.current_rl = self.setup.compute(self.current_rl)

            for r in self.setup.readings:
                self.table.insert(
                    "",
                    "end",
                    values=(
                        self.setup.setup_id,
                        r.station,
                        r.rtype,
                        f"{r.staff:.3f}",
                        f"{self.setup.hoc:.3f}",
                        f"{r.rl:.3f}",
                    ),
                )

            messagebox.showinfo("Success", f"Setup {self.setup.setup_id} completed")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def new_setup(self):
        self.setup_id += 1
        self.setup = InstrumentSetup(self.setup_id)
        messagebox.showinfo("New Setup", f"Instrument Setup {self.setup_id} started")


# -----------------------------
# RUN APPLICATION
# -----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = LevellingApp(root)
    root.mainloop()
