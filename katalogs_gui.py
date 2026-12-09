# Filmu un spēļu katalogs v1.0 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox
import random

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

# Atjauno sarakstu, parādot kārtas numuru, nosaukumu, tipu, žanru, vērtējumu un statusu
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

    if nosaukums == "" or zanrs == "":
        messagebox.showerror("Kļūda", "Nosaukums un žanrs nedrīkst būt tukši!")
        return

    try:
        vertejums = int(vertejums_teksts)
        if not (0 <= vertejums <= 10):
            messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim no 0 līdz 10!")
            return
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējuma laukā jāievada vesels skaitlis (0–10)!")
        return

    katalogs.append({
        "nosaukums": nosaukums,
        "tips": tips,
        "zanrs": zanrs,
        "vertejums": vertejums,
        "statuss": statuss
    })

    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("Plānots")
    atjaunot_sarakstu()

    messagebox.showinfo("Veiksmīgi", f"Ieraksts '{nosaukums}' pievienots katalogam!")

# 1. jauna funkcija: Atlasa plānotos ierakstus un iesaka vienu nejaušu
def ieteikt_sovacaram():
    planotie_ieraksti = []
    for ieraksts in katalogs:
        if ieraksts["statuss"] == "Plānots":
            planotie_ieraksti.append(ieraksts)

    if len(planotie_ieraksti) == 0:
        messagebox.showinfo("Ieteikums", "Nav neviena plānota ieraksta! Pievieno kādu ar statusu 'Plānots'.")
    else:
        izvele = random.choice(planotie_ieraksti)
        messagebox.showinfo(
            "Ko skatīties / spēlēt šovakar?",
            f"Iesaku: {izvele['nosaukums']} ({izvele['tips']}, žanrs: {izvele['zanrs']})"
        )

# 2. jauna funkcija: Meklē ierakstus pēc nosaukuma vai žanra daļas
def meklet_kataloga():
    mekletais_teksts = ievade_meklesana.get().strip().lower()
    if mekletais_teksts == "":
        atjaunot_sarakstu()
        return

    atrastie_ieraksti = []
    for ieraksts in katalogs:
        if mekletais_teksts in ieraksts["nosaukums"].lower() or mekletais_teksts in ieraksts["zanrs"].lower():
            atrastie_ieraksti.append(ieraksts)

    if len(atrastie_ieraksti) == 0:
        messagebox.showinfo("Meklēšana", "Nekas netika atrasts")
    else:
        saraksta_logs.delete(0, tk.END)
        for indeks, ieraksts in enumerate(atrastie_ieraksti, start=1):
            teksts = (
                f"{indeks}. {ieraksts['nosaukums']} | {ieraksts['tips']} | "
                f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 | [{ieraksts['statuss']}]"
            )
            saraksta_logs.insert(tk.END, teksts)

# 3. jauna funkcija: Aprēķina kopējo skaitu, vidējo un augstāko vērtējumu (bez sum() un max())
def paradit_statistiku():
    kopejais_skaits = len(katalogs)
    vertejumu_summa = 0
    novertetie_skaits = 0
    augstakais_vertejums = -1
    labakais_nosaukums = ""

    for ieraksts in katalogs:
        if ieraksts["vertejums"] > 0:
            vertejumu_summa += ieraksts["vertejums"]
            novertetie_skaits += 1
            if ieraksts["vertejums"] > augstakais_vertejums:
                augstakais_vertejums = ieraksts["vertejums"]
                labakais_nosaukums = ieraksts["nosaukums"]

    if novertetie_skaits > 0:
        videjais_vertejums = round(vertejumu_summa / novertetie_skaits, 2)
        zinojums = (
            f"Kopējais ierakstu skaits: {kopejais_skaits}\n"
            f"Novērtētie ieraksti: {novertetie_skaits}\n"
            f"Vidējais vērtējums: {videjais_vertejums}/10\n"
            f"Augstākais vērtējums: {labakais_nosaukums} ({augstakais_vertejums}/10)"
        )
    else:
        zinojums = f"Kopējais ierakstu skaits: {kopejais_skaits}\nVēl nav neviena novērtēta ieraksta."

    messagebox.showinfo("Kataloga statistika", zinojums)

# Galvenais logs
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v1.0")
logs.geometry("580x620")
logs.configure(bg="#f0f4f8")

# Virsraksts
virsraksts = tk.Label(
    logs,
    text="Filmu un spēļu katalogs v1.0",
    font=("Arial", 16, "bold"),
    bg="#f0f4f8",
    fg="#1e293b"
)
virsraksts.pack(pady=8)

# Meklēšanas josla (Frame)
meklesanas_ramis = tk.Frame(logs, bg="#f0f4f8")
meklesanas_ramis.pack(pady=4)

ievade_meklesana = tk.Entry(meklesanas_ramis, width=28)
ievade_meklesana.pack(side=tk.LEFT, padx=5)
tk.Button(meklesanas_ramis, text="Meklēt", command=meklet_kataloga, bg="#e2e8f0").pack(side=tk.LEFT, padx=3)
tk.Button(meklesanas_ramis, text="Rādīt visus", command=atjaunot_sarakstu, bg="#e2e8f0").pack(side=tk.LEFT, padx=3)

# Saraksta bloks (Frame)
saraksta_ramis = tk.Frame(logs, bg="#f0f4f8")
saraksta_ramis.pack(pady=5)

saraksta_logs = tk.Listbox(saraksta_ramis, width=74, height=9, font=("Consolas", 9))
saraksta_logs.pack()

# Jauno funkciju pogu rāmis
pogu_ramis = tk.Frame(logs, bg="#f0f4f8")
pogu_ramis.pack(pady=6)

tk.Button(
    pogu_ramis,
    text="Ko skatīties / spēlēt šovakar?",
    command=ieteikt_sovacaram,
    bg="#0284c7",
    fg="white",
    font=("Arial", 9, "bold"),
    padx=8,
    pady=4
).pack(side=tk.LEFT, padx=6)

tk.Button(
    pogu_ramis,
    text="Kataloga statistika",
    command=paradit_
