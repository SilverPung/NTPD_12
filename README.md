# NTPD lab 12



## Zadanie 1: Przygotowanie środowiska

Stworzyłem docker-compose, który uruchamia kontenery wraz ze skryptem do dodawania danych, oraz dodałem admina do Metabase
![img.png](images/img.png)
![img_1.png](images/img_1.png)

## Zadanie 2: Załadowanie danych do bazy analitycznej

Załadowałem dane do bazy i potwierdziłem, że są widoczne w Metabase

![img_2.png](images/img_2.png)




## Zadanie 3: Pierwsze pytania (questions) i wykresy
stworzyłem 3 różne zapytania
pierwsze zapytanie sql, gdzie wynikiem jest tabela z danymi, tabela dlatego, że jest tam sporo kolumn i wykresy nie były czytelne
![img_3.png](images/img_3.png)

Drugie zapytanie to wykres słupkowy, który pokazuje sumę z zamówień agregowaną po kategorii, wykres słupkowy dlatego, że chcemy widzieć zależność między kategoriami
![img_6.png](images/img_6.png)

Trzecie zapytanie to też wykres słupkowy który pokazuje ilość rekordów agregowaną po statusie transakcji, wykres słupkowy z tego same powodu co wyżej
![img_5.png](images/img_5.png)


## Zadanie 4: Budowa dashboardu
Stoworzyłem dashboard, który zawiera wszystkie 3 pytania, dodałem jeszcze 4, oraz dodałem filtr po dacie, który działa na wszystkie wykresy

![img_7.png](images/img_7.png)

![img_8.png](images/img_8.png)

## Zadanie 5: Wskaźniki, analiza i udostępnianie wyników


można eksportować dane w postaci m.in. .csv
![img_9.png](images/img_9.png)


Po dashboardzie w zadaniu 4 da się zdefiniować, że najwięcje przychodzu generuje kategoria "Electronics", a najmniej "Books".

Definicje wskaźników biznesowych (KPI):

- Total Revenue (Całkowity Przychód): Suma wartości (amount) wszystkich transakcji, których status to paid.

- AOV (Average Order Value - Średnia wartość koszyka): Średnia matematyczna wartości (amount) opłaconych transakcji w danym okresie czasu.

Dashboard z KPI:
![img_10.png](images/img_10.png)

Słowniczek różnic (Teoria):

-Przetwarzanie danych a BI: Przetwarzanie danych (Data Engineering / ETL/ELT) skupia się na pobraniu, 
oczyszczeniu, transformacji i załadowaniu danych do hurtowni (np. skrypt Python ładujący .csv do bazy).
Warstwa Business Intelligence (Metabase) to narzędzia "na wierzchu" tej hurtowni, służące do wizualizacji, 
eksploracji i wyciągania wniosków biznesowych, z reguły bez ingerencji w surowy schemat danych.

-Dashboard a raport statyczny: Dashboard jest interaktywny i połączony z bazą danych na żywo (lub z niewielkim opóźnieniem), 
co pozwala na samodzielne drążenie danych (drill-down) i filtrowanie przez użytkownika w czasie rzeczywistym. 
Raport statyczny (np. PDF lub wydruk) przedstawia nieedytowalny obraz danych z dokładnego momentu jego wygenerowania (snapshot).

-Zapytanie ad-hoc a zdefiniowany wskaźnik (KPI): Zapytanie ad-hoc powstaje na poczekaniu, by odpowiedzieć na jednorazowy, 
specyficzny problem biznesowy (np. "ile zwrotów mieliśmy we wtorek rano z powodu awarii płatności?"). 
Zdefiniowany wskaźnik (KPI) to trwała, oficjalnie zatwierdzona metryka (np. "Miesięczny przychód netto"), 
z reguły przypięta na stałe do głównych dashboardów.


(Metabase vs Apache Superset):
Metabase wyróżnia się niezwykle przystępnym interfejsem graficznym, 
świetnie nadając się dla organizacji, gdzie dostęp do danych mają 
nietechniczni pracownicy biznesowi (marketing, sprzedaż). 
Pozwala na eksplorację danych bez znajomości języka SQL. 
Z kolei Apache Superset jest rozwiązaniem potężniejszym, skierowanym do zaawansowanych analityków danych i inżynierów. 
Superset znacznie lepiej radzi sobie z integracją nowatorskich i klastrowych baz danych (np. Druid, ClickHouse, Apache Pinot), 
oferując bogatszą bibliotekę skomplikowanych wizualizacji, jednak odbywa się to kosztem wyższego progu wejścia 
(wymagana głęboka znajomość SQL i zapytań analitycznych). W środowiskach opartych o chmurę i ogromne zbiory danych (Big Data), 
Superset zapewnia wyższą elastyczność, podczas gdy dla szybkich analiz relacyjnych i samoobsługi (Self-Service BI), 
Metabase jest wygodniejszym rozwiązaniem.
