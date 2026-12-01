# Ergebnisse und Bewertung

Die drei historischen Textnotebooks dokumentieren vier K-Means-Läufe mit je 2.433 E-Mails. Die Rohmail-Vorverarbeitung ist ein eigenes Experiment mit zehn Zeilen. Alle bewerteten Modelle wurden auf zwei PCA-Komponenten trainiert und anhand derselben Punkte bewertet. Die Originaldaten bleiben privat. Die veröffentlichten Notebooks lassen sich mit synthetischen Beispielen ausführen und erzeugen dafür eigene Resultate.

Die Originalnotebooks erwarten jeweils eine `emails.csv`, die unter diesem Namen im Archiv fehlt. Die Textnotebooks erwarten die Spalte `text`, der Rohmail-Prototyp benötigt `file` und `message`. Die zwei vorhandenen historischen CSV-Dateien enthalten ein Textfeld. Die genaue Zuordnung zwischen diesen Dateien und den in den Notebooks eingelesenen Eingaben ist anhand des Archivs nicht vollständig belegbar.

## Vergleich der historischen Läufe

| Variante | E-Mails | TF-IDF-Merkmale für PCA | `k` | Clustergrößen nach ursprünglicher ID | Silhouette |
|---|---:|---:|---:|---|---:|
| [TF-IDF bis 5.000 Merkmale](../notebooks/01-tfidf-5000.ipynb) | 2.433 | 5.000 | 2 | 0 = 1.308, 1 = 1.125 | 0,4310004562 |
| [TF-IDF bis 5.000 Merkmale](../notebooks/01-tfidf-5000.ipynb) | 2.433 | 5.000 | 5 | 0 = 462, 1 = 74, 2 = 884, 3 = 73, 4 = 940 | 0,4606577176 |
| [TF-IDF ohne Merkmalsobergrenze](../notebooks/02-tfidf-all.ipynb) | 2.433 | 27.181 | 2 | 0 = 2.359, 1 = 74 | 0,7751051771 |
| [TF-IDF ohne Merkmalsobergrenze mit Porter-Stemming](../notebooks/03-tfidf-stemming.ipynb) | 2.433 | 20.883 | 2 | 0 = 1.090, 1 = 1.343 | 0,4235971496 |
| [Rohmail-Vorverarbeitung und TF-IDF bis 5.000 Merkmale](../notebooks/04-raw-email-preprocessing.ipynb) | 10 | 245 | 3 | Grafik mit drei Gruppen und Zentren | Keine Berechnung im Original |

Die Silhouetten stehen in den gespeicherten Notebook-Ausgaben. Die fünf Clustergrößen ergeben sich aus den Zeilensummen der gespeicherten Kreuztabelle. Im freien Text des ersten Notebooks steht für fünf Cluster ungefähr 0,457. Die ausgeführte Zelle zeigt 0,46065771762315566.

