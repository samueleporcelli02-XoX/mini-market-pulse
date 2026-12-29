import pandas as pd

print("MINI MARKET PULSE")
print("Programma avviato")
import os

print("Cartella di lavoro:", os.getcwd())
df = pd.read_csv("../data/raw/sales.csv")
print(df)

print("\nDIMENSIONI DATASET:")
print(df.shape)

print("\nINFORMAZIONI DATASET:")
print(df.info())

print("\nSTATISTICHE DESCRITTIVE:")
print(df.describe())

print("\nTIPI DI DATO:")
print(df.dtypes)
#CONVERTIAMO LE STRINGHE IN DATETIME
df["data"] = pd.to_datetime(df["data"])

#FATTURATO 
df["fatturato"] = df["quantita"] * df["prezzo_unitario"]
print(df)

#FATTURATO COMPLESSIVO
fatturato_complessivo = df["fatturato"].sum()
print(fatturato_complessivo)

#FATTURATO MEDIO
fatturato_medio = df["fatturato"].mean()
print(fatturato_medio)

#FATTURATO TOTALE X CATEGORIA
massimo = df.groupby("categoria")["fatturato"].sum()
print(massimo)

#CATEGORIA FATTURATO MASSIMO 
categoria_migliore = massimo.idxmax()
print(categoria_migliore)

#PRODOTTO CHE GENERA PIU' FATTURATO
prod_max = df.groupby("prodotto")["fatturato"].sum()
prodotto = prod_max.idxmax()
print(prodotto)

#PRODOTTO PIU' VENDUTO
best = df.groupby("prodotto")["quantita"].sum()
prodotto_piu_venduto = best.idxmax()
print(prodotto_piu_venduto)

#GIORNO PIU FRUTTUOSO
goat = df.groupby("data")["fatturato"].sum()
bestday = goat.idxmax()
print(bestday)
#print(goat)

#VARIAZIONE GIORNALIERA
variazione = goat.diff()
print(variazione)

#VARIAZIONE %
vary = (goat.diff() / goat.shift(1)) * 100
print(vary.round(2))

#OR

vary = goat.pct_change() * 100
print(vary.round(2))

#PREZZO MEDIO X PRODOTTO
pm = df.groupby("prodotto")["prezzo_unitario"].mean()
print(pm)

#PREZZO MEDIO PER FATTURATO
pmf = fatturato_complessivo / df["quantita"].sum()
print(pmf.round())

#INCIDENZA PERCENTUALE DI OGNI PRODOTTO
incent = (prod_max / fatturato_complessivo) * 100
print(incent.round())

#ORDINARE DECRESCENTEMENTE
print(prod_max.sort_values(ascending=False))
print(best.sort_values(ascending=False))
print(massimo.sort_values(ascending=False))

#ESTRARRE I MESI
mesi = df["data"].dt.month
print(mesi)

#FATTURATO PER MESE
fatmon = df["fatturato"].groupby(mesi).sum()
print(fatmon)

#ESTRARRE I GIORNO
giorni = df["data"].dt.day_name()
fatday = df["fatturato"].groupby(giorni).sum()
print(fatday)

#ORDINARE GLI INDICI
nuovo_indice = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]
ord = fatday.reindex(nuovo_indice)
print(ord)

#GIORNI MIGLIORI E PEGGIORI
greatday= ord.idxmax()
worstday= ord.idxmin()
print(ord[greatday],ord[worstday])

#TROVARE IL WEEKEND
weeknd = giorni[giorni.isin(["Saturday", "Sunday"])]
print(weeknd)

#FATTURATO WEEKEND
fatturato_weekend = df.loc[
    giorni.isin(["Saturday", "Sunday"]),
    "fatturato"
]
print(fatturato_weekend.sum())

#OR
weeknd = giorni[giorni.isin(["Saturday", "Sunday"])]
fatturato_weekend = df.loc[weeknd.index, "fatturato"]

#FATTURATO INFRASETTIMANALE
fatturato_week = df.loc[
    ~giorni.isin(["Saturday", "Sunday"]),
    "fatturato"
]
print(fatturato_week.sum())

#CONTEGGIO VALORI MANCANTI
missing = df.isna().sum()
print(missing)

#RIGHE DUPLICATE
duples = df.duplicated().sum()
print(duples)

#ESPORTARE 
df.to_csv("../data/processed/sales_clean.csv", index=False)