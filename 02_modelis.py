# 02_modelis.py
# Nolasa tirs.csv, sadala datus treniņa un testa daļā, apmāca lēmumu koku
# un salīdzina tā precizitāti ar bāzes līniju.

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score

# Nolasām tīros datus, ko izveidoja 01_tirisana.py.
dati = pd.read_csv("tirs.csv")

# X ir tas, no kā prognozējam (9 mērījumi), y ir tas, ko prognozējam (klase).
X = dati.drop(columns=["klase"])
y = dati["klase"]

# Sadalām datus: 80% treniņam, 20% testam.
# random_state=42 nozīmē, ka sadalījums katru reizi būs vienāds (rezultātu var atkārtot).
# stratify=y nozīmē, ka abās daļās labdabīgo un ļaundabīgo attiecība ir tāda pati kā visos datos.
X_trenins, X_tests, y_trenins, y_tests = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print("Treniņa rindas:", len(X_trenins), " Testa rindas:", len(X_tests))

# Modelis: lēmumu koks (DecisionTreeClassifier). Tas uzdod jautājumus "vai mērījums > N?"
# max_depth=3 nozīmē ne vairāk kā 3 jautājumi pēc kārtas, lai koks būtu vienkāršs
# un neiemācītos treniņa datus no galvas.
modelis = DecisionTreeClassifier(max_depth=3, random_state=42)
modelis.fit(X_trenins, y_trenins)  # fit = apmācīt modeli uz treniņa datiem

# Izdrukājam koka noteikumus teksta veidā, lai var redzēt, kādus jautājumus modelis uzdod.
print()
print("Lēmumu koka noteikumi:")
print(export_text(modelis, feature_names=list(X.columns)))

# Modelis prognozē testa datiem, kurus tas apmācības laikā nav redzējis.
prognozes = modelis.predict(X_tests)
modela_precizitate = accuracy_score(y_tests, prognozes)  # daļa pareizo atbilžu

# BĀZES LĪNIJA: ja vienmēr atbildētu ar biežāko klasi treniņa datos.
biezaka_klase = y_trenins.value_counts().idxmax()
bazes_precizitate = (y_tests == biezaka_klase).mean()

print()
print("Biežākā klase treniņa datos:", biezaka_klase)
print(f"Bāzes līnijas precizitāte: {bazes_precizitate:.3f}")
print(f"Modeļa precizitāte:        {modela_precizitate:.3f}")
print(f"Starpība:                  {modela_precizitate - bazes_precizitate:+.3f}")

# Kolonnu svarīgums: cik lielu daļu no koka lēmumiem nodrošina katra kolonna (summa = 1).
svarigums = pd.Series(modelis.feature_importances_, index=X.columns)
svarigums = svarigums.sort_values(ascending=False)
print()
print("Kolonnu svarīgums (visas):")
print(svarigums.round(3).to_string())
print("Divas svarīgākās kolonnas:", list(svarigums.index[:2]))

# Atrodam testa rindas, kurās modelis kļūdījās, lai tās varētu aplūkot rezultati.md.
testa_tabula = X_tests.copy()
testa_tabula["patiesa_klase"] = y_tests
testa_tabula["prognoze"] = prognozes
kludas = testa_tabula[testa_tabula["patiesa_klase"] != testa_tabula["prognoze"]]
print()
print("Kļūdainās testa rindas:", len(kludas))
print(kludas.to_string())
