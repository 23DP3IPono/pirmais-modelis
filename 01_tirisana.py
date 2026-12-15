# 01_tirisana.py
# Nolasa neapstrādātos datus no mapes dati/, sakārto tos un saglabā failā tirs.csv.
# Oriģinālais fails netiek mainīts: mēs to tikai nolasām.

import pandas as pd

# Ceļš uz oriģinālo failu un uz tīro failu, ko izveidosim.
IEVADES_FAILS = "dati/breast-cancer-wisconsin.data"
IZVADES_FAILS = "tirs.csv"

# Failā nav galvenes rindas, tāpēc kolonnu nosaukumus ierakstām paši (no UCI apraksta).
KOLONNAS = [
    "id",             # parauga numurs (nav īpašība, tikai identifikators)
    "biezums",        # Clump Thickness - šūnu kopas biezums
    "suna_izmers",    # Uniformity of Cell Size - cik vienādi ir šūnu izmēri
    "suna_forma",     # Uniformity of Cell Shape - cik vienādas ir šūnu formas
    "salipums",       # Marginal Adhesion - cik cieši šūnas turas kopā
    "epitel_izmers",  # Single Epithelial Cell Size - epitēlija šūnas izmērs
    "kailie_kodoli",  # Bare Nuclei - kodoli bez apkārtējās šūnas
    "hromatins",      # Bland Chromatin - hromatīna izskats kodolā
    "kodolini",       # Normal Nucleoli - kodoliņu izskats
    "mitozes",        # Mitoses - cik bieži šūnas dalās
    "klase",          # 2 = labdabīgs, 4 = ļaundabīgs (to mēs prognozēsim)
]
MERIJUMI = KOLONNAS[1:10]  # deviņas mērījumu kolonnas (bez id un klases)

# 1. solis: nolasām failu; header=None, jo šī faila pirmā rinda jau ir dati, nevis nosaukumi.
dati = pd.read_csv(IEVADES_FAILS, header=None, names=KOLONNAS)
rindas_sakuma = len(dati)
print("Rindu skaits sākumā:", rindas_sakuma)

# 2. solis: izmetam pilnīgi vienādas rindas, jo šajā failā daži ieraksti ir ievadīti divreiz,
# un dublikāts var nonākt gan treniņa, gan testa daļā, padarot testu negodīgi vieglu.
pirms = len(dati)
dati = dati.drop_duplicates()
izmesti_dublikati = pirms - len(dati)
print("Izmesti pilnīgi vienādi dublikāti:", izmesti_dublikati)

# 3. solis: kolonnā kailie_kodoli trūkstošās vērtības ir ierakstītas kā "?",
# tāpēc pandas visu kolonnu nolasa kā tekstu; "?" aizstājam ar tukšu vērtību.
dati["kailie_kodoli"] = dati["kailie_kodoli"].replace("?", pd.NA)

# 4. solis: izmetam rindas ar tukšu kailie_kodoli, jo tādu ir maz (ap 2% no visām)
# un izdomāt šūnu mērījumu medicīnas datos būtu sliktāk nekā šīs rindas neizmantot.
pirms = len(dati)
dati = dati.dropna(subset=["kailie_kodoli"])
izmesti_trukstosie = pirms - len(dati)
print("Izmestas rindas ar trūkstošu vērtību ('?'):", izmesti_trukstosie)

# 5. solis: tagad, kad "?" vairs nav, pārvēršam kolonnu par veseliem skaitļiem,
# jo modelis prot strādāt tikai ar skaitļiem, nevis ar tekstu.
dati["kailie_kodoli"] = dati["kailie_kodoli"].astype(int)

# 6. solis: pārbaudām, ka visi mērījumi ir no 1 līdz 10, kā rakstīts datu aprakstā;
# vērtība ārpus šī intervāla nozīmētu ievades kļūdu, tāpēc tādu rindu izmestu.
pirms = len(dati)
dati = dati[((dati[MERIJUMI] >= 1) & (dati[MERIJUMI] <= 10)).all(axis=1)]
izmesti_arpus = pirms - len(dati)
print("Izmestas rindas ar vērtību ārpus 1-10:", izmesti_arpus)

# 7. solis: klasi 2/4 pārvēršam saprotamos vārdos, jo skaitļi 2 un 4 neko neizsaka
# un rezultātos būs vieglāk lasīt "labdabigs" / "laundabigs".
dati["klase"] = dati["klase"].map({2: "labdabigs", 4: "laundabigs"})

# 8. solis: izmetam kolonnu id, jo tas ir tikai parauga numurs, nevis šūnu īpašība,
# un modelis no tā varētu "iemācīties" nejaušas sakarības (rindas netiek izmestas).
dati = dati.drop(columns=["id"])

# Saglabājam tīros datus jaunā failā; index=False, lai failā nebūtu lieka rindu numuru kolonna.
dati.to_csv(IZVADES_FAILS, index=False)

# Kopsavilkums: cik rindu bija, cik palika un cik izmests katra iemesla dēļ.
print()
print("KOPSAVILKUMS")
print("Sākumā:                    ", rindas_sakuma)
print("Izmesti dublikāti:         ", izmesti_dublikati)
print("Izmesti ar '?' (trūkst):   ", izmesti_trukstosie)
print("Izmesti ar vērtību ārpus:  ", izmesti_arpus)
print("Beigās palika:             ", len(dati))
print("Klašu sadalījums:")
print(dati["klase"].value_counts().to_string())
print("Saglabāts:", IZVADES_FAILS)
