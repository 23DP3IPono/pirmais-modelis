# Rezultāti: pirmais modelis no nulles

## 1. Kas ir šie dati un no kurienes tie nāk?

Datu kopa ir **Breast Cancer Wisconsin (Original)** no UCI Machine Learning Repository
(saite un licence ir failā `dati/AVOTS.txt`). Datus 1989.–1991. gadā savāca ārsts
William H. Wolberg Viskonsinas Universitātes slimnīcā (ASV).

Katra rinda ir viens krūts audzēja šūnu paraugs, kas paņemts ar adatu (biopsija).
Ārsts zem mikroskopa novērtēja 9 šūnu īpašības skalā no 1 līdz 10
(piemēram, šūnu izmēra vienveidība, kailie kodoli, šūnu kopas biezums).
Pēdējā kolonna ir diagnoze: **2 = labdabīgs** audzējs, **4 = ļaundabīgs** audzējs.
Modelis mēģina no 9 mērījumiem prognozēt šo diagnozi.

Oriģinālajā failā ir 699 rindas un 11 kolonnas (id, 9 mērījumi, klase).

## 2. Kas ar datiem bija nepareizi un ko es ar tiem izdarīju?

| Problēma | Ko izdarīju | Rindas |
|---|---|---|
| Failā nav galvenes rindas (kolonnām nav nosaukumu) | Nosaukumus ierakstīju pats pēc UCI apraksta | 0 izmestas |
| 8 rindas ir pilnīgi vienādas ar citu rindu (dublikāti, ieskaitot id) | Izmetu dublikātus | **8 izmestas** |
| Kolonnā `kailie_kodoli` trūkstošās vērtības ir ierakstītas kā `?`, tāpēc visa kolonna nolasās kā teksts, nevis skaitļi (nepareizs datu tips) | `?` aizstāju ar tukšu vērtību, tās rindas izmetu, kolonnu pārvērtu par veseliem skaitļiem | **16 izmestas** |
| Pārbaudīju, vai visi mērījumi ir 1–10 | Kļūdainu vērtību nebija | 0 izmestas |
| Kolonna `id` ir tikai parauga numurs, nevis īpašība | Izmetu kolonnu (ne rindas) | 0 izmestas |
| Klase ir kodēta kā 2 un 4 | Pārvērtu par `labdabigs` / `laundabigs` | 0 izmestas |

**Sākumā 699 rindas → izmestas 24 (8 dublikāti + 16 ar `?`) → beigās 675 rindas.**
Tīrajos datos ir 439 labdabīgi un 236 ļaundabīgi gadījumi.

Rindas ar `?` izmetu, nevis aizpildīju ar vidējo vērtību, jo tās ir tikai ap 2%
datu, un medicīnas mērījumu "izdomāšana" varētu sagrozīt rezultātu vairāk nekā
šo dažu rindu zaudēšana.

Piezīme: arī pēc tīrīšanas 226 rindām mērījumi sakrīt ar kādu citu rindu, bet id ir cits.
Tos neizmetu, jo tie ir dažādi pacienti: skala ir tikai 1–10, tāpēc daudziem
labdabīgiem paraugiem visi mērījumi ir vienādi (piemēram, visur 1).

## 3. Ko modelis prognozē un cik labi?

Modelis (lēmumu koks, `DecisionTreeClassifier`, dziļums 3) prognozē, vai audzējs ir
labdabīgs vai ļaundabīgs. Dati sadalīti: 540 rindas treniņam (80%), 135 testam (20%).

| | Precizitāte uz testa datiem |
|---|---|
| Bāzes līnija (vienmēr atbild "labdabigs") | **0.652** (65.2%) |
| Lēmumu koks | **0.941** (94.1%) |
| Starpība | **+0.289** (+28.9 procentpunkti) |

Starpība ir vērā ņemama: bāzes līnija kļūdās 47 no 135 testa gadījumiem,
modelis tikai 8 no 135. Tātad modelis tiešām kaut ko ir iemācījies no mērījumiem,
nevis tikai uzmin biežāko atbildi.

