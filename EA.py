from pathlib import Path
import tkinter as tk
from tkinter import ttk
from haeufigkeit import *
from V import *
from binbaum import *

fenster = tk.Tk()
fenster.title("Huffman-Codierung")
fenster.columnconfigure(0, weight=1)
fenster.rowconfigure(0, weight=1)
fenster_icon = tk.PhotoImage(file=str(Path(__file__).with_name("icon.png")))
fenster.iconphoto(True, fenster_icon)


eingabe_var = tk.StringVar(value="Text")
baumkey_var = tk.StringVar(value="Noch kein Baumkey")
haeufigkeiten_var = tk.StringVar(value="Noch keine Häufigkeiten")
ersparnis_var = tk.StringVar(value="Noch keine Berechnung")
ergebnis_var = tk.StringVar(value="Hier erscheint die kodierte Nachricht")


def zeige_ausgaben(baumkey, kodierte_nachricht, haeufigkeiten, ersparnis):
    baumkey_var.set(baumkey)
    ergebnis_var.set(kodierte_nachricht)
    haeufigkeiten_var.set(haeufigkeiten)
    ersparnis_var.set(ersparnis)


def enter_klick():
    input = eingabe_var.get().lower()
    ist_binaer = bool(input) and set(input).issubset({"0", "1"})
    if ist_binaer == False:
        data = haeufigkeit(input)
        baum = erstelle_baum(data)
        baumkey = baum.traversierung_baum()
        codierte_nachricht = ""
        for i in input:
            codierte_nachricht += zeichencode(baum.baum, i)
        code = format(len(baumkey), '08b') + ''.join(format(ord(char), '08b') for char in baumkey) + codierte_nachricht
        ersparnis = round(1 - (len(code) / (len(input)*8)), 5) * 100
        zeige_ausgaben(baumkey, code, data, f"{ersparnis} %")
    else:
        len_baum_key = int(input[:8], 2)
        baumkey_temp = input[8:8+(len_baum_key*8)]
        baumkey = ''.join(chr(int(baumkey_temp[i:i+8],2)) for i in range(0, (len_baum_key*8), 8))
        baum = baum_bauen(baumkey)
        ergebnis = dekodiere(input[8+(len_baum_key*8):], baum)
        zeige_ausgaben(baumkey, ergebnis, None, "")
    return


hauptbereich = ttk.Frame(fenster, padding=12)
hauptbereich.grid(row=0, column=0, sticky="nsew")
hauptbereich.columnconfigure(0, weight=1)
hauptbereich.columnconfigure(1, weight=0)

ttk.Label(hauptbereich, text="Text eingeben:").grid(
    row=0, column=0, sticky="w", pady=(0, 4)
)
eingabe_feld = ttk.Entry(hauptbereich, textvariable=eingabe_var)
eingabe_feld.grid(row=1, column=0, sticky="ew", pady=(0, 12))
ttk.Button(hauptbereich, text="Enter", command=enter_klick).grid(
    row=1, column=1, sticky="ew", padx=(8, 0), pady=(0, 12)
)

baumkey_bereich = ttk.LabelFrame(hauptbereich, text="Baumkey", padding=8)
baumkey_bereich.grid(row=2, column=0, sticky="ew", pady=(0, 8))
ttk.Label(
    baumkey_bereich, textvariable=baumkey_var, anchor="w"
).grid(row=0, column=0, sticky="ew")

ergebnis_bereich = ttk.LabelFrame(hauptbereich, text="Ergebnis", padding=8)
ergebnis_bereich.grid(row=3, column=0, sticky="ew", pady=(0, 8))
ergebnis_bereich.columnconfigure(0, weight=1)
ergebnis_bereich.rowconfigure(0, weight=1)
ergebnis_anzeige = tk.Text(
    ergebnis_bereich,
    width=50,
    height=2,
    wrap="char",
    state="disabled",
    font=("Consolas", 10),
)
ergebnis_scrollbar = ttk.Scrollbar(
    ergebnis_bereich, orient="vertical", command=ergebnis_anzeige.yview
)
ergebnis_anzeige.configure(yscrollcommand=ergebnis_scrollbar.set)
ergebnis_anzeige.grid(row=0, column=0, sticky="nsew")
ergebnis_scrollbar.grid(row=0, column=1, sticky="ns")


def aktualisiere_ergebnis(*_):
    ergebnis_anzeige.configure(state="normal")
    ergebnis_anzeige.delete("1.0", "end")
    ergebnis_anzeige.insert("1.0", ergebnis_var.get())
    ergebnis_anzeige.update_idletasks()
    display_zeilen = ergebnis_anzeige.count("1.0", "end-1c", "displaylines")
    zeilen = display_zeilen[0] if display_zeilen else 1
    ergebnis_anzeige.configure(height=max(2, min(zeilen, 8)), state="disabled")


ergebnis_var.trace_add("write", aktualisiere_ergebnis)
aktualisiere_ergebnis()

haeufigkeiten_bereich = ttk.LabelFrame(
    hauptbereich, text="Häufigkeit der Zeichen", padding=8
)
haeufigkeiten_bereich.grid(row=4, column=0, sticky="ew", pady=(0, 8))
ttk.Label(
    haeufigkeiten_bereich,
    textvariable=haeufigkeiten_var,
    anchor="w",
    justify="left",
).grid(row=0, column=0, sticky="ew")

ersparnis_bereich = ttk.LabelFrame(hauptbereich, text="Ersparnis", padding=8)
ersparnis_bereich.grid(row=5, column=0, sticky="ew")
ttk.Label(
    ersparnis_bereich, textvariable=ersparnis_var, anchor="w").grid(row=0, column=0, sticky="ew")

fenster.mainloop()