- **5.000 Merkmale, zwei Cluster.** Die Gruppen umfassen 53,8 % und 46,2 % der Nachrichten. Der Silhouettenwert spricht für eine mäßige Trennung im PCA-Raum. Die historische Notiz bezeichnete nach manueller Sichtung Cluster 0 als Spam und Cluster 1 als Ham (erwünschte E-Mail). Die ausgegebene Auswahl von 14 Zeilen enthält sechs Zuordnungen zu 0 und acht zu 1. Die Auswahl hat keine mitgelieferten Referenzlabels und erlaubt keine Schätzung der Trefferquote.
- **5.000 Merkmale, fünf Cluster.** Im gleichen Merkmals- und PCA-Raum steigt die Silhouette um etwa 0,030. Vier Gruppen gehen vollständig oder fast vollständig aus jeweils einer früheren Gruppe hervor, während die größte Gruppe Nachrichten aus beiden enthält. Die Größen reichen von 73 bis 940. Die Kreuztabelle zeigt die Überlappung im Detail. Für eine fachliche Einordnung der fünf Gruppen fehlen Referenzlabels.
- **Alle Merkmale ohne Stemming, zwei Cluster.** Die Silhouette ist mit 0,775 der höchste gespeicherte Wert. Zugleich umfasst Cluster 0 rund 97,0 % der Nachrichten und Cluster 1 rund 3,0 %. Das ursprüngliche Notebook bewertete diese Lösung für das Vorhaben wegen der starken Schieflage als ungeeignet. Zwei separat abgefragte Zeilen lagen beide in Cluster 0. Das hohe Maß belegt eine geometrische Trennung im Modellraum. Für die Verteilung von Spam und Ham fehlen Referenzlabels.
- **Alle Merkmale mit Stemming, zwei Cluster.** Die Gruppen sind mit 44,8 % und 55,2 % ähnlich groß. Der Silhouettenwert liegt etwa 0,007 unter dem Wert der begrenzten Zweicluster-Variante. Für dieselben 14 ausgewählten Positionen wie im ersten Notebook wurden acht Zuordnungen zu 0 und sechs zu 1 gespeichert. Eine Randabfrage nach Position 2.433 war leer. Cluster-IDs können zwischen Läufen vertauschen. Aus den abweichenden Gruppengrößen und IDs lässt sich keine Verbesserung der Spam-Erkennung ableiten.
- **Rohmail-Vorverarbeitung, drei Cluster.** Das historische Notebook liest die ersten zehn Zeilen einer CSV mit den Spalten `file` und `message`. Aus den geparsten und bereinigten Klartextteilen entstanden 245 TF-IDF-Merkmale. Elbow-Kurve, Streudiagramm und Merkmalsdiagramme dokumentieren den Versuch. Im Streudiagramm sind neun farbige Markierungen für zehn Eingabezeilen unterscheidbar. Überlagerungen verhindern eine belastbare Zählung je Gruppe. Die kleine Teilmenge liefert einen Funktionsnachweis für diesen Versuch mit Rohmails.

## Zwei gegen fünf Cluster

Der Vergleich im ersten Notebook verbindet zwei Labeltabellen über den Zeilenindex. Die beiden historischen CSV-Dateien, die das ursprüngliche Notebook dazu erneut einliest, fehlen im Eingabearchiv. Die gespeicherten Zellenausgaben belegen die aggregierte Kreuztabelle. Die Veröffentlichungskopie erstellt ihre eigenen Labeltabellen aus den beiden Zuordnungen, die im selben Durchlauf berechnet werden.

| Cluster bei `k=5` | Aus Cluster 0 bei `k=2` | Aus Cluster 1 bei `k=2` | Gesamt |
|---:|---:|---:|---:|
| 0 | 0 | 462 | 462 |
| 1 | 74 | 0 | 74 |
| 2 | 884 | 0 | 884 |
| 3 | 69 | 4 | 73 |
| 4 | 281 | 659 | 940 |
| Gesamt | 1.308 | 1.125 | 2.433 |

Der separate Notebook-Test zur Tabellierung verwendet fünf fiktive Zeilen. Für die dort auftretenden Fünfer-IDs 0 und 2 entstehen die Zählpaare 2/1 und 1/1 sowie die Spaltensummen 3/2. Das Beispiel prüft, wie der Code Überschneidungen zählt.

## Untersuchte Merkmalsfilter

In den beiden Varianten ohne Merkmalsobergrenze zählt `nunique()` je Spalte die unterschiedlichen TF-IDF-Werte. Die explorative Regel entfernt Spalten mit weniger als 100 unterschiedlichen Werten. Sie zählt damit unterschiedliche Gewichtungen, während eine Dokumenthäufigkeit die Zahl der Texte mit einem Wort erfassen würde. In beiden Notebooks erhält PCA weiterhin die vollständige TF-IDF-Matrix. Die Filterung hat daher keine eigene Clusterbewertung.

| Variante | Vor dem Filter | Entfernt | Verbleibend | Für PCA verwendet |
|---|---:|---:|---:|---:|
| Alle Merkmale ohne Stemming | 27.181 | 26.649 | 532 | 27.181 |
| Alle Merkmale mit Stemming | 20.883 | 20.259 | 624 | 20.883 |

Das Stemming reduziert den Umfang des ungefilterten Vokabulars von 27.181 auf 20.883 Merkmale. Die Notebooks berechnen für die Interpretation je Cluster das durchschnittliche TF-IDF-Gewicht jedes Merkmals, sortieren die Werte absteigend und ermitteln bis zu 20 führende Merkmale. Die einzelnen Balkendiagramme zeigen bis zu 15 davon. Die Wortwolken geben häufig vorkommende Wörter aus den jeweiligen Eingabetexten wieder. Historische Wortlisten, Wortwolken und Stichprobenansichten bleiben privat, da sich daraus Inhalte und Identifikatoren der Nachrichten ablesen lassen.

