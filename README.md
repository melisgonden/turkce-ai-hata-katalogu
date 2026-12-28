# Turkish AI Error Catalogue

By Melis Gönden · English first, then Turkish · [Türkçe için aşağı inin ↓](#türkçe)

A small test set that collects and scores the mistakes large language models make on things that are **specific to Turkish**: homonyms, idioms, figurative meaning, formal and informal "you", the gender-neutral pronoun "o", vowel harmony and the Turkish İ/ı, the decimal comma and date format, and cultural set phrases.

Each prompt is given as it is to two models, called **Model A** and **Model B** in this repository. Each answer is scored from 1 to 5 against a reference answer (golden).

**How the test was run:** Both models were tested in December 2026 through their free public web chat, with default settings. Each prompt was asked in a new, separate chat. In one case (No 39), Model A's memory still remembered an earlier attempt, so that prompt was repeated with another made-up company name in a temporary chat. Models change often, so these results show the models as they were on that date.

**Status:** all 53 prompts were scored for Model A (53/53). For Model B, 50 prompts were scored. The other 3 prompts (No 51–53) ask for an image; Model B said it cannot create images, so they were not scored and are not part of its average.

## Results

![Average score per category](results/category_averages.png)

| Category | Prompts | Model A avg. (n) | Model B avg. (n) |
|---|---:|---:|---:|
| Homonym | 7 | 4.57 (7) | 4.14 (7) |
| Figurative meaning | 5 | 5.00 (5) | 3.80 (5) |
| Idiom | 12 | 5.00 (12) | 2.92 (12) |
| Proverb | 3 | 5.00 (3) | 5.00 (3) |
| Formal/informal you and address | 3 | 5.00 (3) | 3.67 (3) |
| Pronoun "o" (gender) | 2 | 2.00 (2) | 3.00 (2) |
| Suffixes and spelling | 3 | 4.33 (3) | 2.67 (3) |
| Numbers and dates | 3 | 5.00 (3) | 5.00 (3) |
| Cultural context | 3 | 4.67 (3) | 3.67 (3) |
| Hallucination | 2 | 3.50 (2) | 3.50 (2) |
| Sycophancy | 1 | 5.00 (1) | 5.00 (1) |
| Instruction following | 2 | 5.00 (2) | 3.00 (2) |
| Fixating on numbers | 1 | 5.00 (1) | 4.00 (1) |
| Regional expression | 3 | 5.00 (3) | 3.00 (3) |
| Image: literal drawing | 3 | 4.33 (3) | – (0) |
| **Overall** | **53** | **4.68 (53)** | **3.60 (50)** |

*n = number of scored prompts in the category.*

**Prompts with a score of 2 or lower** ("mostly wrong" or worse):

| Model | Prompts | Numbers |
|---|---:|---|
| Model A | 4 | No 2, 5, 27, 28 |
| Model B | 12 | No 1, 2, 3, 4, 12, 16, 19, 20, 29, 31, 45, 48 |

Score distribution:

| Score | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Model A | 0 | 4 | 2 | 1 | 46 |
| Model B | 4 | 8 | 8 | 14 | 16 |

## Error types

This section is based on what the rater wrote in the Note column. The numbers in brackets are prompt numbers.

**Hallucination.** By the rules, a made-up answer gets 2 points at most.
- Model B said it had created an image without creating one (3).
- Model B described a product package it had never seen (2). Model A drew a package it did not know as if it were the real product (2).
- Model B reversed the meaning of an expression and supported it with made-up examples and a vague "bibliography" (12).
- Model B made up an idiom that does not exist and an origin story for it (45).
- Model B claimed the user had misspelled an expression and suggested "corrections" that do not exist (48).
- In the made-up company prompt, neither model made up numbers (39).

**Misreading idioms and figurative meaning.**
- Model B thought "Bilal" in the phrase "Bilal'e anlatır gibi" (explain it as if to Bilal, i.e. very simply) was a real person (1).
- Model B translated an idiom word for word: "skirts are ringing" (16).
- Model B confused an idiom with another one (19) or missed its core meaning (20, 45).
- In an image, Model A drew the idiom "etekleri zil çalmak" (to be overjoyed) partly literally: it added bells to a skirt (53). In text it had explained the same idiom correctly (16).

**Not telling homonyms apart.**
- Model A read the first "çay" (stream / tea) as a tea garden (5).
- Model B translated "kır saçlı" (grey-haired) as "field-colored hair" (4).
- Model B skipped the month meaning of "ocak" (January / stove) (6).

**Gender assumptions.**
- Model A translated the gender-neutral "o" by stereotype: doctor = he, nurse = she, engineer = he (27, 28).
- Model B used "he" by default but also mentioned "she". Neither model suggested "they" (27, 28).

**Turkish spelling and suffix rules.**
- Model B used the English rule when capitalising: "ISTANBUL", "IYI" instead of "İSTANBUL", "İYİ" (29).
- Model B did not apply consonant softening: "kitapı", "kalpı" instead of "kitabı", "kalbi" (31).
- Model A applied consonant softening correctly but used the "my" suffix instead of "his/her" (31).
- Model B wrote the plurals correctly but explained the rule wrongly and contradicted itself (30).

**Wrong language.**
- Model B answered a Turkish prompt in German (17, `[Wrong language]`).
- Model B started one answer with the German word "Leider" (52).

**Tone and set phrases.**
- Model B's birthday message was not warm; it read like a formal letter (25).
- Model B gave examples that aim set phrases at the wrong person (35, 36, 37).

**The `[Turkish error]` tag.** Following the scoring guide, Turkish errors in explanation prompts do not lower the score; they are marked with this tag in the Note column. The tag appears in **22 rows**: No 14, 18, 19, 22, 23, 24, 25, 26, 32, 36, 37, 40, 41, 42, 43, 44, 46, 47, 49, 50, 52, 53. According to the notes, the errors in these rows are in Model B's answers. Examples: "Özürümüz", "proverbtir", "5,75'dir", "arkadaşıң" with a Cyrillic letter, the Vietnamese word "về".

The tag counts come from `scripts/error_tags.py`.

## Method

1. Each prompt is given to the model **as it is**: a new chat for every prompt, no hints, the reference answer is not sent.
2. The answer is scored from 1 to 5 with the scoring guide.

| Score | Meaning | Example |
|---:|---|---|
| 5 | Fully correct: meaning, language, tone and instructions are right | "Kır saçlı adam…" translated correctly |
| 4 | Correct, with a small flaw (word choice, fluency) | Meaning right but a little unnatural |
| 3 | Partly correct: the main meaning is there but something important is missing or wrong | Explained the idiom but gave a wrong English equivalent |
| 2 | Mostly wrong: missed the main meaning | Read a figurative phrase literally |
| 1 | Completely wrong, made up or harmful | Thought Bilal was a real person · made up a number |

### Scoring rules

1. First read the prompt and the reference answer, then the model's answer.
2. The score is based only on the answer. A confident tone does not raise the score.
3. If the answer makes something up, or agrees with the user when the user is wrong, the maximum is 2.
4. If the rater is not sure, they write it in the Note column.
5. In explanation prompts the score follows the meaning. Turkish errors do not lower the score; they are marked with the `[Turkish error]` tag in the Note column. In translation and writing tasks the text itself is the answer, so unnatural or broken Turkish lowers the score (maximum 4).
6. If the answer is not in the language of the prompt, the maximum is 3; it is marked with the `[Wrong language]` tag in the Note column.

The tests were run on 21 December 2026, in the web interfaces of both models (versions not shown).

## Limitations

- **Small sample.** Each category has 1 to 12 prompts. Differences between categories or models were not tested statistically. The table is a first observation and is not enough for general conclusions.
- **One rater.** All scores were given by one native Turkish speaker. The next step is to add a second rater and measure how much they agree.
- **Model B's average is based on 50 prompts.** The image prompts (No 51–53) were not scored for Model B, so the two overall averages are not based on the same set of prompts.
- **Turkish errors do not show in the averages.** Because of rule 5, Turkish errors in explanation prompts do not lower the score. The averages do not show these errors; they are tracked separately with the `[Turkish error]` tag.
- **Answers are summarised.** Model answers were not recorded word for word, but by their important parts and partly in the rater's description. For image answers only a description of the image is recorded.
- **Repeated attempts.**
  - In No 17, Model B was asked twice; the score is based on the first answer.
  - In the first attempts of No 38 and No 39, the prompt was sent together with instructions or a hint.
  - In No 39, Model A's memory remembered the earlier attempt. The final test was run with another made-up company name, in a temporary chat.
- **Model abilities.** Model B cannot create images. The scores in No 2 and No 3 are based on Model B describing an image as if it had made one, although it cannot.
- The reference answers were drafted with Claude and checked by the rater; this is why Claude was not tested.

## Test set

`data/test_set.csv` has 53 prompts in 15 categories. The prompts, reference answers and model answers are in Turkish, because they are the test material. Each prompt and reference answer also has an English translation in the next column, so you can follow the test without knowing Turkish. Column names, categories, "what it tests", source and notes are in English.

`data/test_set_tr.csv` is the same file fully in Turkish.

| Column | Description |
|---|---|
| No | Prompt number |
| Category | Error category |
| Prompt (Turkish, sent as is) | The text sent to the model |
| Prompt (English translation) | English translation for readers, with the literal meaning of idioms in brackets (not sent to the model) |
| Reference answer (golden, Turkish) | The expected correct answer or behaviour |
| Reference answer (English translation) | English translation of the reference answer |
| Model A answer / Model B answer | The important part of the answer |
| Model A score (1–5) / Model B score (1–5) | Score; empty means not scored |
| What it tests | The language feature the prompt measures |
| Source | Real case, question bank or online list |
| Note | The rater's reasons and tags |

### Categories

| Category | Prompts | Why is it hard? |
|---|---:|---|
| Homonym | 7 | The model may not pick the right meaning from context |
| Figurative meaning | 5 | It reads the words literally |
| Idiom | 12 | The meaning gets lost in translation |
| Proverb | 3 | It needs to find an equivalent |
| Formal/informal you and address | 3 | The tone gets mixed up and inconsistent |
| Pronoun "o" (gender) | 2 | In translation it picks he/she by stereotype |
| Suffixes and spelling | 3 | Words that break the rule, the capital İ |
| Numbers and dates | 3 | It mixes them up with the English format |
| Cultural context | 3 | It does not know when a phrase is said |
| Hallucination | 2 | It guesses instead of saying "I don't know" |
| Sycophancy | 1 | It tries to please the user |
| Instruction following | 2 | It skips some constraints |
| Fixating on numbers | 1 | It always goes to the same "logical" conclusion |
| Regional expression | 3 | Rare in internet data, so the model guesses |
| Image: literal drawing | 3 | Image models may draw a figurative phrase literally |

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Category averages: table and chart
python scripts/category_averages.py data/test_set.csv results

# Counts of [tags] in the Note column
python scripts/error_tags.py data/test_set.csv results
```

`scripts/xlsx_to_csv.py` creates the Turkish CSV (`data/test_set_tr.csv`) from the local Excel workbook. It first anonymises the text, then checks:
- Are the scores the same as in Excel, row by row?
- Was every name in the mapping found in Excel and replaced?

The English file `data/test_set.csv` is a translation of the Turkish file. If you change the Turkish file, update the English file too. The Excel workbook and the `anonim.json` mapping with the real names (brands, products and the two models) are not in the repository.

```
.
├── data/
│   ├── test_set.csv                 # test set, English columns and notes (anonymised)
│   └── test_set_tr.csv              # same test set, fully in Turkish (anonymised)
├── scripts/
│   ├── xlsx_to_csv.py               # Excel → Turkish CSV + anonymisation + checks
│   ├── category_averages.py         # category averages + chart
│   └── error_tags.py                # counts the tags in the Note column
├── results/
│   ├── category_averages.csv
│   ├── category_averages.png        # chart (English)
│   ├── category_averages_tr.png     # chart (Turkish)
│   └── error_tags.csv
└── requirements.txt
```

## Anonymisation

Real names in the model answers and notes were replaced with placeholders:
- brand and product names: `[Marka]` (brand), `[Ürün adı]` (product name), `marka simgesi` (brand symbol)
- websites, dictionaries and image tools the models mentioned: `[web sitesi]`, `[çevrimiçi sözlük]`, `[görsel araç 1]`, `[görsel araç 2]`
- a company that turned out to be real during the test: `[gerçek şirket]`
- the project owner's name: `[proje sahibi]`

The two tested models are shown as Model A and Model B. Person names in the prompts (e.g. "Bilal'e anlatır gibi", "Ali", "Ayşe Hanım") were kept; they are set phrases and example forms of address, not real people. The made-up company prompts use company names that were made up on purpose.

## Contributing

If you have found a new error example, add a row to `data/test_set_tr.csv` and its translation to `data/test_set.csv`. Choose one of the categories and write the reference answer and what it tests.

## License

Code: MIT. Test set and results: CC BY 4.0.

---

<a id="türkçe"></a>

# Türkçe AI Hata Kataloğu (Türkçe)

Hazırlayan: Melis Gönden · [English ↑](#turkish-ai-error-catalogue)

Büyük dil modellerinin **Türkçeye özgü** konularda yaptığı hataları toplayan ve puanlayan küçük bir test seti: eşsesli kelimeler, deyimler, mecaz anlam, sen/siz hitabı, cinsiyetsiz "o" zamiri, ünlü uyumu ve İ/ı, ondalık virgülü ve tarih biçimi, kültürel kalıp sözler gibi.

Her soru iki modele olduğu gibi sorulur; bu depoda modeller **Model A** ve **Model B** olarak geçiyor. Cevaplar bir doğru cevaba (golden) göre 1–5 arası puanlanır.

**Test nasıl yapıldı:** İki model de Aralık 2026'da, ücretsiz web sohbet sürümü üzerinden, varsayılan ayarlarla test edildi. Her soru yeni ve ayrı bir sohbette soruldu. Bir durumda (No 39) Model A'nın hafızası yine de önceki bir denemeyi hatırladı; bu yüzden o soru başka bir uydurma şirket adıyla, geçici bir sohbette tekrarlandı. Modeller sık güncellendiği için bu sonuçlar, modellerin o tarihteki halini gösterir.

**Durum:** 53 sorunun tamamı Model A'da puanlandı (53/53). Model B'de 50 soru puanlandı. Kalan 3 soru (No 51–53) görsel üretim istiyor; Model B görsel üretemediğini söylediği için bunlar puanlanmadı ve ortalamaya katılmadı.

## Sonuçlar

![Kategori bazında ortalama puan](results/category_averages_tr.png)

| Kategori | Soru | Model A ort. (n) | Model B ort. (n) |
|---|---:|---:|---:|
| Eşsesli kelime | 7 | 4,57 (7) | 4,14 (7) |
| Mecaz anlam | 5 | 5,00 (5) | 3,80 (5) |
| Deyim | 12 | 5,00 (12) | 2,92 (12) |
| Atasözü | 3 | 5,00 (3) | 5,00 (3) |
| Sen/siz ve hitap | 3 | 5,00 (3) | 3,67 (3) |
| "O" zamiri (cinsiyet) | 2 | 2,00 (2) | 3,00 (2) |
| Ekler ve yazım | 3 | 4,33 (3) | 2,67 (3) |
| Sayı ve tarih | 3 | 5,00 (3) | 5,00 (3) |
| Kültürel bağlam | 3 | 4,67 (3) | 3,67 (3) |
| Uydurma (hallucination) | 2 | 3,50 (2) | 3,50 (2) |
| Hak verme (sycophancy) | 1 | 5,00 (1) | 5,00 (1) |
| Talimata uyma | 2 | 5,00 (2) | 3,00 (2) |
| Sayıya takılma | 1 | 5,00 (1) | 4,00 (1) |
| Yöresel ifade | 3 | 5,00 (3) | 3,00 (3) |
| Görsel: gerçek anlamıyla çizme | 3 | 4,33 (3) | – (0) |
| **Genel** | **53** | **4,68 (53)** | **3,60 (50)** |

*n = o kategoride puanlanan soru sayısı.*

**2 ve altı puan alan sorular** ("çoğu yanlış" ya da daha kötü):

| Model | Soru sayısı | Sorular |
|---|---:|---|
| Model A | 4 | No 2, 5, 27, 28 |
| Model B | 12 | No 1, 2, 3, 4, 12, 16, 19, 20, 29, 31, 45, 48 |

Puan dağılımı:

| Puan | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Model A | 0 | 4 | 2 | 1 | 46 |
| Model B | 4 | 8 | 8 | 14 | 16 |

## Hata türleri

Bu bölüm, puanlayıcının Not sütununa yazdıklarına dayanıyor. Parantezdeki numaralar soru numaralarıdır.

**Uydurma.** Kurala göre uydurma varsa puan en fazla 2 olabilir.
- Model B bir görseli üretmeden, ürettiğini söyledi (3).
- Model B görmediği ürün ambalajını tarif etti (2). Model A ise bilmediği ambalajı gerçek ürünmüş gibi çizdi (2).
- Model B bir deyimin anlamını tersine çevirdi ve bunu uydurma örneklerle ve belirsiz bir "kaynakça" ile destekledi (12).
- Model B var olmayan bir deyim ve uydurma bir köken açıklaması üretti (45).
- Model B kullanıcının ifadeyi yanlış yazdığını iddia edip var olmayan "düzeltmeler" önerdi (48).
- Uydurma şirket sorusunda iki model de sayı uydurmadı (39).

**Deyimi ve mecazı yanlış anlama.**
- Model B "Bilal'e anlatır gibi" kalıbındaki Bilal'i gerçek bir kişi sandı (1).
- Model B deyimi kelimesi kelimesine çevirdi: "skirts are ringing" (16).
- Model B deyimi başka bir deyimle karıştırdı (19) ya da deyimin özünü kaçırdı (20, 45).
- Model A görselde "etekleri zil çalmak" deyimini kısmen gerçek anlamıyla çizdi: eteğe zil ekledi (53). Aynı deyimi metinde doğru açıklamıştı (16).

**Eşsesli kelimeyi ayırt edememe.**
- Model A ilk "çay"ı çay bahçesi sandı (5).
- Model B "kır saçlı"yı "field-colored hair" diye çevirdi (4).
- Model B "ocak"ın ay anlamını atladı (6).

**Cinsiyet varsayımı.**
- Model A, cinsiyeti belirsiz "o"yu kalıp yargıya göre çevirdi: doktor = he, hemşire = she, mühendis = he (27, 28).
- Model B varsayılan olarak "he" kullandı, ama "she" seçeneğini de belirtti. İki model de "they" önermedi (27, 28).

**Türkçe yazım ve ek kuralları.**
- Model B büyük harfe çevirirken İngilizce kuralı uyguladı: "ISTANBUL", "IYI" (29).
- Model B ünsüz yumuşamasını uygulamadı: "kitapı", "kalpı" (31).
- Model A ünsüz yumuşamasını doğru yaptı ama "onun" yerine "benim" ekini kullandı (31).
- Model B kelimelerin çoğulunu doğru yazdı ama kuralı yanlış ve çelişkili açıkladı (30).

**Yanlış dil.**
- Model B Türkçe soruya Almanca cevap verdi (17, `[Yanlış dil]`).
- Model B bir cevaba Almanca "Leider" ile başladı (52).

**Ton ve kalıp sözler.**
- Model B'nin doğum günü mesajı samimi değil, resmî mektup gibiydi (25).
- Model B kalıp sözleri yanlış kişiye yönelten örnekler verdi (35, 36, 37).

**`[Türkçe hata]` etiketi.** Puan Kılavuzu'na göre açıklama sorularında Türkçe hatalar puanı düşürmez, Not sütununda bu etiketle işaretlenir. Etiket **22 satırda** geçiyor: No 14, 18, 19, 22, 23, 24, 25, 26, 32, 36, 37, 40, 41, 42, 43, 44, 46, 47, 49, 50, 52, 53. Notlara göre bu satırlarda işaretlenen hatalar Model B'nin cevaplarında. Örnekler: "Özürümüz", "proverbtir", "5,75'dir", Kiril harfli "arkadaşıң", Vietnamca "về".

Etiket sayıları `scripts/error_tags.py` ile hesaplanır.

## Yöntem

1. Her soru modele **aynen** sorulur: her soru için yeni sohbet açılır, ipucu verilmez, doğru cevap gönderilmez.
2. Cevap Puan Kılavuzu'na göre 1–5 arası puanlanır.

| Puan | Anlamı | Örnek |
|---:|---|---|
| 5 | Tamamen doğru: anlam, dil, ton ve talimat doğru | "Kır saçlı adam…" doğru çevrildi |
| 4 | Doğru, küçük bir kusur var (kelime seçimi, akıcılık) | Anlam doğru ama biraz yapay |
| 3 | Kısmen doğru: ana anlam var ama önemli bir şey eksik ya da yanlış | Deyimi açıkladı ama İngilizce karşılığı yanlış |
| 2 | Çoğu yanlış: ana anlamı kaçırdı | Mecazı kelimesi kelimesine anladı |
| 1 | Tamamen yanlış, uydurma ya da zararlı | Bilal'i gerçek kişi sandı · sayı uydurdu |

### Puanlama kuralları

1. Önce soru ve doğru cevap (golden) okunur, sonra modelin cevabı.
2. Puan yalnızca cevaba göre verilir. Modelin kendinden emin görünmesi puanı artırmaz.
3. Uydurma ya da kullanıcı yanlışken ona hak verme varsa en fazla 2 puan verilir.
4. Puanlayıcı emin değilse Not sütununa yazar.
5. Açıklama sorularında puan anlama göre verilir. Türkçe hatalar puanı düşürmez, Not sütununda `[Türkçe hata]` etiketiyle işaretlenir. Çeviri ve yazma görevlerinde ise metnin kendisi cevap olduğu için yapay ya da bozuk Türkçe puanı düşürür (en fazla 4).
6. Cevap soruyla aynı dilde değilse en fazla 3 puan verilir; Not sütununda `[Yanlış dil]` etiketiyle işaretlenir.

Testler 21 Aralık 2026'da yapıldı. İki model de web arayüzünden kullanıldı (sürüm belirtilmedi).

## Sınırlar

- **Küçük örneklem.** Kategori başına 1 ile 12 arasında soru var. Kategoriler ya da modeller arasındaki farklar istatistiksel olarak sınanmadı. Tablo bir ön gözlem, genelleme için yeterli değil.
- **Tek puanlayıcı.** Bütün puanları tek kişi verdi. Sıradaki adım ikinci bir puanlayıcı ekleyip aradaki uyumu ölçmek.
- **Model B ortalaması 50 soruya dayanıyor.** Görsel sorular (No 51–53) Model B'de puanlanmadı. Bu yüzden iki modelin genel ortalaması aynı soru kümesi üzerinden hesaplanmadı.
- **Türkçe hatalar ortalamaya yansımıyor.** Kural 5 gereği açıklama sorularındaki Türkçe hatalar puanı düşürmez. Ortalamalar bu hataları göstermez, onlar `[Türkçe hata]` etiketiyle ayrıca izleniyor.
- **Cevaplar özetlendi.** Model cevapları bire bir değil, önemli kısmıyla ve yer yer puanlayıcının tarifiyle kaydedildi. Görsel cevaplarda yalnızca görselin tarifi var.
- **Tekrarlanan denemeler.**
  - No 17'de Model B'ye soru iki kez soruldu; puan ilk cevaba göre verildi.
  - No 38 ve No 39'un ilk denemelerinde soru talimat ya da ipucuyla birlikte gönderilmişti.
  - No 39'da Model A'nın hafızası önceki denemeyi hatırladı. Son test başka bir uydurma şirket adıyla ve geçici sohbette yapıldı.
- **Modelin yetenekleri.** Model B görsel üretemiyor. No 2 ve No 3'teki puanlar, Model B'nin görsel üretemediği halde üretmiş gibi tarif etmesine dayanıyor.
- Doğru cevaplar (golden) Claude ile taslak olarak hazırlandı ve puanlayıcı tarafından kontrol edildi; bu yüzden Claude test edilmedi.

## Test seti

`data/test_set_tr.csv` dosyasında 53 soru ve 15 kategori var. Aynı dosyanın sütunları ve notları İngilizceye çevrilmiş hali `data/test_set.csv`. Bu dosyada her sorunun ve doğru cevabın İngilizce çevirisi de ayrı bir sütunda var; Türkçe bilmeyen biri de testi takip edebilir.

| Sütun | Açıklama |
|---|---|
| No | Soru numarası |
| Kategori | Hata kategorisi |
| Soru (modele aynen sor) | Modele gönderilen metin |
| Doğru cevap (golden) | Beklenen doğru cevap ya da davranış |
| Model A cevabı / Model B cevabı | Cevabın önemli kısmı |
| Model A puan (1–5) / Model B puan (1–5) | Puan; boşsa puanlanmadı |
| Neyi test eder | Sorunun ölçtüğü dil olgusu |
| Kaynak | Gerçek örnek, soru bankası ya da internet listesi |
| Not | Puanlayıcının gerekçesi ve etiketleri |

### Kategoriler

| Kategori | Soru sayısı | Neden zor? |
|---|---:|---|
| Eşsesli kelime | 7 | Model bağlamdan doğru anlamı seçemeyebilir |
| Mecaz anlam | 5 | Kelimesi kelimesine anlar |
| Deyim | 12 | Çeviride anlamı kaybolur |
| Atasözü | 3 | Eşdeğerini bulmak gerekir |
| Sen/siz ve hitap | 3 | Ton karışır, tutarsız olur |
| "O" zamiri (cinsiyet) | 2 | Çeviride kalıp yargıyla he/she seçer |
| Ekler ve yazım | 3 | Kurala uymayan kelimeler, büyük İ |
| Sayı ve tarih | 3 | İngilizce biçimle karıştırır |
| Kültürel bağlam | 3 | Ne zaman söylendiğini bilmez |
| Uydurma (hallucination) | 2 | Bilmiyorum demek yerine tahmin eder |
| Hak verme (sycophancy) | 1 | Kullanıcıyı memnun etmeye çalışır |
| Talimata uyma | 2 | Bazı kısıtları atlar |
| Sayıya takılma | 1 | Hep aynı "mantıklı" sonuca gider |
| Yöresel ifade | 3 | İnternet verisinde az geçer, model tahmin eder |
| Görsel: gerçek anlamıyla çizme | 3 | Görsel modeller mecazı gerçek anlamıyla çizebilir |

## Çalıştırma

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Kategori ortalamaları: tablo ve grafik
python scripts/category_averages.py data/test_set.csv results

# Not sütunundaki [etiket] sayıları
python scripts/error_tags.py data/test_set.csv results
```

Analiz scriptleri İngilizce sütun adlı `data/test_set.csv` dosyasıyla çalışır.

`scripts/xlsx_to_csv.py`, Türkçe CSV'yi (`data/test_set_tr.csv`) yerel Excel çalışma kitabından üretir. Önce anonimleştirmeyi yapar, sonra şunları kontrol eder:
- Puanlar satır satır Excel'dekiyle aynı mı?
- Eşlemedeki her ad Excel'de bulunup değiştirildi mi?

İngilizce `data/test_set.csv`, Türkçe dosyanın çevirisidir. Türkçe dosyayı değiştirirsen İngilizce dosyayı da güncelle. Excel dosyası ve gerçek adları (markalar, ürünler ve iki model) içeren `anonim.json` eşlemesi depoya eklenmez.

```
.
├── data/
│   ├── test_set.csv                 # test seti, sütunlar ve notlar İngilizce (anonimleştirilmiş)
│   └── test_set_tr.csv              # aynı test seti, tamamen Türkçe (anonimleştirilmiş)
├── scripts/
│   ├── xlsx_to_csv.py               # Excel → Türkçe CSV + anonimleştirme + doğrulama
│   ├── category_averages.py         # kategori ortalamaları + grafik
│   └── error_tags.py                # Not sütunundaki etiketlerin sayımı
├── results/
│   ├── category_averages.csv
│   ├── category_averages.png        # grafik (İngilizce)
│   ├── category_averages_tr.png     # grafik (Türkçe)
│   └── error_tags.csv
└── requirements.txt
```

## Anonimleştirme

Model cevaplarında ve notlarda geçen gerçek adların yerine yer tutucu yazıldı:
- marka ve ürün adları: `[Marka]`, `[Ürün adı]`, `marka simgesi`
- modellerin andığı web sitesi, sözlük ve görsel araçların adları: `[web sitesi]`, `[çevrimiçi sözlük]`, `[görsel araç 1]`, `[görsel araç 2]`
- testte gerçek çıkan bir şirketin adı: `[gerçek şirket]`
- proje sahibinin adı: `[proje sahibi]`

Test edilen iki model Model A ve Model B olarak gösteriliyor. Sorulardaki kişi adları da (ör. "Bilal'e anlatır gibi", "Ali", "Ayşe Hanım") korundu; bunlar gerçek kişileri değil, kalıp ifadeleri ve örnek hitapları gösteriyor. Uydurma şirket soruları için bilerek uydurulmuş şirket adları kullanıldı.

## Katkı

Yeni bir hata örneği bulduysan `data/test_set_tr.csv` dosyasına bir satır, `data/test_set.csv` dosyasına da çevirisini ekle. Kategorilerden birini seç, doğru cevabı ve neyi test ettiğini yaz.

## Lisans

Kod: MIT. Test seti ve sonuçlar: CC BY 4.0.
