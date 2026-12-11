import pandas as pd

df = pd.DataFrame({"valeur": [10, 20, 30, 40]})
resume = pd.DataFrame({"moyenne": [df["valeur"].mean()]})
resume.to_csv("resultats.csv", index=False)
print("Analyse terminee : resultats.csv genere.")
