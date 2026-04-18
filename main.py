shaharlar = ["Toshkent", "Samarqand", "Buxoro", "Fargona", "Namangan"]
aholisi = [2.5, 0.5, 0.3, 0.2, 0.4]

for shahar, aholi in zip(shaharlar, aholisi):
    print(f"{shahar} — Aholisi: {aholi} mln")
