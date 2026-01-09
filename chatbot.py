import tkinter as tk
from tkinter import ttk

# Dictionaire
advice_by_sector = {
    "engineering": [
        "Pour les étudiants en génie au Maroc, envisagez des universités comme l'ENSA ou l'EHTP pour une éducation de qualité.",
        "Les étudiants en génie pourraient trouver des institutions comme l'INPT ou l'EMI adaptées à leurs aspirations académiques.",
        "Pour le génie, l'UIR et la FST pourraient offrir des programmes qui correspondent bien à vos intérêts."
    ],
    "medicine": [
        "Les étudiants en médecine au Maroc optent souvent pour des facultés comme la FMP ou l'UH2C pour leurs études.",
        "Envisagez des institutions comme la Faculté de Médecine et de Pharmacie pour poursuivre une carrière en médecine.",
        "Pour la médecine, des universités comme l'UIR ou l'UIR Rabat pourraient offrir une éducation et des ressources de qualité."
    ],
    "business": [
        "Pour les étudiants en commerce, des institutions comme l'ENCG ou l'ISCAE pourraient offrir d'excellents programmes.",
        "Envisagez des universités comme l'ENCG ou HEM pour une solide formation en commerce.",
        "Pour l'administration des affaires, l'EHTP et l'ENCG figurent parmi les meilleurs choix au Maroc."
    ],
    "law": [
        "Les étudiants en droit au Maroc peuvent envisager des facultés comme la FSJES ou l'UIR pour leurs études.",
        "Envisagez des institutions comme la FSJES Rabat ou l'UIR pour poursuivre une carrière en droit.",
        "Pour les études de droit, des universités comme l'Université Hassan II ou l'UIR pourraient offrir une éducation et des ressources de qualité."
    ],
    "ofppt": [
        "Pour la formation professionnelle et technique, l'OFPPT au Maroc propose divers programmes adaptés aux besoins de l'industrie.",
        "Envisagez les centres OFPPT à travers le Maroc pour une formation pratique et pratique dans des domaines tels que l'automobile, la construction, l'hôtellerie, et plus encore.",
        "Les programmes de l'OFPPT offrent souvent des parcours directs vers l'emploi, ce qui en fait une option précieuse pour les personnes orientées vers la carrière."
    ]
}

def get_advice(sector):
    if sector.lower() in advice_by_sector:
        return advice_by_sector[sector.lower()]
    else:
        return ["Désolé, je n'ai pas de conseils spécifiques pour ce secteur pour le moment."]

def show_advice():
    sector = sector_entry.get()
    advice_list = get_advice(sector)
    advice_text.config(state=tk.NORMAL)
    advice_text.insert(tk.END, f"Vous: {sector}\n", "user")
    for advice in advice_list:
        advice_text.insert(tk.END, f"Conseiller: {advice}\n", "assistant")
    advice_text.config(state=tk.DISABLED)
    sector_entry.delete(0, tk.END)

# Create a tkinter window
root = tk.Tk()
root.title("Conseiller en université marocaine")
root.geometry("600x400")
root.configure(background="#f0f0f0")

# Style
style = ttk.Style()
style.configure("Title.TLabel", font=("Helvetica", 20, "bold"), foreground="#333", background="#f0f0f0")
style.configure("TLabel", font=("Helvetica", 12), foreground="#333", background="#f0f0f0")
style.configure("TButton", font=("Helvetica", 12, "bold"), foreground="#fff", background="#090a0a")
style.configure("TEntry", font=("Helvetica", 12), foreground="#333", background="#090a0a")
style.configure("TText", font=("Helvetica", 12), foreground="#333", background="#fff")



# Chat textarea
advice_text = tk.Text(root, height=20, width=70)
advice_text.pack(pady=4)
advice_text.tag_config("user", foreground="blue")
advice_text.tag_config("assistant", foreground="black")
advice_text.insert(tk.END, "Conseiller: Bonjour! Comment puis-je vous aider?\n", "assistant")

#  input and button
input_frame = ttk.Frame(root)
input_frame.pack(pady=4)
sector_entry = ttk.Entry(input_frame, width=70)
sector_entry.grid(row=0, column=0, padx=10, pady=5)
sector_entry.focus()
get_advice_button = ttk.Button(input_frame, text="Envoyer", style="TButton", command=show_advice)
get_advice_button.grid(row=0, column=1, padx=10, pady=5)

root.mainloop()
