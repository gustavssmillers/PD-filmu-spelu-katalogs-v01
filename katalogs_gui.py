# Filmu un spēļu katalogs v0.2 (B variants - Tkinter UX un validācija)
import tkinter as tk
from tkinter import messagebox

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

# Atjauno sarakstu, parādot arī kārtas numuru, žanru un statusu
def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for indeks, ieraksts in enumerate(katalogs, start=1):
        teksts = (
            f"{indeks}. {ieraksts['nosaukums']} | {ieraksts['tips']} | "
            f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 | [{ieraksts['statuss']}]"
        )
        saraksta_logs.insert(tk.END, teksts)

# Pārbauda ievades datus un pievieno jaunu ierakstu katalogam
def pievienot_ierakstu():
    nosaukums = ievade_nosaukums.get().strip()
    tips = tips_var.get()
    zanrs = ievade_zanrs.get().strip()
    vertejums_teksts = ievade_vertejums.get().strip()
    statuss = statuss_var.get()

    # 1. Tukšu teksta lauku pārbaude
    if nosaukums == "" or zanrs == "":
        messagebox.showerror("Kļūda", "Nosaukums un žanrs nedrīkst būt tukši!")
        return

    # 2. Vērtējuma tipa un robežu (0–10) pārbaude
    try:
        vertejums = int(vertejums_teksts)
        if not (0 <= vertejums <= 10):
            messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim no 0 līdz 10!")
            return
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējuma laukā jāievada vesels skaitlis (0–10)!")
        return

    # Pievieno pārbaudīto ierakstu
    katalogs.append({
        "nosaukums": nosaukums,
        "tips": tips,
        "zanrs": zanrs,
        "vertejums": vertejums,
        "statuss": statuss
    })

    # Notīra ievades laukus un atjauno sarakstu
    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("Plānots")
    atjaunot_sarakstu()

    messagebox.showinfo("Veiksmīgi", f"Ieraksts '{nosaukums}' pievienots katalogam!")

# Galvenais logs ar fona krāsu
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.2")
logs.geometry("560x520")
logs.configure(bg="#f0f4f8")

# Virsraksts
virsraksts = tk.Label(
    logs,
    text="Filmu un spēļu katalogs",
    font=("Arial", 16, "bold"),
    bg="#f0f4f8",
    fg="#1e293b"
)
virsraksts.pack(pady=10)

# Saraksta bloks (Frame)
saraksta_ramis = tk.Frame(logs, bg="#f0f4f8")
saraksta_ramis.pack(pady=5)

saraksta_logs = tk.Listbox(saraksta_ramis, width=72, height=10, font=("Consolas", 9))
saraksta_logs.pack()

# Ievades formas bloks sakārtots ar .grid()
formas_ramis = tk.Frame(logs, bg="#e2e8f0", padx=15, pady=15, relief="groove", bd=1)
formas_ramis.pack(pady=12)

tk.Label(formas_ramis, text="Nosaukums:", bg="#e2e8f0", font=("Arial", 10)).grid(row=0, column=0, sticky="e", padx=5, pady=4)
ievade_nosaukums = tk.Entry(formas_ramis, width=25)
ievade_nosaukums.grid(row=0, column=1, padx=5, pady=4)

tk.Label(formas_ramis, text="Tips:", bg="#e2e8f0", font=("Arial", 10)).grid(row=1, column=0, sticky="e", padx=5, pady=4)
tips_var = tk.StringVar(value="Filma")
izvelne_tips = tk.OptionMenu(formas_ramis, tips_var, "Filma", "Spēle")
izvelne_tips.config(width=19)
izvelne_tips.grid(row=1, column=1, sticky="w", padx=5, pady=4)

tk.Label(formas_ramis, text="Žanrs:", bg="#e2e8f0", font=("Arial", 10)).grid(row=2, column=0, sticky="e", padx=5, pady=4)
ievade_zanrs = tk.Entry(formas_ramis, width=25)
ievade_zanrs.grid(row=2, column=1, padx=5, pady=4)

tk.Label(formas_ramis, text="Vērtējums (0-10):", bg="#e2e8f0", font=("Arial", 10)).grid(row=3, column=0, sticky="e", padx=5, pady=4)
ievade_vertejums = tk.Entry(formas_ramis, width=25)
ievade_vertejums.grid(row=3, column=1, padx=5, pady=4)

tk.Label(formas_ramis, text="Statuss:", bg="#e2e8f0", font=("Arial", 10)).grid(row=4, column=0, sticky="e", padx=5, pady=4)
statuss_var = tk.StringVar(value="Plānots")
izvelne_statuss = tk.OptionMenu(formas_ramis, statuss_var, "Pabeigts", "Plānots")
izvelne_statuss.config(width=19)
izvelne_statuss.grid(row=4, column=1, sticky="w", padx=5, pady=4)

# Pievienošanas poga
tk.Button(
    logs,
    text="Pievienot ierakstu",
    command=pievienot_ierakstu,
    bg="#2563eb",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=12,
    pady=5
).pack(pady=5)

atjaunot_sarakstu()
logs.mainloop()
