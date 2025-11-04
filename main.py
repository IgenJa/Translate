import tkinter as tk
from tkinter import ttk, messagebox

class ForditoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Fordító")
        self.root.geometry("1000x500")
        self.root.minsize(800, 400)

        self.fordito_fuggveny = None  #log

        #main
        self.main_frame = tk.Frame(root)
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.main_frame.columnconfigure(0, weight=1)
        self.main_frame.columnconfigure(1, weight=1)
        self.main_frame.rowconfigure(0, weight=1)

        #left
        self.left_frame = tk.Frame(self.main_frame, borderwidth=1, relief="groove")
        self.left_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 5))

        #right
        self.right_frame = tk.Frame(self.main_frame, borderwidth=1, relief="groove")
        self.right_frame.grid(row=0, column=1, sticky="nsew", padx=(5, 0))

        #left
        self.input_left, self.output_left = self._setup_side(
            self.left_frame, "Előrefordítás", self.fordit_elore
        )

        #right
        self.input_right, self.output_right = self._setup_side(
            self.right_frame, "Visszafordítás", self.fordit_vissza
        )

        #log btn
        self.bottom_frame = tk.Frame(root)
        self.bottom_frame.pack(side="bottom", anchor="e", padx=10, pady=10)

        tk.Button(self.bottom_frame, text="Fordítási logika megadása", command=self.megad_logika).pack(side="right")

    def _setup_side(self, frame, title, translate_callback):
        """Két oldali UI (bemenet, gomb, kimenet)"""
        tk.Label(frame, text=title, font=("Arial", 12, "bold")).pack(pady=(10, 5))

        tk.Label(frame, text="Bemeneti szöveg:").pack(anchor="w", padx=10)
        input_box = tk.Text(frame, height=6, wrap="word")
        input_box.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        tk.Button(frame, text="Fordítás", command=lambda: translate_callback(input_box, output_box)).pack(pady=(0, 10))

        tk.Label(frame, text="Eredmény:").pack(anchor="w", padx=10)
        output_box = tk.Text(frame, height=6, wrap="word", state="disabled")
        output_box.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        return input_box, output_box

    def megad_logika(self):
        """Közös fordítási logika megadása"""
        win = tk.Toplevel(self.root)
        win.title("Fordítási logika megadása")
        win.geometry("500x500")

        tk.Label(win, text="Add meg a Python kódot, ami tartalmaz egy 'fordit(szoveg: str) -> str' függvényt:").pack(anchor="w", padx=10, pady=(10, 0))
        text_box = tk.Text(win, wrap="word")
        text_box.pack(fill="both", expand=True, padx=10, pady=10)

        def betolt():
            code = text_box.get("1.0", tk.END).strip()
            if not code:
                messagebox.showwarning("Hiányzó kód", "Nem adtál meg semmilyen kódot!")
                return

            try:
                namespace = {}
                exec(code, namespace)
                if "fordit" not in namespace or not callable(namespace["fordit"]):
                    messagebox.showerror("Hiba", "A kódnak tartalmaznia kell egy 'fordit(szoveg)' függvényt!")
                    return

                self.fordito_fuggveny = namespace["fordit"]
                messagebox.showinfo("Siker", "Fordítási logika sikeresen betöltve!")
                win.destroy()
            except Exception as e:
                messagebox.showerror("Hiba a logika betöltésekor", str(e))

        ttk.Button(win, text="Logika betöltése", command=betolt).pack(pady=10)

    def _fordit(self, input_box, output_box, irany):
        szoveg = input_box.get("1.0", tk.END).strip()
        if not szoveg:
            return

        if self.fordito_fuggveny is None:
            messagebox.showwarning("Nincs logika", "Előbb add meg a fordítási logikát a jobb alsó gombbal!")
            return

        try:
            eredmeny = self.fordito_fuggveny(szoveg)
        except Exception as e:
            messagebox.showerror(f"Hiba a {irany} közben", str(e))
            return

        output_box.config(state="normal")
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, str(eredmeny))
        output_box.config(state="disabled")

    def fordit_elore(self, input_box, output_box):
        self._fordit(input_box, output_box, "előrefordítás")

    def fordit_vissza(self, input_box, output_box):
        self._fordit(input_box, output_box, "visszafordítás")


if __name__ == "__main__":
    root = tk.Tk()
    app = ForditoGUI(root)
    root.mainloop()
