import pandas as pd

def test_calcul_moyenne():
    valeurs = pd.Series([10, 20, 30, 40])
    assert valeurs.mean() == 25.0