Bet no 8 kļūdām **6 ir ļaundabīgi audzēji, kurus modelis nosauca par labdabīgiem**.
Medicīnā tā ir bīstamākā kļūda, tāpēc 94% precizitāte nenozīmē, ka modelis ir "labs".

## 4. Kuras divas kolonnas izrādījās svarīgākās un vai tas ir loģiski?

1. **`suna_izmers`** (šūnu izmēra vienveidība) — svarīgums 0.850
2. **`kailie_kodoli`** (kailie kodoli) — svarīgums 0.133

Tas ir loģiski. Vēža šūnas aug nekontrolēti, tāpēc tās ir dažāda izmēra
(vienveidība zema, skalā augsts skaitlis). Kailie kodoli biežāk parādās ļaundabīgos
audzējos. Abas pazīmes ārsti izmanto arī paši, skatoties mikroskopā.

Tas, ka pārējām kolonnām svarīgums ir gandrīz 0, nenozīmē, ka tās ir nesvarīgas.
`suna_izmers` un `suna_forma` ir ļoti līdzīgas (tās mēra gandrīz to pašu), un koks
izvēlējās tikai vienu no tām. Koks arī uzdod tikai 3 jautājumus pēc kārtas, tāpēc
daudzas kolonnas vienkārši netiek izmantotas.

## 5. Viena konkrēta rinda, kurā modelis kļūdās

Oriģinālā faila **2. rinda** (id 1002945):

```
1002945,5,4,4,5,7,10,3,2,1,2
```

| biezums | suna_izmers | suna_forma | salipums | epitel_izmers | kailie_kodoli | hromatins | kodolini | mitozes | patiesā klase | prognoze |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 4 | 4 | 5 | 7 | **10** | 3 | 2 | 1 | labdabigs | **laundabigs** |

Kāpēc, manuprāt, modelis kļūdās: koks pārbauda `suna_izmers` (4, tātad starp 3.5 un 4.5)
un tad `kailie_kodoli`. Šai rindai `kailie_kodoli` ir 10, maksimālā vērtība, kas
treniņa datos gandrīz vienmēr nozīmē ļaundabīgu audzēju. Arī `epitel_izmers` (7) ir augsts.
Tātad šis paraugs pēc mērījumiem izskatās pēc ļaundabīga, bet patiesībā bija labdabīgs.
Tas ir netipisks gadījums, un ar šiem 9 mērījumiem modelis to nevar atšķirt.
Iespējams arī, ka ārsts kādu vērtību novērtēja subjektīvi (skala 1–10 ir cilvēka vērtējums).

## 6. Ko ar šo modeli NEDRĪKST darīt?

**Nedrīkst izmantot, lai īstiem pacientiem noteiktu diagnozi vai izlemtu, vai vajag ārstēšanu.**

Iemesli:
- Testā modelis 6 no 47 ļaundabīgajiem audzējiem (ap 13%) nosauca par labdabīgiem.
  Ja pacientam pateiktu "viss kārtībā", vēzis paliktu neārstēts.
- Dati ir tikai no vienas slimnīcas un viena ārsta 1989.–1991. gadā. Citā slimnīcā
  ar citu aparatūru un citu ārstu, kas vērtē 1–10 skalā, modelis var strādāt daudz sliktāk.
- Pārbaudīts tikai uz 135 testa rindām, tas ir pārāk maz medicīnas lēmumiem.

Modelis der tikai mācībām: lai saprastu, kā no datiem izveidot modeli.

## 7. Pašvērtējums

Izdevās iztīrīt datus un uztaisīt modeli, kas uzmin pareizi 94% gadījumu, kas ir daudz labāk nekā 65%, ja vienmēr minētu vienu atbildi. Neizdevās laicīgi iesniegt darbu, un vēl ilgi nevarēju palaist Python, jo tas nebija pareizi uzinstalēts. Nākamreiz sāktu agrāk un pirms tam pārbaudītu, vai datorā viss strādā.
