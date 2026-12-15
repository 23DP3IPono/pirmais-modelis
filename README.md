# Pirmais modelis no nulles

Šis projekts izveido pilnu ķēdi no neapstrādātiem datiem līdz modelim un secinājumiem.
Datu kopa ir **Breast Cancer Wisconsin (Original)** no UCI (699 krūts audzēju šūnu paraugi).
Modelis (lēmumu koks) no 9 šūnu mērījumiem prognozē, vai audzējs ir labdabīgs vai ļaundabīgs,
un tā precizitāte tiek salīdzināta ar bāzes līniju.

## Faili

```
dati/
    breast-cancer-wisconsin.data   oriģinālais fails no UCI (CSV bez galvenes), nemainīts
    AVOTS.txt                      saite, lejupielādes datums, licence
01_tirisana.py                     tīra datus un izveido tirs.csv
02_modelis.py                      apmāca modeli un izvada rezultātus
tirs.csv                           sakārtotie dati (izveido 01_tirisana.py)
rezultati.md                       rezultātu skaidrojums un pašvērtējums
README.md                          šis fails
```

## Kas vajadzīgs

- Python 3.10 vai jaunāks
- Bibliotēkas: **pandas** (darbs ar tabulām) un **scikit-learn** (modelis)

Instalēšana:

```
pip install pandas scikit-learn
```

## Kā palaist

Komandas jāpalaiž no projekta galvenās mapes (tur, kur ir šis README.md):

```
python 01_tirisana.py
python 02_modelis.py
```

Ja Windows neatpazīst komandu `python`, lieto `py` (piemēram, `py 01_tirisana.py`).

1. `01_tirisana.py` nolasa `dati/breast-cancer-wisconsin.data`, izvada, cik rindu bija sākumā,
   cik izmests katra iemesla dēļ un cik palika, un saglabā `tirs.csv`.
   Oriģinālais fails netiek mainīts.
2. `02_modelis.py` nolasa `tirs.csv`, sadala datus 80% treniņam un 20% testam,
   apmāca lēmumu koku un izvada modeļa precizitāti blakus bāzes līnijai,
   divas svarīgākās kolonnas un testa rindas, kurās modelis kļūdījās.

## Īsumā rezultāts

| | Precizitāte |
|---|---|
| Bāzes līnija (vienmēr "labdabīgs") | 0.652 |
| Lēmumu koks | 0.941 |

Svarīgākās kolonnas: `suna_izmers` un `kailie_kodoli`. Sīkāk skatīt `rezultati.md`.