## Historischer CSV-Export mit HDBSCAN-Dateinamen

Der Dateiname `classified_emails_hdbscan.csv` weist auf HDBSCAN hin. Der Export enthält für 2.433 Einträge 2.254-mal Label 0 (92,6 %) und 179-mal Label 1 (7,4 %) im Feld `predicted_label`. Ein Rauschlabel `-1` kommt in der Datei nicht vor. Die Spalte `text` stimmt zeilenweise und in derselben Reihenfolge mit `readed_emails.csv` überein. Unter den 2.433 Zeilen finden sich 2.414 unterschiedliche Textwerte.

Die Verteilung dokumentiert ausschließlich den Inhalt des Exports. Der Projektstand liefert dazu weder einen HDBSCAN-Aufruf noch Parameter, eine Silhouette, Referenzlabels oder einen Trainingsablauf. Aus dem Fehlen von `-1` kann keine Aussage über den Umgang einer historischen Berechnung mit Rauschpunkten abgeleitet werden. Die Exportlabels sind keine gesicherten Spam- oder Ham-Klassen.

## Bewertungsmaße und historische Grafiken

Die **Silhouette** vergleicht pro Punkt die mittlere Distanz zum eigenen Cluster mit der kleinsten mittleren Distanz zu einem anderen Cluster. Werte nahe 1 sprechen für kompakte, getrennte Gruppen. Werte nahe 0 weisen auf Grenzbereiche hin. Negative Werte können auf eine ungünstige Zuordnung hindeuten. Der veröffentlichte Vergleich bezieht sich auf den durchschnittlichen Wert über alle ausgewerteten Punkte und auf den jeweiligen zweidimensionalen PCA-Raum. Änderungen der Merkmale verändern auch diesen Raum. Eine höhere Silhouette belegt daher weder eine bessere Trennung im ursprünglichen TF-IDF-Raum noch eine bessere Spam-Erkennung.

Die **Elbow-Kurven** zeigen für `k=1` bis `k=6` die K-Means-Inertia, also die Summe der quadrierten Distanzen der Punkte zu ihren zugewiesenen Zentren. Die Originalnotebooks verwenden dafür das negative Vorzeichen von `KMeans.score()`. Die Inertia sinkt gewöhnlich mit größerem `k`. Ein deutliches Abflachen dient als Orientierung für die Wahl von `k`. Die historischen Kurven sind als Grafiken gespeichert, ohne die exakten Zahlenreihen der Elbow-Punkte. Die ursprüngliche Ausarbeitung nennt `k=5` für das E-Mail-Experiment. Das erste Notebook führt diesen Lauf neben `k=2` tatsächlich aus. Die in der Ausarbeitung abgebildete Silhouette von 0,765 gehört zu einer Iris-Beispielgrafik. Auch die Beispiele zu Gap Statistic und Iris-Elbow sind methodische Illustrationen.

Die Streudiagramme zeigen PCA-Koordinaten, die ursprünglichen K-Means-Zuordnungen und Clusterzentren. Die Abbildungen enthalten keine E-Mail-Texte, Adressen oder Zeilenkennungen.

![Historische Elbow-Kurve mit bis zu 5.000 TF-IDF-Merkmalen](figures/tfidf-5000-elbow.png)

| Bis 5.000 Merkmale, `k=2` | Bis 5.000 Merkmale, `k=5` |
|---|---|
| ![Historische PCA-Projektion mit zwei Clustern und Zentren](figures/tfidf-5000-k2.png) | ![Historische PCA-Projektion mit fünf Clustern und Zentren](figures/tfidf-5000-k5.png) |

| Variante | Elbow-Kurve | PCA-Streudiagramm |
|---|---|---|
| Alle Merkmale | [Elbow-Kurve](figures/tfidf-all-elbow.png) | [Zwei Cluster](figures/tfidf-all-k2.png) |
| Alle Merkmale mit Stemming | [Elbow-Kurve](figures/tfidf-stemming-elbow.png) | [Zwei Cluster](figures/tfidf-stemming-k2.png) |
| Rohmail-Vorverarbeitung | [Elbow-Kurve](figures/preprocessing-elbow.png) | [Drei Cluster](figures/preprocessing-k3.png) |

## Laufzeiten und Aussagegrenzen

Die folgenden Einzelmessungen in Millisekunden stammen aus den gespeicherten `%time`-Ausgaben. Gemessen wurden der TF-IDF-Aufruf `fit_transform` und der jeweilige K-Means-Aufruf `fit`. Beim Stemming und bei der Rohmail-Vorverarbeitung liegen die vorbereitenden Schritte vor dem gemessenen TF-IDF-Aufruf. Die Ausgaben geben keine standardisierte Vergleichsmessung über wiederholte Läufe her.

| Variante | TF-IDF, verstrichene Zeit (ms) | K-Means, verstrichene Zeit (ms) |
|---|---:|---|
| Bis 5.000 Merkmale | 721 | 20 bei `k=2`, 45 bei `k=5` |
| Alle Merkmale | 698 | 18,6 bei `k=2` |
| Alle Merkmale mit Stemming | 744 | 32 bei `k=2` |
| Rohmail-Vorverarbeitung | 8,84 | 42 bei `k=3` |

Die Originalnotebooks setzen für K-Means `max_iter=600`. Sie geben für die Hauptläufe `algorithm="auto"` an und lassen die Initialisierung ohne festen Seed. Die historische Ausführung des Rohmail-Notebooks protokolliert Warnungen zum Wechsel des `n_init`-Standardwerts von 10 zu `"auto"` und zur Ablösung des Algorithmuswerts `"auto"` durch Lloyd. Die Auswahl- und Initialisierungsparameter der Veröffentlichung stehen in den publizierten Notebooks. Ohne den privaten Datenstand und die ursprüngliche Umgebung sind die historischen Zahlen als dokumentierte Beobachtungen zu lesen.

Accuracy, Precision, Recall oder F1 wurden nicht ausgewiesen. Für diese Maße bräuchte es dokumentierte Referenzlabels und eine nachvollziehbare Zuordnung der Cluster-IDs zu fachlichen Kategorien. Ein getrennt ausgewerteter, freigegebener Referenzdatensatz könnte prüfen, ob die beobachteten Gruppen in der Praxis Spam und erwünschte Nachrichten trennen. Die dichte TF-IDF-Matrix begrenzt zudem die Datengröße, die sich mit den vorhandenen Notebooks verarbeiten lässt.

## Belegstellen im Ausgangsarchiv

Die Zellnummern zählen alle Zellen der ursprünglichen Notebooks ab 1. Sie beziehen sich auf die privaten Ausgangsdateien. In den öffentlichen Notebooks sind Zellen neu gegliedert und alte Ausgaben entfernt.

| Ausgangsdatei | Belegstellen |
|---|---|
| `1- Email_Spam (5000 Features).ipynb` | Zellen 3, 6 und 7 (Umfang, TF-IDF und Elbow), 10–11 und 17 (K-Means, Silhouette und Zählung für `k=2`), 19–21 (manuelle Notiz und Auswahl), 24–28 und 37–39 (Merkmale), 30–32 (Lauf für `k=5` und Freitext), 42–47 (historische Kreuztabelle), 51–53 (Test mit fünf Zeilen) |
| `2- Email_Spam - (ALL Features).ipynb` | Zellen 6–7 (TF-IDF), 9–19 (Filter), 22–24 und 28–29 (Elbow, Modell, Silhouette, Clustergrößen und Einordnung), 30–34 (Merkmalsanalyse und Abfragen) |
| `3- Email_Spam (All Features and stemming) .ipynb` | Zelle 5 (Stemming und TF-IDF), 9–18 (Filter), 21–23 und 27–30 (Elbow, Modell, Silhouette, Größen und Abfragen), 31–33 (Merkmalsanalyse) |
| `data preprocessing.ipynb` | Zellen 3–10 (CSV, Parsing und Reinigung), 12–14 (TF-IDF, Elbow und Modell), 15–20 (Merkmalsanalyse und Exporte) |
| `readed_emails.csv` und `classified_emails_hdbscan.csv` | Aggregate über beide Dateien und zeilenweiser Vergleich des Textfeldes |
| Ursprüngliche Word-Ausarbeitung | Abschnitte zur Gap Statistic, zum Silhouettenkoeffizienten, zur Elbow-Methode und zur Bewertung von K-Means |
