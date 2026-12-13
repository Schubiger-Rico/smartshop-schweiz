
## SEBU SmarterEinkaufsBerater – Entscheide und Übergabe

**Stand:** 17. November 2026. Diese Zusammenfassung enthält alle Entscheide aus dem Chat nach dem Übergabedokument Block 9–16. Sie ergänzt dieses Dokument und ersetzt es dort, wo es widerspricht.

**Lesehinweis:** **[Entschieden]** hast du ausdrücklich bestätigt. **[Vorschlag]** stammt von mir und ist noch nicht bestätigt. **[Dok.]** steht so in deinen früheren Dokumenten.


## 1. Projekt und Grundregeln

- Titel: **SEBU SmarterEinkaufsBerater**. SEBU ist grösser, in hellem Grün mit dunkelgrünem Rand. [Entschieden]
- Die früheren Dokumente nennen „Der smarte Einkaufsbegleiter“ als Untertitel. Das widerspricht dem neuen Titel und muss in den Dokumenten angepasst werden. [Offen]
- Eine einzige Datei <code>index.html</code> auf GitHub Pages (https://schubiger-rico.github.io/smartshop-schweiz/), Mobile First, localStorage. [Dok.]
- Philosophie: Alles kann, nichts muss. SmartShop hilft, SmartShop entscheidet nicht. Nichts ist aufdringlich. Jede Automatik ist transparent, erklärbar und abschaltbar. [Dok.]
- Die App soll möglichst smart sein und aus allem lernen, was sie darf. [Entschieden]
- Schriften: Atkinson Hyperlegible für Texte (gut lesbar), Quicksand für Titel. [Entschieden]
- Schriftgrösse: Standard 18 px, einstellbar 10–40 px. rowHeight = fontSize × 1.67. [Dok.]
- Alle Knöpfe sind quadratisch, Breite gleich Höhe. [Entschieden]
- Rechtschreibung: Schweizer Schreibweise mit „ss“, nie „ß“. [Entschieden]
- Nummerierung: Block 9 enthält **Kapitel 1 Kategorien & Smart-Sortierung** und **Kapitel 2 Filialerkennung**. Block 10–16 behalten die SEBU-Nummerierung (10 Einführung, 11 Aktionen & Preise, 12 Privat/Geschäft/Verein/Events, 13 Stammartikel, 14 Ideen, 15 Smart-Aktionen, 16 Premium-KI). [Entschieden]
- Menü: Einkaufsliste, Favoriten, Aktionen, Ideen, Einstellungen, neu am Ende **Ratgeber**. Die Zusatzpunkte Anlässe, Stammartikel, Premium-KI und Test & Feedback sind in der App gebaut, ihre endgültige Stellung im Menü ist nicht geklärt. [Offen]

## 2. Block 2 – Produktzeile und Eingabe

- Nur der Produktname ist nötig. Menge und Einheit sind optional. [Dok.]
- Produkt bekommt die Restbreite. Menge: drei Ziffern breit, Startwert 0. Einheit: so breit wie das längste Wort der Auswahl. [Entschieden]
- Haken ganz rechts. Der Löschknopf entfällt. Löschen durch **Wischen nach links**. [Entschieden]
- Einheiten: Stk., kg, g, ml, lt, dazu Freitext. Selbst geschriebene Einheiten bietet die App danach in der Liste an. „Pack“ entfällt. [Entschieden]
- Eingabezeile: Beim Tippen erscheint links das erkannte Kategorie-Symbol, ein Tipp darauf ändert die Kategorie. Neben ＋ gibt es einen Kamera-Knopf zum Ratgeber. [Entschieden]
- Rechtschreibhilfe: Beim Tippen schlägt die App Produkte vor, aus Verlauf, Favoriten und einer eingebauten Liste häufiger Produkte mit Schweizer Begriffen (zum Beispiel Poulet, Rüebli, Nüsslisalat). Tippfehler wie „Milsch“ werden zu „Milch“ vorgeschlagen. [Entschieden]
- Mundart: Die App lernt Mundartwörter. Die Liste zeigt das Wort so, wie du es schreibst (zum Beispiel „Rüebli“), intern verknüpft sie es mit dem Standardprodukt („Karotten“) für Kategorie, Aktionssuche und Preisvergleich. [Entschieden]

## 3. Block 4, 5, 6, 7 – Listen und Einstellungen

- **Letzte Produkte:** unter der Einkaufsliste. Anzeige 10/20/50/100/Alle (Standard 20), Sortierung neueste oder älteste zuerst, Auswahl direkt bei der Überschrift. [Entschieden]
- **Favoriten:** automatisch ab 3, 5 oder 10 Käufen oder aus. Standard 5. Manuell gesetzte Favoriten bleiben immer. Letzte Menge wird übernommen. [Entschieden]
- **Verlauf:** bleibt auf der Seite Favoriten. Ein Tipp öffnet einen Eintrag zum Bearbeiten, Wischen nach links löscht, „Alles leeren“ fragt einmal nach. Felder: Produkt, Menge, Einheit, Datum, Laden, Aktion, Preis, Kategorie. [Entschieden]
- **Einstellungen:** Schriftgrösse, Dark Mode, Akzentfarben, benutzerdefinierte Farben, Zurücksetzen. [Dok.] Heute löscht „Zurücksetzen“ in der App alle Daten, das Dokument meint die Einstellungen. [Offen]
- **Mehrsprachigkeit** für Deutsch, Französisch, Italienisch und Englisch ist vorzubereiten. Noch nicht besprochen, in der App fehlt sie. [Dok.]

## 4. Block 8 – GPS

- Modi: Aus, Nachfragen, Automatisch. [Dok.]
- Radius: vier feste Werte **25, 50, 100, 250 m**, ohne Regler. Standard **25 m**. In Gebäuden ist GPS oft ungenau, bei 25 m erkennt die App deshalb manchmal keinen Laden. Dann den Laden von Hand wählen oder den Radius erhöhen. [Entschieden]
- Die App merkt sich die bevorzugte Filiale. [Dok.]
- Komfortfunktionen: Vibration und Liste öffnen. „Lautlos“ kann eine Web-App nicht schalten. [Dok., technisch begrenzt]

## 5. Block 9 Kapitel 1 – Kategorien & Smart-Sortierung

**Kategorien**

- Grosse Auswahl an Standard-Hauptkategorien mit Unterkategorien, dazu eigene Haupt- und Unterkategorien. [Entschieden]
- **Zwei Ebenen**: Hauptkategorie und Unterkategorie (zum Beispiel Milch & Eier → Joghurt). [Entschieden]
- Jedes Produkt hat **genau eine Kategorie** mit optionaler Unterkategorie. [Entschieden]
- Standard-Kategorien lassen sich umbenennen und ausblenden, aber nicht löschen. Ausgeblendete lassen sich wieder einblenden. Löschen geht nur bei eigenen. [Entschieden]
- Beim Löschen einer eigenen Kategorie fragt die App, in welche Kategorie die Produkte verschoben werden. [Entschieden]
- Datenmodell: <code>{id, name, parentId, icon, color, sortOrder, custom}</code>. [Dok.]
**Symbol**

- Emoji. Die Karte zeigt das Symbol der Unterkategorie, ohne Unterkategorie das der Hauptkategorie. [Entschieden]
- Design wie die Knöpfe: abgerundetes Quadrat (Breite gleich Höhe), **hellgrüner Hintergrund**, dunkelgrüner Rand, Radius 20 %, Rahmen 8 % (1–3 px), Symbol zentriert, keine Schatten, keine Animation. Der hellgrüne Hintergrund ersetzt den „transparenten Hintergrund“ der Spezifikation. [Entschieden]
- Eigene Kategorien: Symbol aus einem grossen Raster nach Themen (Essen, Getränke, Haushalt, Tiere, Sonstiges) mit Suchfeld. [Entschieden]
- Die Einkaufsliste bleibt **flach**, jedes Produkt hat links sein Symbol. [Entschieden]
**Erkennung und Ändern**

- Die App erkennt die Kategorie automatisch aus dem Produktnamen. [Entschieden]
- Ändern per Tipp aufs Symbol und im Bearbeiten-Dialog. [Entschieden]
- Bei unbekanntem Produktnamen fragt die App dezent nach der Kategorie und lernt daraus. Die Frage lässt sich überspringen, dann bleibt das Produkt ohne Kategorie. [Entschieden]
- Die Reihenfolge der Kategorien änderst du in einer eigenen Ansicht unter Einstellungen per Drag & Drop. [Entschieden]
**Smart-Sortierung**

- Grundeinstellung: deine manuelle Reihenfolge. [Entschieden]
- Erkennt die App den Laden, übernimmt sie sofort die gelernte Reihenfolge dieses Ladens. Sie lernt pro Laden aus der Abhakreihenfolge und verbessert sie mit jedem Einkauf. Ziel: kürzester Weg durch den Laden. [Entschieden]
- Gelernt wird nur beim Einkaufen: bei erkanntem Laden startet der Einkauf automatisch, sonst startest du ihn mit „Einkauf starten“ von Hand. Beides lässt sich abschalten. [Entschieden]
- Es gibt keine Ladenpläne als Datenquelle. Beim ersten Besuch gilt die manuelle Reihenfolge. [Hinweis]
**Smart-Lernen**

- Lernt aus Kategoriekorrekturen, Verlauf, Favoriten, Laden und Abhakreihenfolge. [Dok.]
- Eigene Seite „Smart-Lernen“ in den Einstellungen: zeigt das Gelernte (Produkt → Kategorie, Reihenfolge pro Laden), erlaubt Löschen einzelner Einträge, Abschalten und Zurücksetzen. Bei einer automatischen Kategorie erklärt die App kurz, warum. [Entschieden]

## 6. Block 9 Kapitel 2 – Filialerkennung

- Inhalt wie im Übergabedokument Block 9–16: Ketten erkennen (Migros, Coop, Lidl, Aldi, Denner, Spar, Volg), Filialverwaltung, eigene Läden, Komfortfunktionen. [Dok.]
- Heute über OpenStreetMap (Overpass). Das braucht Internet.

## 7. Offline-Betrieb im Laden

- Abhaken, Lernen und alle Daten funktionieren ohne Netz, sie liegen auf dem Handy. [Hinweis]
- Die App braucht eine **Offline-Funktion** (wie eine installierte App auf dem Startbildschirm), damit sie ohne Empfang öffnet. Die Schrift fällt sonst auf eine Standardschrift zurück. Noch nicht gebaut. [Vorschlag]
- Bereits gefundene Läden werden zwischengespeichert, der Laden lässt sich von Hand wählen. [Vorschlag]

## 8. Block 10 – Einführung

- Erststart in dieser Reihenfolge: 1) Name abfragen, nur wenn man möchte, sonst weiter. Der Name wird für persönliche Texte verwendet. 2) Textgrösse mit Live-Auswahl. 3) Geführte App-Erklärung, schön der Reihe nach, nur wenn man möchte. 4) Führung durch die Einstellungen mit Erklärung, nur wenn man möchte. [Entschieden]
- Der Name ist freiwillig, überspringbar, änderbar und löschbar. [Dok.]
- Die Tour soll so ausführlich werden, dass man genau weiss, wie die App funktioniert. Kategorien (Erkennung, Ändern, eigene, Reihenfolge, Smart-Sortierung) und alle weiteren Funktionen gehören hinein. Heute hat sie 5 statt etwa 24 Schritte und die Einstellungs-Führung 7. [Entschieden]
- Die weiteren Regeln der Tour stehen im Übergabedokument Block 9–16 (Schrittzähler, Abdunkeln, Aktionen wirklich ausführen, humorvolle Reaktionen, Abschlusstitel nicht speichern). [Dok.]

## 9. Block 11 – Aktionen

**Aktionsknopf 🔥**

- Ist die Aktionssuche **aus**, ist das 🔥 leicht transparent. Ist sie **an**, ist es voll sichtbar mit den Farben Rot, Gelb, Grün oder Grün/Gelb. [Entschieden, so verstanden]
- **2 Sekunden halten** zeigt mehr Infos zu den Aktionen des Produkts. Mein Vorschlag für den Inhalt: Kette, Aktionspreis, Normalpreis mit Ersparnis in Prozent, Preis pro Kilo oder Liter, Zeitraum mit Restlaufzeit, Entfernung zur Filiale. [Vorschlag]
- Wunsch: Beim Wählen des Knopfs im Internet suchen, wer was wo und wann im Angebot hat. Das geht nur mit einer erlaubten Datenquelle. [Offen]
**Datenquelle**

- Eine offizielle Schnittstelle von Migros oder Coop gibt es nicht. Migros gewährt laut Forum keinen Zugang und blockiert Bots, Coop schützt die Seite mit einem Anti-Bot-Dienst. [Recherche]
- Bis eine Quelle da ist, bleiben die Aktionen **Beispieldaten**, deutlich gekennzeichnet. [Entschieden]
- Zwei Anfragen sind als Entwurf vorbereitet: an Rappn (rappn.ch) und an das GitHub-Projekt grocery-discount. Ob sie versendet wurden, ist nicht bekannt. [Offen]
- Rechtslage: Automatisches Auslesen fremder Seiten ist eine Grauzone (Nutzungsbedingungen, Urheberrecht an Prospekten und Bildern, UWG). Vor einer öffentlichen oder kommerziellen Veröffentlichung ist eine Rechtsprüfung nötig. [Offen]
**Zusätzliche Quelle: Aktion per Foto**

- Du fotografierst im Laden das Aktionsschild oder den Prospekt. Die KI liest Produkt, Preis, Normalpreis, Zeitraum und Laden. [Entschieden]
- Die App zeigt die gelesenen Werte, du korrigierst bei Bedarf und **bestätigst**, erst dann wird gespeichert. [Entschieden]
- Erfasste Aktionen sehen im Moment nur du. Teilen über die Cloud ist Zukunft (Vorbereitung Block 12). [Entschieden]
- Abgelaufene Aktionen werden automatisch gelöscht. [Entschieden]
- Ausnahme: Für Produkte mit 🔥 behält die App einen unsichtbaren Eintrag (Produkt, Laden, Start, Ende, Preis). Daraus schätzt sie ab drei erfassten Aktionen den **Rhythmus** („kehrt etwa alle 6 Wochen wieder“, als Schätzung gekennzeichnet, in Block 15, abschaltbar und löschbar). [Entschieden]

## 10. Ratgeber (neues Kapitel)

- Eigener Menüpunkt am Ende des Menüs, zusätzlich der Kamera-Knopf in der Eingabezeile. Der Menüpunkt erweitert Block 1 und braucht deine Bestätigung. [Entschieden]
- Ablauf: Foto von Produkten, zum Beispiel verschiedene Mehle, die KI vergleicht nach Preis, Qualität und Zweck. [Entschieden]
- Mit Empfang vergleicht die App vor Ort. Ohne Empfang wartet das Foto auf dem Handy und wird später abgeschickt, mit Meldung, wenn die Antwort fertig ist. [Entschieden]
- Der Vergleich stützt sich auf Produkttests aus dem Internet, mit Quelle und Link. Texte werden zusammengefasst, nicht kopiert. [Entschieden]
- Antwort: kurz mit klarer Empfehlung, „Mehr“ klappt die ausführliche Übersicht auf. Was die KI nicht lesen konnte, steht kurz dabei. [Entschieden]
- Rückfragen sind möglich. Das Foto bleibt dafür verfügbar, solange der Antwort-Bildschirm offen ist, und wird beim Verlassen gelöscht. Die Antwort bleibt als Text. [Entschieden]
- Ein Knopf „Auf die Liste“ trägt die Empfehlung mit Name und Kategorie ein, nur auf dein Tippen. [Entschieden]
- Der Datenschutz-Hinweis sagt klar, dass ein Foto nur an den KI-Dienst geht, wenn du den Vergleich selbst auslöst. [Entschieden]
- **Zugang zur KI:** Zuerst ein eigener Zugangsschlüssel in den Einstellungen für deine Tests (Kosten pro Anfrage wenige Rappen, ob der Browser direkt senden darf, ist vor dem Bau zu prüfen). Später ein kleiner Server mit Premium-Abo (CHF 2) für alle. [Entschieden]
- Zum Testen kannst du Fotos auch hier im Chat schicken, ich vergleiche sie mit Tests aus dem Internet. [Hinweis]
- Quellen für Tests: Schweizer zuerst (Kassensturz, K-Tipp, Saldo, Konsumentenschutz), deutsche (Stiftung Warentest, Ökotest) nur, wenn es keinen aktuellen Schweizer Test gibt, mit Kennzeichnung. Viele Tests liegen hinter einer Bezahlschranke. [Vorschlag]
- Strichcode lesen und über Open Food Facts nachschlagen als Grundlage vor der Foto-Erkennung. [Vorschlag]
- Allgemeine Ratgeber ohne Marken und Preise (zum Beispiel Mehlsorten und Zwecke) sind ohne Datenquelle möglich. [Vorschlag]

## 11. Block 12–16

Block 12 (Privat/Geschäft/Verein/Events, Lernsystem), 13 (Stammartikel), 14 (Ideen), 15 (Smart-Aktionen), 16 (Premium-KI) und das Abo-Modell gelten wie im Übergabedokument Block 9–16, mit diesen Ergänzungen: Rhythmus der Aktionen in Block 15, Prognosen und Foto-KI in Block 16. Preisvergleich und Lernsystem sind in Block 11 und 12 eingegliedert. [Dok. + Entschieden]


## 12. Stand der App

**Gebaut** (<code>index.html</code>, ungetestet auf dem Handy, im Headless-Browser durchgeklickt): neuer Titel, Schrift, 18 px Standard, Wischen zum Löschen, Haken rechts, Mengenfeld mit 0, Erststart mit Name und Textgrösse, geführte Erklärung und Einstellungs-Führung, Block 1–8 grundlegend, Filialerkennung, Aktionsseite mit Beispieldaten, Anlässe, Stammartikel, Ideen, einfache Prognosen.

**Nicht gebaut:** Kategorien und Smart-Sortierung, Rechtschreibhilfe und Mundart, Einheiten laut Entscheid, Letzte Produkte mit Auswahl, Favoriten-Schwelle, Verlauf bearbeiten, feste GPS-Radien, Ratgeber und Foto-KI, Aktion per Foto, Rhythmus, 2-Sekunden-Halten und transparentes 🔥, Offline-Funktion, Mehrsprachigkeit, ausführliche Tour.


## 13. Offene Punkte

- Datenquelle für echte Aktionen (Anfragen an Rappn und grocery-discount, Rechtsprüfung).
- Titel und Untertitel in den früheren Dokumenten angleichen.
- Menü: Stellung von Anlässe, Stammartikel, Premium-KI und Test & Feedback.
- „Zurücksetzen“: nur Einstellungen oder alle Daten.
- Quellen für Produkttests und Strichcode bestätigen.
- Inhalt des 2-Sekunden-Halten-Infos bestätigen.
- Block 1–9 gelten in den Dokumenten als eingefroren („Änderungen nicht zulässig“). Die Erweiterungen aus diesem Chat ändern diese Blöcke und sind von dir freigegeben (17.11.2026, erledigt).
- Das „Verhältnis 30:18“ aus der technischen Dokumentation ist unklar.
- Die Preisvergleichs-Einheiten (100 g, 1 kg, 100 ml, 1 l gegenüber Liter, Kilo, Stück) sind nicht in Einklang gebracht.
- Das Abo-Modell ist nur als Testauswahl vorhanden, eine Bezahlung gibt es nicht.

## 14. Ergänzungen vom 17.11.2026 (Vormittag)

Diese Entscheide kamen nach dem ersten Stand dazu. Wo sie den Abschnitten oben widersprechen, gelten sie.

- **Freigabe:** Änderungen an Block 1–9 sind von dir freigegeben. [Entschieden]
- **Zurücksetzen:** zwei getrennte Knöpfe. „Einstellungen zurücksetzen“ stellt Schriftgrösse, Farben, GPS und Design auf die Standardwerte. „Alle Daten löschen“ löscht alles. Beide fragen vorher einmal nach. [Entschieden]
- **Menü:** fünf feste Punkte (Einkaufsliste, Favoriten, Aktionen, Ideen, Einstellungen), danach ein Untermenü „Mehr“ mit Ratgeber, Anlässe, Stammartikel, Premium-KI und Test & Feedback. [Entschieden]
- **2 Sekunden halten auf 🔥:** pro Aktion Kette, Aktionspreis, Normalpreis mit Ersparnis in Prozent, Preis pro Kilo oder Liter, Zeitraum mit Restlaufzeit, Entfernung zur Filiale. Bei beobachteten Produkten kommt der geschätzte Rhythmus dazu, sobald mindestens drei Aktionen erfasst sind. [Entschieden]
- **Tour:** etwa 25 Schritte in Themenbereichen (Liste, Kategorien, Aktionen, Favoriten und Verlauf, Filialen, Ratgeber, Einstellungen). Jeder Bereich lässt sich einzeln starten, die Gesamttour bleibt möglich. [Entschieden]
- **Mehrsprachigkeit:** alle Texte liegen in einer Übersetzungstabelle, aktiv ist vorerst nur Deutsch. Die Sprachwahl in den Einstellungen zeigt Französisch, Italienisch und Englisch als „bald verfügbar“. Übersetzt wird, wenn die Texte feststehen. [Entschieden]
- **Offline:** Die App ist installierbar und öffnet ohne Empfang, samt Schrift. Dafür kommen zwei kleine Dateien zur <code>index.html</code> dazu. Das weicht von der Vorgabe „eine einzige Datei“ ab und ist freigegeben. [Entschieden]
- **Produkttests im Ratgeber:** zuerst Schweizer Quellen (Kassensturz, K-Tipp, Saldo, Konsumentenschutz). Gibt es keinen aktuellen Test, nimmt der Ratgeber Stiftung Warentest oder Ökotest und kennzeichnet das. Liegt ein Test hinter einer Bezahlschranke, sagt die App das und verlinkt auf die Quelle. [Entschieden]
- **Strichcode:** Der Ratgeber liest ihn und schlägt das Produkt bei Open Food Facts nach. Preise gibst du von Hand ein. Wo das Lesen im Browser nicht geht oder das Produkt fehlt, gilt das Foto für die KI. [Entschieden]
- **Preiseinheiten:** Standard pro 100 g und 100 ml bei kleinen Mengen, pro kg und l bei grossen, pro Stück bei Stückware. In den Einstellungen lässt sich eine feste Einheit wählen. [Entschieden]
- **Abo (Zuordnung):** Gratis: Liste, Favoriten, Verlauf, Kategorien, Smart-Sortierung, Einführung, Aktionssuche mit 🔥, Aktionen per Foto. Smart (CHF 1): Preisvergleich, GPS und Filialerkennung, Preisalarme, Rhythmus. Premium (CHF 2): Ratgeber mit Foto-KI, Prognosen, Einkaufsoptimierung. Die App sperrt vorerst nichts, damit alles testbar ist. [Entschieden]
- **Verhältnis 30:18:** ist die Zeilenhöhe im Verhältnis zur Schrift (30 ÷ 18 = 1,67) und damit derselbe Faktor wie rowHeight = fontSize × 1.67. Nichts Zusätzliches. [Entschieden]

### Standard-Hauptkategorien (14)

Jede lässt sich umbenennen und ausblenden, nicht löschen. Eigene kommen dazu. [Entschieden]

Symbol

Hauptkategorie

Unterkategorien

🥦

Obst & Gemüse

Früchte, Gemüse, Salat, Kräuter, Pilze

🥛

Milch & Eier

Milch, Joghurt, Käse, Butter, Eier, Rahm

🥩

Fleisch & Fisch

Poulet, Rind, Schwein, Wurstwaren, Fisch

🍞

Brot & Backwaren

Brot, Zopf, Gebäck, Mehl & Backzutaten

🍝

Teigwaren, Reis & Konserven

Teigwaren, Reis, Konserven, Saucen

🧊

Tiefkühl

Gemüse, Fertiggerichte, Glace

🥤

Getränke

Wasser, Süssgetränke, Saft, Bier & Wein, Kaffee & Tee

🍫

Snacks & Süsses

Schokolade, Chips, Guetzli, Nüsse

🧴

Körperpflege

Haut, Haare, Zahnpflege, Hygiene

🧽

Haushalt

Reinigung, Wäsche, Küchenbedarf, Papier

🐾

Tiere

Hund, Katze, Sonstiges

👶

Baby & Kind

💊

Apotheke & Gesundheit

📦

Übrige


### Notiz vom 18.11.2026: Einkaufsort pro Produkt (nur festgehalten, noch nicht gebaut)

- Bei der Eingabe soll man wählen können, wo ein Produkt gekauft wird, zum Beispiel bei Coop, wenn man das schon weiss.
- Die Einkaufsliste eines Ladens (zum Beispiel Coop) erscheint nur, wenn man in der Nähe dieser Filiale ist. Sonst bleibt die Standardliste.
- Entschieden: Produkte ohne Ladenwahl sind der Standard und erscheinen immer in der Standardliste. Entschieden: Ein Produkt kann mehreren Läden zugeordnet sein. Es erscheint in der Liste jedes dieser Läden, sobald man in der Nähe ist, und in der Standardliste mit kleinen Ladensymbolen. Wird es abgehakt, verschwindet es überall. Hinweis: Das Sortiment eines Ladens ist nicht abfragbar (keine erlaubte Quelle), die Ladenwahl kommt allein vom Benutzer.
- Entschieden: Zweite Liste «Weitere» (Kleider, Geschenke, Baumarkt), per Umschalter oben auf der Einkaufsliste, unauffällig. Keine Ladenpflicht, optional ein Laden von Hand. Ladenerkennung und Läden-Sortierung gelten nur für Lebensmittel.
- Entschieden: Dinge ohne Eile (zum Beispiel aus dem Baumarkt) sollen nicht vergessen gehen, aber auch nicht ständig im Einkauf stehen. Sie werden erst wichtig, wenn man in der Nähe eines passenden Geschäfts ist.
- Entschieden: Auslöser ist der Ladentyp (zum Beispiel Baumarkt), nicht eine bestimmte Kette. Ohne Auslöser liegen die Produkte ruhig unter «Weitere», mit kleiner Zahl neben dem Umschalter. In der Nähe erscheint oben eine Zeile («Baumarkt in der Nähe: 2 Dinge zu besorgen»), per Tipp wegschickbar, dann kommt sie an diesem Ort nicht mehr. Vibration nur, wenn eingeschaltet. Radius und Ein/Aus wie bei der Filialerkennung.
- Entschieden: Feste Ladentypen zum Anfang: Baumarkt, Kleider und Schuhe, Elektronik, Apotheke und Drogerie, Papeterie und Bücher, Möbel und Haushalt, Garten und Pflanzen. Dazu eigene Typen mit Stichwort. Jeder Typ ist einzeln ein- und ausschaltbar. Erkennung über OpenStreetMap (Internet nötig).
- Entschieden: Der 🏪-Knopf neben der Menge zeigt oben die Lebensmittelketten und darunter die Ladentypen. Ein gewählter Ladentyp legt das Produkt unter «Weitere» ab. Die App schlägt den Typ bei bekannten Wörtern selbst vor (Schrauben → Baumarkt, Pullover → Kleider), man bestätigt oder ändert mit einem Tipp, und sie lernt aus Korrekturen wie bei den Kategorien. Ohne Wahl bleibt ein Produkt im Standard.

### Notiz vom 18.11.2026 (abends): Aktionen allgemein oder genau (nur festgehalten, für die nächste Version)

- Gibt man ein allgemeines Produkt ein (zum Beispiel «Mayo»), zeigt die 🔥-Suche Aktionen über alle passenden Produkte dieser Art (alle Mayonnaisen).
- Gibt man ein genaues Produkt ein (zum Beispiel «Thomy Mayonnaise»), wird nur angezeigt, wenn genau dieses Produkt in Aktion ist.
- Umgesetzt ist bereits die Wortregel: Ein Produkt passt zu einer Aktion, wenn alle Wörter des einen im anderen vorkommen («Mayonnaise» passt zu «Thomy Mayonnaise», «Thomy Mayonnaise» nicht zu «Mayonnaise Hela»).
- Offen für die nächste Version: Kurzformen und Mundart wie «Mayo» = «Mayonnaise» müssen als gleiche Wortart erkannt werden (Wortliste oder Alias).

### Arbeitsregel (seit 18.11.2026, 22:10)

- Neue Wünsche und Ideen werden standardmässig nur festgehalten, nicht gebaut.
- Gebaut wird erst, wenn Rico es ausdrücklich schreibt (zum Beispiel «umsetzen» oder «bauen»).

### Notiz vom 18.11.2026 (22:20): Produkte unter dem Laden ablegen (nur festgehalten)

- Wer ein Produkt an einem bestimmten Ort kauft, will es nicht in der allgemeinen Liste sehen.
- Es soll einen Menüpunkt geben, in dem diese Produkte unter dem jeweiligen Laden abgelegt sind.
- Das verändert den früheren Entscheid, dass ein Produkt mit Ladenwahl in der Standardliste mit Ladensymbolen erscheint. Entschieden (ja): Der neue Wunsch ersetzt den alten. Ein Produkt mit Ladenwahl (Kette) erscheint nicht mehr in der Hauptliste. Neuer Menüpunkt «Läden» (unter «Mehr»): Dort stehen die Läden und unter jedem Laden seine Produkte. In der Nähe eines Ladens erscheinen dessen Produkte oben in der Hauptliste und verschwinden beim Verlassen wieder. Produkte ohne Ladenwahl bleiben in der Hauptliste. Ladentypen wie Baumarkt bleiben unter «Weitere».

### Notiz vom 18.11.2026 (22:23): Eigene Läden mit Auswahlkästchen (nur festgehalten)

- In den Einstellungen unter «Filialen» haben die Ketten ein Kästchen mit Haken zum Ein- und Ausschalten, die eigenen Läden nicht. Das sieht uneinheitlich aus.
- Auch eigene Läden sollen ein Kästchen mit Haken bekommen, damit man sie für die Erkennung und die Anzeige ein- und ausschalten kann. Das Löschen (✕) bleibt daneben.

### Notiz vom 18.11.2026 (22:26): Lebensmittel-Läden in der Auswahl erweiterbar (nur festgehalten)

- In der Auswahl «Wo kaufst du das?» ist die Liste der Lebensmittel-Läden fest (Migros, Coop, Lidl, Aldi, Denner, Spar, Volg).
- Sie soll wie bei den Ladentypen erweiterbar sein: eigene Lebensmittel-Läden hinzufügen, auch ausblenden und löschen. Die eigenen Läden aus den Einstellungen sollen dort ebenfalls erscheinen.

### Titel und Design der App (notiert 20.11., noch nicht gebaut)

- Titel: **sEBU** mit kleinem «s»
- Untertitel: **smarter Einkaufs-Manager** mit kleinem «s»
- Schrift: Baloo 2, kursiv
- Hauptgrün: #25D366 (WhatsApp-Grün)
- Dazu passende dunkle Farbe (Dark-Modus) – Vorschlag folgt beim Bauen
- Hinweis: Das Schriftbild erfordert Google Fonts (Internet) oder eine eingebettete Schrift; Offline-Fallback nötig.
**Entscheid 20.11.:** Titelschrift = Baloo 2 kursiv (Alternative: Fredoka). Grüntöne werden noch verglichen.

**Entscheid 20.11.:** Farbe = Neon-Grün (#39FF14) mit Umrandung in dunklerem Grün (Vorschlag #0a5c00). Ersetzt WhatsApp-Grün #25D366. Noch nicht gebaut.

**Slogan (notiert 20.11., noch nicht gebaut):** «sEBU, der smarte Einkaufsberater. Alles kann, nichts muss.» – Ort in der App noch offen (Begrüssung/Start, Info-Seite, Einstellungen).


### Notizen 20.11. vormittags (noch nicht gebaut)

- **Menü:** «Läden» nicht unter «Mehr», sondern eine Stufe höher, gleich wie Favoriten (Hauptmenü).
- **Einstellung Aktionen:** drei Stufen – <italic>automatisch</italic>, <italic>manuell</italic>, <italic>aus</italic>. Bei <italic>aus</italic> verschwindet der Aktionsbutton (🔥) bei den Produkten.
- Vorschlag zur Bedeutung (noch bestätigen): automatisch = neue Produkte werden automatisch beobachtet; manuell = wie heute, du tippst auf 🔥; aus = kein 🔥-Button, keine Aktions-Hinweise.
**Bestätigt 20.11.:** Aktionen automatisch = neue Produkte automatisch beobachtet; manuell = wie heute (🔥 antippen); aus = kein 🔥-Button, keine Aktions-Hinweise.


### Führungen ausbauen (notiert 20.11., noch nicht gebaut)

- **Führung durch die Einstellungen:** soll alles enthalten, jede Einstellung, damit man direkt alles einstellen kann, wenn man möchte (nicht nur die Bereiche ansehen).
- **Führung durch die App:** gleich vollständig, alle Funktionen (inkl. neue: Läden-Ansicht, Aktionen automatisch/manuell/aus, Liste teilen, Ladentypen).
- **Texte:** pro Schritt knapp erklaren. Wer mehr wissen möchte, tippt auf «Mehr» für die genauere Erklärung.
**Entscheid Führungen 20.11.:** Während eines Schritts ist nur das markierte Bedienelement (z. B. Regler/Schalter), «Weiter» und «Abbruch» antippbar. Daneben tippen löst einen lustigen Spruch aus (wie bisher). Man kann also direkt einstellen, die Führung wartet auf «Weiter».

**Ergänzung Führung 20.11.:** Auch die Ansicht und das Menü werden erklärt (jeder Menüpunkt: Einkaufsliste, Favoriten, Läden, Aktionen, Ideen, Einstellungen, Mehr mit Ratgeber, Anlässe, Stammartikel, Premium-KI, Test). Ziel: man soll wissen, was die App kann. Gleiche Regeln: knapp, «Mehr» für Details, nur markiertes Element antippbar.

**Sprüche bei Fehlklick 20.11.:** Die Sprüche wiederholen sich nicht (grössere Auswahl, zufällig, ohne direkte Wiederholung). Ab dem 2. Fehlklick darf der Spruch etwas frech werden.

**Korrektur 20.11.:** Untertitel = «smarter Einkaufsberater» (nicht Manager). Umgesetzt.

**Umgesetzt 20.11. (abends):** Läden im Hauptmenü; Aktionen automatisch/manuell/aus; Untertitel Einkaufsberater; Führung durch die App (39 Schritte, inkl. Menü und Ansicht) und durch die Einstellungen (38 Schritte, jede Einstellung), mit «Mehr» pro Schritt; nur markiertes Feld, Weiter, Pause, Beenden antippbar; wechselnde Sprüche, ab 2. Fehlklick frech; Slogan «Alles kann, nichts muss.» in der Begrüssung.

**Notiz 21.11. (noch nicht gebaut):** In den Einstellungen soll man mit einem Klick zurück auf die Einkaufsliste kommen (aus jeder Unterseite der Einstellungen). Vorschlag: ein Knopf «← Liste» oben in den Einstellungen, dazu bleibt «← Zurück» eine Ebene.

**Hinweis Adresse:** Das Repo heißt smartshop-schweiz; die App-Adresse ist vermutlich https://schubiger-rico.github.io/smartshop-schweiz/ (nicht /SEBU/). Auf GitHub liegt noch das alte icon-180.png; ersetzen ausstehend.

**Notiz 21.11. (noch nicht gebaut, Deutung zu bestätigen):** Bei der Einstellung Aktionen kommt eine weitere Stufe «immer» dazu. Die Aktions-Anzeige (🔥) soll sonst nur erscheinen, wenn tatsächlich eine Aktion für das Produkt vorhanden ist. Vorschlag: aus / nur bei Aktion (Anzeige nur wenn eine Aktion da ist) / manuell / automatisch / immer (🔥 immer sichtbar).

**Präzisiert 21.11.:** Einstellung Aktionen bekommt die Stufe «immer». Nur wenn «immer» aktiv ist, erscheint die Aktions-Anzeige in der Liste bei einem Produkt genau dann, wenn für dieses Produkt eine Aktion vorhanden ist, sonst bleibt sie unsichtbar (ersetzt die vorherige Deutung mit dauernd sichtbarem 🔥). Stufen: automatisch, manuell, immer, aus. Noch nicht gebaut.

**Umgesetzt 21.11.:** Knopf «← Liste» in den Einstellungen (Hauptseite und alle Unterseiten); Aktionen-Stufe «Immer» (alle Produkte beobachtet, 🔥 nur sichtbar, wenn eine Aktion vorhanden ist).

**Notiz 21.11. (noch nicht gebaut):** Wenn ich in einem Laden bin (z. B. Migros, Einkauf gestartet), soll die App keinen anderen Laden vorschlagen, erst wenn der Einkauf beendet ist. Vorschlag: Solange ein Einkauf läuft (Stopp-Knopf sichtbar), keine Laden-Vorschläge und kein Wechselhinweis; nach «Einkauf beenden» wieder normal. Auch bei 🔄 und beim Zurückkehren in die App.


### Offenes nicht vergessen (Vorschlag gespeichert 21.11., noch nicht gebaut)

Ausgangslage: Nach dem Einkauf noch etwas aus einem anderen Laden holen (z. B. Eier im Hofladen) und es im Auto nicht vergessen. Kein CarPlay. Der Hofladen liegt geradeaus, nicht auf dem Heimweg abbiegen. Eine Web-App kann auf dem iPhone nicht im Hintergrund erinnern (kein Push ohne Server).

- **Hinweis beim Einkaufsende:** Beim Tippen auf «Einkauf beenden» erscheint, wenn noch Produkte für andere Läden offen sind, eine ruhige Zeile: «Noch offen: Eier (Hofladen)». Knopf «Heute noch merken» (Produkt bis Tagesende oben in der Liste mit Laden-Hinweis) oder «Später» (bleibt unter Läden). Kein Alarm, kein Ton.
- **Erinnerung beim Wegfahren:** Knopf «Erinnerung beim Wegfahren» öffnet das Teilen-Menü des iPhones mit dem Text «Eier beim Hofladen holen, geradeaus fahren» (Erinnerungen-App; dort Ort = aktueller Laden, «Beim Verlassen»). Weg-Zusatz («geradeaus») einmal beim Hofladen-Eintrag erfassen. Alternative: Siri per Sprache. Hinweis in der App, dass Ortungsdienste für Erinnerungen an sein müssen.
- **Navigationsknopf 🧭:** In der Ansicht «Läden» bei jedem Laden mit gespeichertem Standort und im Hinweis am Einkaufsende. Öffnet Google Maps (Kartenlink mit Ziel-Koordinaten), sonst Browser. Ohne Standort: Suche nach dem Namen in der Nähe (ungenau).
- **Beim App-Öffnen:** ruhige Zeile «Noch offen: …», solange etwas offen ist.
- **Ohne Einkaufsende** keine Hinweise (App darf im Hintergrund keine Position prüfen).
- **Standort speichern:** Einstellungen → Filialen → Eigene Läden → Name eingeben → «Hier speichern» (am Ort selbst). Funktioniert bereits.
**Notiz 21.11. (noch nicht gebaut):** In der Einstellungen-Führung (Schritt Radius der Filialerkennung) gute Erklärung, welche Distanz wofür geeignet ist. Textvorschlag: 25 m = einzelner Laden, genau (Dorfladen, Hofladen, enge Gassen); 50 m = Standard (Einkaufsstrasse, Parkplatz vor dem Laden); 100 m = grössere Zentren mit Parkplatz oder Einkaufszentrum; 250 m = nur wenn der GPS-Empfang schlecht ist, höhere Verwechslungsgefahr mit Läden nebenan. Kleiner Radius = genauer, aber der Laden wird bei schlechtem Empfang eher nicht erkannt. Grosser Radius = findet sicher, aber evtl. falscher Laden. Mit «Mehr» ausführlich.


### Automatischer Erkennungsradius (festgehalten 21.11., noch nicht gebaut)

Idee: Die App wählt den Radius selbst, je nach Laden (Dorfmetzger vs. Migros). Ersetzt die feste Radius-Erklärung in der Führung; die frühere Tabelle 25/50/100/250 m bleibt als manuelle Wahl.

- **Grösse aus den Kartendaten:** Wenn ein Gebäudegrundriss vorhanden ist, Radius daraus ableiten (kleines Haus klein, Supermarkt mit Parkplatz grösser). Fehlt er, Standardwert nach Ladentyp (Metzgerei/Hofladen klein, Supermarkt mittel, Zentrum gross).
- **GPS-Genauigkeit:** Das iPhone meldet die Genauigkeit jeder Ortung. Bei schlechtem Empfang Toleranz nur so weit vergrössern wie nötig, bei gutem Empfang streng bleiben.
- **Nächster Laden gewinnt:** Bei zwei Treffern entscheidet der kleinere Abstand; bei Kopf-an-Kopf nachfragen statt raten.
- **Standard eher grösser:** 50 m. Kleine Läden und eigene Läden (Hofladen, Metzger) automatisch 25 m, grössere (Supermarkt, Zentrum) bis 80 m. Begründung: Nicht erkannt ist ärgerlicher als falsch erkannt, GPS springt 20 bis 40 m, Supermarkt mit Parkplatz ist 50 bis 80 m breit; ab etwa 100 m erscheinen Läden nebenan.
- **Eigene Läden:** Radius pro Laden einstellbar, Vorgabe klein.
- **Einstellung:** Radius in den Einstellungen «Automatisch (empfohlen)», alternativ 25/50/100/250 m.
- **Einstellungen-Führung:** Text «Automatisch: kleine Läden genau, grosse grosszügig», mit «Mehr» die Tabelle der Distanzen und Faustregel (kleiner Radius genauer, erkennt aber bei schlechtem Empfang eher nicht; grosser Radius findet sicher, kann aber den falschen Laden wählen).
- Ehrlicher Hinweis: Nicht jeder Laden hat einen Grundriss in den Kartendaten, dann gilt ein Näherungswert.
**Grundsatz Wegleitung/Führung 21.11.:** Die Führung erklärt bei Einstellungen mit Wirkung (z. B. Radius, Filialerkennung, Aktionen, Lernen) die Unterschiede und wofür welche Stufe geeignet ist, damit niemand denkt, die App sei schlecht, wenn sie nur anders eingestellt werden muss. Je Einstellung: kurz «Wofür geeignet» und «Wenn es nicht klappt, probiere…» (Tipp zur Fehlersuche), Details unter «Mehr». Gilt für die Einstellungen-Führung und bei Bedarf für die App-Führung. Noch nicht gebaut.


### Umgesetzt am 21.11.

- Keine Laden-Vorschläge während eines laufenden Einkaufs (🔄 manuell geht weiter).
- «Noch offen» am Einkaufsende: Heute noch merken / Später, 🔔 Erinnerung beim Wegfahren (mit Weg-Hinweis je eigenem Laden), 🧭 Navigation (Google Maps) auch in Läden, ruhige «Heute noch»-Zeile beim Öffnen.
- Erkennungsradius «Automatisch (empfohlen)» nach Ladengrösse und GPS-Genauigkeit; eigene Läden mit eigenem Radius (25/50/100); Einstellung 25/50/100/250 m.
- Tour: «Wofür geeignet» und «Wenn es nicht klappt» bei Radius, Filialerkennung, Aktionen, Smart-Lernen; Radius-Erklärung unter «Mehr».
- ~~Nicht gebaut: Kopf-an-Kopf-Nachfrage bei zwei Läden.~~ → umgesetzt am 21.11. abends, siehe unten.
### Umgesetzt am 21.11. (abends): «Welcher Laden?»

- Liegen zwei Läden weniger als 15 m auseinander (beide im Radius), fragt die App «Welcher Laden? Zwei sind fast gleich nah.» mit beiden Namen und Abstand sowie «Keiner».
- Die Wahl wird für genau dieses Läden-Paar gemerkt (`S.learn.pick`); beim nächsten Mal wählt die App ohne Nachfrage. «Gelerntes löschen» setzt das zurück.
- «Keiner» lehnt beide bis zum nächsten 🔄 ab. Ist man schon in einem der beiden Läden, wird nicht gefragt. Gilt auch bei Filialerkennung «Automatisch».
- Test: `tests/t10.py`.

### Notiz vom 21.11.2026 (abends): Führungen verbessern (nur festgehalten, noch nicht gebaut)

- **Einstellungen-Führung, Schritt 24:** Das Erklärfeld verdeckt den Button (bestätigt) – Erklärfeld unter den Button setzen, damit er frei bleibt.
- **Knopf «Mehr»** auffälliger gestalten.
- **Text unter «Mehr» strukturierter:** z. B. bei 25 / 50 / 100 / 250 m je einen eigenen Absatz, damit es übersichtlicher wird.
- **App-Führung:** Zuerst die Eingabeseite genau erklären, Schritt für Schritt. Erst danach den Rest.

### Umgesetzt am 21.11. (abends): Führungen verbessert

- Das Erklärfeld steht jetzt **unter** dem leuchtenden Feld (passt es nicht, darüber). Die Knöpfe bleiben auch bei langem Text sichtbar.
- Knopf «ℹ️ Mehr ▾» ist auffälliger (Rahmen in Akzentfarbe, fett).
- Text unter «Mehr» in Absätzen (`\n` im Text = neuer Absatz): Radius (25/50/100/250 m je eigene Zeile, «Welcher Laden?» erwähnt), Aktionen-Modi, Filialerkennung.
- App-Führung beginnt mit **«Eingabeseite»** Schritt für Schritt (Feld, Kategorie, Menge, 🏪, ＋ ausprobieren, Produktzeile, 🔥, ☆, 🛒, 🔄, 📷, ✓, Letzte Produkte), danach der Rest. App-Führung hat jetzt 47 Schritte.

### Notiz vom 21.11.2026 (abends): Einführung beim ersten Start empfehlen (nur festgehalten, noch nicht gebaut)

- Beim ersten Öffnen, nach der Namenseingabe (bei der Frage «Möchtest du eine Führung durch die App?»), einen freundlichen bis witzigen Satz ergänzen: Die Führung ist sehr sinnvoll, damit man die App richtig nutzen kann.
- Wichtig: Es soll auch klar werden, dass man ohne Führung leicht denkt, die App sei nicht gut – dabei ist oft nur eine Einstellung anders nötig.
- Vorschlag (3. Fassung, mit Slogan am Anfang): «Alles kann, nichts muss. Aber: Kurz und schmerzlos: In ein paar Minuten zeige ich dir alle Tricks. Ehrlich gesagt: Ohne Führung verpasst man vieles und denkt schnell, die App kann nichts. Dabei steckt sie voller Ideen, die du erst findest, wenn du weisst, wo sie sind. Danach kaufst du ein wie ein Profi – versprochen, ganz ohne Prüfung am Schluss. 😉»
- Slogan «Alles kann, nichts muss.» als eigene, fette Zeile oben, **gleiche Farbe wie der Titel** (Neon-Grün mit dunkelgrünem Rand).

### Notiz vom 21.11.2026 (abends): Titel anpassen (nur festgehalten, noch nicht gebaut)

- Untertitel mit grossem B: «smarter EinkaufsBerater» (vermutet, Bestätigung offen).
- Grössenverhältnis: «sEBU» bleibt gleich gross, der Untertitel wird ein wenig grösser.

### Umgesetzt am 21.11. (abends): Einführungstext und Titel

- Begrüssung, Seite «Möchtest du eine Führung durch die App?»: Slogan «Alles kann, nichts muss.» als eigene Zeile in Titelfarbe, danach der Empfehlungstext (3. Fassung, «Aber kurz und schmerzlos: …»).
- Untertitel überall «smarter EinkaufsBerater» (auch Seitentitel und manifest), Untertitel etwas grösser (.95em statt .85em), «sEBU» unverändert.

### Notiz vom 21.11.2026 (abends): Favoriten ausschaltbar (nur festgehalten, noch nicht gebaut)

- Für alle, die es möglichst unkompliziert wollen: Favoriten in der Liste ausschaltbar. Wenn aus, erscheint kein ☆-Symbol bei den Produkten.
- Vorschlag: Schalter in Einstellungen → «Favoriten und Letzte Produkte». Entschieden: Wenn aus, verschwindet auch der Menüpunkt «Favoriten» (wie bei Aktionen «aus»).
- Weitere Symbole, auf die man verzichten könnte (Liste für Rico, noch nichts entschieden): 🏪 Laden bei der Eingabe, 📷 Ratgeber, 🛒 Einkauf starten / 📍 Laden wählen / 🔄, «Letzte Produkte» unter der Liste. Bereits abschaltbar: 🔥 (Aktionen «aus»), Kategorien-Zeile.
- Idee: ein Schalter «Einfache Ansicht», der alle diese Symbole auf einmal ausblendet (einzeln wieder einschaltbar).
- **Ergänzung (21.11. abends):** Statt einem einzelnen Schalter eine **Abfrage mit drei Stufen**: «Einfach» (nur das Nötigste), «Umfänglich» (alles sichtbar), «Manuell» (selbst einzeln wählen). Danach ist jedes Symbol/Element einzeln ein- und ausschaltbar.
- In den Einstellungen eine **eigene Sparte «Einkaufsliste»** dafür.
- **Änderungen sind live sichtbar** (Vorschau der Liste direkt beim Umschalten).
- Entschieden: Die Abfrage kommt auch bei der Begrüssung beim ersten Start, gleich nach der Schriftgrösse (mit Live-Vorschau der Liste).

### Umgesetzt am 21.11. (abends): Ansicht Einfach / Umfänglich / Manuell

- Neue Einstellungen-Sparte «🧾 Einkaufsliste» und neue Begrüssungs-Seite «Wie viel möchtest du sehen?» (nach der Schriftgrösse).
- Einfach: nur Eingabefeld, Kategorie-Symbol, Menge, ＋ und ✓. Umfänglich: alles. Manuell: selbst wählen; jede einzelne Änderung schaltet auf «Manuell».
- Einzeln schaltbar: Kategorie-Symbol, Favoriten (☆ und Menüpunkt), Aktionen 🔥, 🏪 bei der Eingabe, 🛒/📍/🔄, 📷, Letzte Produkte, Kategorien-Zeile.
- Live-Vorschau direkt unter der Auswahl. Bestehende Nutzer: Umfänglich (keine Änderung).
- Führungen überspringen Schritte zu ausgeblendeten Elementen.

### Notiz vom 21.11.2026 (abends): Erinnerung ein-/ausschaltbar (nur festgehalten, noch nicht gebaut)

- Der Knopf «🔔 Erinnerung beim Wegfahren» soll ein- und ausschaltbar sein (entschieden: in der Sparte «Einkaufsliste» als weiterer Schalter, bei «Einfach» aus; 🧭 Navigation bekommt ebenfalls einen eigenen Schalter, bei «Einfach» aus).
- Rico fragte, ob er Google Maps selbst anwählen muss: Nein, 🧭 öffnet Google Maps direkt (App, falls installiert, sonst Safari). Bei 🔔 öffnet sich das Teilen-Menü, dort wählt man «Erinnerungen».
- **Problem (21.11. abends):** Nach «Einkauf beenden» → 🔔 musste Rico im Teilen-Menü «Erinnerungen» suchen. Eine Web-App darf nicht direkt in Erinnerungen schreiben.
- Lösungsideen: (a) einmalig einen iPhone-Kurzbefehl «sEBU Erinnerung» einrichten; die App ruft ihn direkt auf (`shortcuts://run-shortcut?name=…&input=text`), er legt die Erinnerung ohne Teilen-Menü an. (b) Hinweis «Erinnerungen» im Teilen-Menü als Favorit nach vorne schieben (Teilen-Menü → «Bearbeiten»). Entschieden: (a) als abschaltbare Option in den Einstellungen mit Schritt-für-Schritt-Anleitung vorsehen; (b) als Tipp in der Anleitung.

### Umgesetzt am 21.11. (abends): Schalter für 🔔/🧭 und Kurzbefehl

- In «Einkaufsliste» neue Schalter «🧭 Navigation» und «🔔 Erinnerung beim Wegfahren» (bei «Einfach» aus).
- Abschnitt «🔔 Erinnerung»: Option «Über Kurzbefehl, ohne Teilen-Menü», Name des Kurzbefehls (Standard «sEBU Erinnerung»), Anleitung zum Aufklappen, Tipp für das Teilen-Menü, «Wenn es nicht klappt».
- Fehler behoben: Zwei Funktionen hiessen `navBtn`, dadurch war der 🧭-Knopf bei «Noch offen» und unter «Läden» kaputt. Der Google-Maps-Knopf heisst jetzt `mapBtn`.
- Nicht geprüft: echter Kurzbefehl auf dem iPhone (Ort «Beim Verlassen» je nach iOS-Version).

### Idee für später (21.11.2026): Richtige App im App Store (nur festgehalten, erst wenn die Web-App fertig ist)

- Kosten: Apple-Entwicklerkonto CHF 99 pro Jahr (immer, auch für TestFlight), Google Play einmalig ca. USD 25. Bauen braucht einen Mac (Xcode) oder einen Cloud-Dienst (z. B. Codemagic).
- Weg: bestehende `index.html` mit Capacitor verpacken. Apple verlangt echte iPhone-Funktionen (sonst Ablehnung als «nur Webseite»), z. B. echte Erinnerung beim Wegfahren (Geofence), Mitteilungen, Ladenerkennung im Hintergrund.

### Ricos Vision (festgehalten 21.11.2026)

1. Produkte im Smartphone eingeben.
2. Aktionen sehen, auch **wo** es welche gibt (welcher Laden).
3. Beim Ladeneingang erkennt die App den Laden und zeigt die Reihenfolge für den **kürzesten Weg** durch den Laden.
4. Idealerweise die Liste **direkt ins Scannergerät des Ladens übermitteln** (z. B. Migros Subito, Coop Passabene), damit man nur ein Gerät braucht.
5. Produktinfos abrufen und Produkte vergleichen.

Stand heute: 1 gebaut; 2 teilweise (Aktionen, aber ohne echte Datenquelle); 3 teilweise (Ladenerkennung, gelernte Reihenfolge statt Ladenplan); 4 nicht möglich ohne Zusammenarbeit mit den Händlern (keine offenen Schnittstellen); 5 teilweise (KI-Ratgeber).

### Notiz vom 21.11.2026 (abends): Hinweis «Test» (nur festgehalten, noch nicht gebaut)

- Irgendwo soll sichtbar sein, dass sEBU eine Testversion ist (z. B. für Migros/Coop, die den Link bekommen).
- Vorschlag: kleines Schild «TEST» neben dem Titel oben (dezent, z. B. gelb), Antippen zeigt «Testversion – noch in Entwicklung. Rückmeldungen willkommen.» Zusätzlich in der Begrüssung ein Satz. Abschaltbar in den Einstellungen (Abo/Test), damit es später einfach verschwindet.
- **Ergänzung:** Überall im Menü, wo noch nicht fertig gebaut ist, erscheint beim Antippen oben gross «🚧 TEST: Ist noch in Arbeit» mit einem witzigen Spruch (zufällig wechselnd). Kandidaten (nur teilweise gebaut): Aktionen (Beispieldaten), Ideen, Anlässe, Stammartikel, Premium-KI, Abo, Sprache. Spruch-Vorschläge: «Hier wird noch geschraubt – die Einkaufswagen stehen schon Schlange.» / «Diese Abteilung ist noch im Umbau. Bitte nicht über die Kartonschachteln stolpern.» / «Unser Entwickler und die KI sind dran. Die Milch ist schon kalt gestellt.» / «Gut Ding will Weile haben – wie ein richtiger Zopfteig.» / «Noch in Arbeit. Aktion: 100 % Geduld, 0 % Aufpreis.»
- **Aktionen speziell:** Statt dem allgemeinen Test-Schild steht dort «Hier könnten Ihre Aktionen stehen!» (an Migros/Coop gerichtet) plus ein frecher Spruch. Vorschläge: «Liebe Detailhändler: Der Platz ist reserviert, das Licht ist an, nur Ihre Angebote fehlen noch.» / «Hier könnte Ihre Aktion stehen. Die Kundschaft wartet schon mit gezücktem Einkaufswagen.» / «Bis dahin: Beispieldaten. Echt wie Plastikgemüse im Schaufenster.»
- **Aktionen-Sprüche entschieden (abwechselnd, zufällig):** 1) «Hier könnten Ihre Aktionen stehen. Wir hätten sogar schon den Rotstift gespitzt.» 2) «Dieser Platz ist frei – wie ein Parkplatz am Samstag um 10 Uhr: selten und sehr begehrt.» 3) «Hier könnten Ihre Aktionen stehen. Unsere Nutzer haben die Taschen schon gepackt – leider noch leer.» 4) «Hier könnten Ihre Aktionen stehen. Sonst kaufen die Leute am Ende noch zum vollen Preis. Undenkbar!» 5) «Hier könnten Ihre Aktionen stehen. Und zwar dann, wenn die Kundschaft gerade vor dem Regal steht. Smart, oder?» (Ersetzt die früheren Aktionen-Vorschläge.)

### Umgesetzt am 21.11. (abends): Test-Hinweise

- Gelbes Schild «🚧 TEST: Ist noch in Arbeit» mit wechselndem Spruch in Ideen, Anlässe, Stammartikel, Premium-KI, Abo und Sprache.
- Bei Aktionen «🚧 Hier könnten Ihre Aktionen stehen!» mit den fünf gewählten Sprüchen.
- Abschaltbar unter Darstellung → «Test-Hinweise anzeigen». Das kleine «TEST»-Schild neben dem Titel ist nicht gebaut (durch die Menü-Hinweise ersetzt).

### Durchsicht 21.11.2026 (abends): Auffälligkeiten (nur festgehalten)

- **Fehler:** Einstellungen → Einführung → Bereich «Filialen» startet die ganze Einstellungen-Führung statt nur «Filialen» (alter Sonderfall `w==='6'` in `tourSteps`).
- **Führung:** Der dunkle Hintergrund deckt bei kurzen Seiten den unteren Bildschirmteil nicht ab (grauer Streifen unten).
- **Symbol im manifest.json:** noch das alte hellgrüne «SEBU»-Bild und alte Themenfarbe; passt nicht zum neuen neon-grünen Symbol (betrifft v. a. Android).
- **Rezept Risotto:** Zutat heisst «Risotto», besser «Risottoreis».
- CLAUDE.md-Slogan noch alt («sEBU der smarte Einkaufsberater»).
- **Behoben am 21.11. (abends):** alle vier Punkte oben – Bereich «Filialen» startet nur noch seine Schritte; dunkler Hintergrund der Führung deckt den ganzen Bildschirm (`html.touring`); manifest nutzt `icon-180.png`, Name «sEBU smarter EinkaufsBerater»; Rezept «Risottoreis». CLAUDE.md-Slogan aktualisiert.

### Notiz vom 21.11.2026 (abends): Rückgängig nach dem Löschen (nur festgehalten, noch nicht gebaut)

- Nach dem Wegwischen (Löschen) eines Produkts erscheint kurz «↩ Rückgängig», ein Tipp holt es zurück (an gleicher Stelle, mit Menge, Laden, Kategorie).
- Weitere Ideen (nicht gewählt, nur notiert): Liste als Text teilen (WhatsApp/SMS), Erinnerung an Sicherung, Produktinfos per Strichcode (Open Food Facts).
- Rückgängig: 4 Sekunden sichtbar (entschieden).

### Notiz vom 21.11.2026 (abends): Sicherung automatisch (nur festgehalten, noch nicht gebaut)

- Rico wünscht automatische Sicherung. Grenze: Eine Web-App darf nicht unbemerkt Dateien speichern (auch nicht in iCloud).
- Möglich: (a) automatische Sicherung in der eigenen Datenbank (Firebase, wie beim Teilen) mit Wiederherstellen-Code – schützt auch beim Handywechsel; (b) zusätzlich automatische Zwischenkopien auf dem Gerät (schützt vor Fehlern, nicht vor Handyverlust). Entschieden: (a) + (b), beides abschaltbar, mit Datenschutz-Hinweis.

### Notiz vom 21.11.2026 (abends): Produktinfos per Strichcode (nur festgehalten, noch nicht gebaut)

- Rico will Idee 4: Produktinfos aus Open Food Facts (frei, gratis, ohne Händler). Strichcode mit der Kamera scannen (oder Nummer eingeben) → Name, Marke, Menge, Nährwerte/Nutri-Score, Zutaten; Produkt mit einem Tipp auf die Liste. Später vergleichen.
- Hinweis: Nicht jedes Schweizer Produkt ist in der Datenbank; dann «nicht gefunden» und von Hand weiter. Abschaltbar wie alles.
- Entschieden: Scan-Knopf über 📷 beim Eingabefeld mit Wahl «Strichcode» oder «Ratgeber». Ein- und ausschaltbar (Sparte «Einkaufsliste», bei «Einfach» aus) und in Führung/Einstellungen erklärt (Wofür geeignet / Wenn es nicht klappt: Licht, Abstand, Nummer von Hand eingeben).

### Umgesetzt am 21.11. (abends): Rückgängig, automatische Sicherung, Strichcode

- «↩ Rückgängig» nach dem Löschen (Wischen oder «Löschen»), 4 Sekunden, Produkt kommt an die gleiche Stelle zurück.
- Daten und Datenschutz → «Automatische Sicherung»: Zwischenkopien auf dem Gerät (täglich, letzte 5, wiederherstellbar) und Sicherung in der eigenen Firebase-Datenbank (täglich, Wiederherstellen-Code, ohne KI-Schlüssel), «Sicherung mit Code holen». Beides abschaltbar, mit Datenschutz-Hinweis und «Wenn es nicht klappt». Firebase-Regeln in der Einrichtung um «backups» ergänzt. «Alle Daten löschen» löscht auch die Zwischenkopien.
- 🔎 Strichcode scannen (Sparte «Einkaufsliste», bei «Einfach» aus): 📷 → «Strichcode scannen» oder «Ratgeber fragen». Kamera, Foto oder Nummer von Hand; zeigt Name, Marke, Menge, Nutri-Score, Zutaten aus Open Food Facts; «＋ Auf die Liste». In Führungen erklärt.
- Nicht echt geprüft: Kamera-Scan auf dem iPhone (Safari hat keinen eingebauten Strichcode-Leser, darum wird ein Scanner aus dem Internet nachgeladen), echte Firebase-Sicherung.
- **Behoben am 22.11.:** Firebase-Sicherung schlug bei Rico fehl (Regeln kannten «backups» nicht). Sicherung liegt jetzt unter `lists/bak-<Code>`, die bestehenden Teilen-Regeln reichen, keine Änderung in Firebase nötig. Fehlermeldung nennt jetzt den Grund (Zugriff verweigert / Adresse falsch / kein Internet). Schalter-Zeilen umbrechen nicht mehr.
- 22.11.: Firebase-Sicherung auf Ricos iPhone mit echter Datenbank erfolgreich getestet. Hinweis: Neue Versionen kommen wegen GitHub-Zwischenspeicher bis zu 10 Minuten verspätet an (Umgesetzt 22.11.: Service Worker fragt bei eigenen Dateien still immer beim Server nach (`cache:"no-cache"`, `updateViaCache:"none"`, Cache `sebu-v2`); offline weiter aus dem Speicher.)

### Notiz vom 22.11.2026: Notfall-Produkt (nur festgehalten, noch nicht gebaut)

- Bei der Eingabe ein Notfall-Knopf (z. B. ❗), damit ein Produkt als «dringend» markiert wird.
- Dringende Produkte stehen **immer an erster Stelle** (vor jeder Sortierung, auch im Laden), fallen auf (rote Umrandung/Hintergrund) und haben **grössere Schrift**.
- Ideen dazu (Vorschlag, noch offen): dringend auch nachträglich per Antippen umschaltbar; dringend erscheint unabhängig vom zugeordneten Laden in jeder Liste; Hinweis beim Einkaufsende, falls Dringendes offen bleibt; ein- und ausschaltbar in der Sparte «Einkaufsliste».

### Umgesetzt am 22.11.: Notfall / dringend

- ❗ bei der Eingabe (vor ＋), im Bearbeiten und als rotes ❗ auf der Karte (Antippen nimmt es weg).
- Dringendes steht immer zuoberst, rot umrandet, grössere fette Schrift, in jedem Laden sichtbar.
- Beim Einkaufsende roter Hinweis «❗ Dringend noch offen: …» mit «Verstanden».
- Schalter in «Einkaufsliste» (bei «Einfach» aus), in App- und Einstellungen-Führung erklärt.

### Arbeitsregel (seit 22.11.2026)

- Alle neuen Funktionen und Einstellungen kommen automatisch in die Wegleitung (Führung durch App bzw. Einstellungen), mit «Wofür geeignet» und «Wenn es nicht klappt». Nachgetragen: «↩ Rückgängig» in der App-Führung (Schritt ✓).

### Notiz vom 22.11.2026: Mehr Symbole (nur festgehalten, noch nicht gebaut)

- Emoji-Auswahl für Kategorien und Produkte erweitern (heute ca. 90 in 5 Gruppen: Essen, Getränke, Haushalt, Tiere, Sonstiges).
- Neu/mehr: Obst & Gemüse, Brot & Backwaren, Fleisch & Fisch, Milchprodukte, Süsses & Snacks, Getränke, Drogerie & Hygiene, Baby, Haushalt & Putzen, Tiere, Baumarkt & Garten, Büro & Schule, Apotheke, Kleider, Freizeit. Mit Suchwörtern (Schweizerdeutsch inkl., z. B. «rüebli», «gipfeli»).
- Ergänzung: Deutlich mehr Gemüse und Früchte (z. B. Paprika, Gurke, Lauch, Zucchetti, Aubergine, Spinat, Salat, Pilze, Zwiebel, Knoblauch, Kürbis, Kiwi, Mango, Ananas, Melone, Kirschen, Pfirsich, Birne, Orange, Kokosnuss …).
- Suchfeld in der Auswahl bleibt (Rico findet es gut).
- **Automatisches Produkt-Symbol:** Steckt ein bekanntes Wort im Produktnamen, erscheint dessen Symbol, auch in zusammengesetzten Wörtern: «Paprikapulver» → 🫑, «Tomatensauce» → 🍅, «Erdbeerjoghurt» → 🍓. Von Hand änderbar, die App merkt sich die Wahl.

### Notiz vom 22.11.2026: Farbe pro Kategorie (nur festgehalten, noch nicht gebaut)

- Jede Kategorie kann eine eigene Farbe bekommen (Einstellungen → Kategorien, Farbpunkt antippen, Auswahl wie bei der Akzentfarbe).
- Vorschlag Anzeige: farbiger Streifen links an der Produktkarte und farbiger Rahmen ums Kategorie-Symbol; Standardfarben für die 14 Hauptkategorien vorgegeben, abschaltbar («Kategorie-Farben anzeigen»).
- Ergänzung: Farben frei selbst wählbar (Farbpalette plus eigener Farbwähler), nicht nur Vorgaben. Anzeige als farbiger Streifen links an der Karte (Vorschlag, noch nicht bestätigt).

### Umgesetzt am 22.11.: Mehr Symbole, automatisches Produkt-Symbol, Kategorie-Farben

- Symbol-Auswahl von ca. 90 auf über 200 Symbole in 16 Gruppen (Früchte, Gemüse, Brot & Backen, Milch & Eier, Fleisch & Fisch, Vorrat, Getränke, Drogerie, Baby, Haushalt, Tiere, Baumarkt & Garten, Büro & Schule, Apotheke, Kleider, Sonstiges), mit Suchwörtern.
- Automatisches Produkt-Symbol aus dem Namen, auch in zusammengesetzten Wörtern (Paprikapulver → 🫑). Eigenes Symbol pro Produkt wählbar, wird gemerkt, «Wieder automatisch» möglich; «Gelerntes löschen» setzt zurück.
- Kategorie-Farben: Standardfarben für die 14 Hauptkategorien, frei wählbar (Farbpunkt unter Kategorien), farbiger Streifen links an der Karte, Schalter «Kategorie-Farben» in «Einkaufsliste» (bei «Einfach» aus). In den Führungen erklärt.

### Notiz vom 23.11.2026: Produktzeilen schmaler (nur festgehalten, noch nicht gebaut)

- Rahmen/Zeile um die Produkte schmaler im Verhältnis zur Schrift (weniger Innenabstand, kleinere Knöpfe ☆ ✓ 🔥), damit mehr Produkte auf den Bildschirm passen.
- Vorschlag: Einstellung «Zeilenhöhe: Kompakt / Normal» unter Darstellung, Standard neu «Kompakt»; «Normal» für alle, die grosse Tippflächen brauchen.

- **Umgesetzt am 23.11.:** Darstellung → «Zeilenhöhe: Kompakt / Normal», Standard Kompakt (Zeile ca. 30 % niedriger, kleinere Knöpfe). In der Einstellungen-Führung erklärt.
- 23.11.: «Kompakt» nochmals enger (Zeile ca. 40 % niedriger als «Normal»), da Rico zu wenig Unterschied sah.

### Notiz vom 23.11.2026: Oberer Bereich aufräumen (nur festgehalten, noch nicht gebaut)

- Produktliste gefällt Rico. Oben wirkt es chaotisch.
- Knöpfe kürzer: «🛒 Start» statt «Einkauf starten», «📍 Laden» statt «Laden wählen».
- Vorschlag: alle vier Knöpfe in **einer** ruhigen Zeile (🛒 Start · 📍 Laden · 🔄 · 📷); darunter das Eingabefeld über die ganze Breite, die kleinen Knöpfe (Kategorie, Menge, 🏪, ❗, ＋) in einer Zeile darunter, wenn der Platz nicht reicht.
- Offen von vorher: Öle (Rapsöl, Olivenöl, Sonnenblumenöl …) als Symbol ergänzen (Rapsöl zeigte 🍅).

### Notiz vom 23.11.2026: Sprachsteuerung (nur festgehalten, noch nicht gebaut)

- Heute schon möglich: Mikrofon 🎤 der iPhone-Tastatur (Diktieren) im Eingabefeld.
- Idee: eigener 🎤-Knopf; man sagt «Milch, Brot und zwei Kilo Äpfel» → mehrere Produkte mit Mengen auf einmal auf der Liste. Safari unterstützt Spracherkennung (webkitSpeechRecognition), in der Homescreen-App nicht immer zuverlässig → Rückfall auf Tastatur-Diktat. Abschaltbar, in Führung erklären.

### Umgesetzt am 23.11.: Kopfzeile aufgeräumt, Sprache, Öle

- Kopfzeile in einer Zeile: «🛒 Start» · «📍 Laden» · 🔄 · 🎤 · 📷. Bei grosser Schrift steht das Eingabefeld allein über die ganze Breite, die kleinen Knöpfe darunter, ＋ rechts.
- 🎤 Sprache: «Milch, Brot und zwei Kilo Äpfel» → Liste zum Bestätigen, dann alle auf einmal hinzufügen (Mengen und Einheiten erkannt). Ohne Spracherkennung Hinweis auf das Tastatur-Mikrofon. Schalter in «Einkaufsliste» (bei «Einfach» aus), in der Führung erklärt.
- Öle (Rapsöl, Olivenöl, Sonnenblumenöl …) bekommen 🫗.
- Nicht echt geprüft: Spracherkennung in Safari/Homescreen-App auf dem iPhone.

### Notiz vom 23.11.2026: ＋ doppelt hoch (nur festgehalten, noch nicht gebaut)

- Wenn das Eingabefeld eine eigene Zeile hat: ＋ rechts in doppelter Höhe, von der Zeile «Produkt hinzufügen» bis zur Knopfzeile darunter (grosser, gut treffbarer Knopf).
- **Umgesetzt am 23.11.:** ＋ doppelt hoch rechts neben Eingabefeld und Knopfzeile (Grid, `--n` = Anzahl kleiner Knöpfe), Kopfzeile wieder sicher einzeilig.

### Notiz vom 23.11.2026: Nur Symbole + Erklärung beim Gedrückthalten (nur festgehalten, noch nicht gebaut)

- Alle kleinen Knöpfe nur mit Symbol (ohne Text).
- 2 Sekunden auf einem Knopf bleiben → kurze Erklärung erscheint, wofür er ist (z. B. «🛒 Einkauf starten: Die App lernt deine Reihenfolge im Laden»). Gilt für alle Symbol-Knöpfe (🛒 📍 🔄 🎤 📷 🏪 ❗ ☆ ✓ 🔥 …). Achtung: 🔥 hat heute schon langes Drücken (Aktionen) – abklären.
- Offen: Ob auch «🛒 Start» und «📍 Laden» nur noch Symbol sein sollen (Vorschlag: ja). In der Führung erwähnen.

### Umgesetzt am 23.11.: Nur Symbole, Erklärung beim Gedrückthalten

- Alle kleinen Knöpfe nur mit Symbol, auch 🛒 und 📍 (Text wieder einschaltbar: Darstellung → «Knöpfe mit Text»).
- 2 Sekunden auf einem Knopf bleiben zeigt, wofür er ist; der Knopf wird dabei nicht ausgelöst. Abschaltbar: Darstellung → «Erklärung beim Gedrückthalten». 🔥 behält sein eigenes langes Drücken (Aktionen).
- In App- und Einstellungen-Führung erklärt.

### Notiz vom 23.11.2026: 🎤 vor das Eingabefeld (nur festgehalten, noch nicht gebaut)

- 🎤 aus der Kopfzeile nehmen und direkt vor «Produkt hinzufügen» setzen (in der Eingabezeile).
- **Umgesetzt am 23.11.:** 🎤 steht jetzt direkt vor «Produkt hinzufügen»; Eingabefeld bekommt schon ab normaler Schrift eine eigene Zeile (Schwelle 24).

### Notiz vom 23.11.2026: Schriftgrösse mit − / Wert / + (nur festgehalten, noch nicht gebaut)

- Beim Schieberegler sieht man die Grösse beim Verschieben nicht (Finger deckt ab).
- Neu: Knopf «−», dazwischen gross die aktuelle Grösse (z. B. «22 px»), Knopf «+». Gilt in der Begrüssung und unter Darstellung; Vorschau-Zeile ändert sich sofort. Regler evtl. zusätzlich behalten.
- **Umgesetzt am 23.11.:** Schriftgrösse nur noch mit «−», Anzeige «xx px», «+» (Begrüssung und Darstellung), Schieberegler entfernt; Führung angepasst.
- 23.11.: «−»/«+» grösser (1,3-fache Knopfhöhe) und grün umrandet wie die Eingabe-Knöpfe.

### Notiz vom 23.11.2026: Spracheingabe verbessern (nur festgehalten, noch nicht gebaut)

- Rico sprach «Brot und 1 Stk und 1 kg stopp» → nur «Brot» kam heraus (Mengen ohne Produkt werden verworfen).
- Verbessern: Menge auch **nach** dem Produkt verstehen («Brot 1 Stück», «Mehl ein Kilo»); Teil nur mit Menge an das vorherige Produkt hängen («Brot und 1 Stück» → Brot 1 Stk.); Füllwörter wie «stopp», «fertig», «bitte», «noch» ignorieren; in der Bestätigung Menge/Produkt antippen und korrigieren können. Hinweis-Beispiel im Sheet zeigen.
- Später evtl.: Befehle («Milch abhaken», «Einkauf starten»).
- **Umgesetzt am 23.11.:** Spracheingabe versteht Mengen vor und nach dem Produkt («Brot 1 Stück», «Mehl ein Kilo»), hängt reine Mengen an das Produkt davor, ignoriert «stopp/fertig/bitte»; in der Bestätigung Name, Menge, Einheit änderbar und Zeilen entfernbar. Test t18.

### Notiz vom 23.11.2026: Kategorie-Auswahl übersichtlicher, mehr Kategorien (nur festgehalten, noch nicht gebaut)

- Kategorie-Auswahl (beim Produkt) so übersichtlich wie die Liste unter Einstellungen → Kategorien: untereinander, eine Hauptkategorie pro Zeile mit grossem Symbol, Unterkategorien eingerückt darunter (aufklappbar). Grösser, gut lesbar.
- Mehr vordefinierte Kategorien und Unterkategorien. **Asia fehlt komplett** (neu z. B. «Internationale Küche»: Asia, Mexiko/Tex-Mex, Italien, Orient, Indien).
- Orientierung an einer gängigen Einteilung: Rubriken der Onlineshops von Migros/Coop (Früchte & Gemüse, Brot & Backwaren, Milchprodukte & Eier, Fleisch & Fisch, Vorräte, Süsses & Salziges, Getränke, Tiefkühl, Fertiggerichte, Internationale Küche, Bio/Vegi/Vegan, Drogerie & Kosmetik, Haushalt, Baby, Tiere …); offizieller Standard wäre GS1 GPC (für den Alltag zu fein). Bestehende eigene Anpassungen dürfen nicht verloren gehen.
- **Ergänzung: Automatische Kategorie noch besser** (weniger suchen):
  - Viel mehr Stichwörter (heute ca. 400), inkl. Asia (Sojasauce, Kokosmilch, Reisnudeln, Currypaste, Tofu …), Bio/Vegan, Fertiggerichte, Schweizer Marken und Eigenmarken (Rivella, Ovomaltine, Aromat, Cailler, Zweifel …).
  - Bei zusammengesetzten Wörtern zählt für die Kategorie das **Grundwort am Ende** (Erdbeer**joghurt** → Joghurt, Paprika**pulver** → Gewürze), beim Symbol bleibt das erste Wort (🍓, 🫑).
  - Einzahl/Mehrzahl und Tippfehler toleranter; Rückfall über das erkannte Symbol (🫑 → Gemüse).
  - Gescannte Produkte: Kategorie aus Open Food Facts übernehmen.
  - Bleibt: Korrekturen werden gelernt und haben Vorrang.

### Umgesetzt am 23.11.: Mehr Kategorien, bessere Auto-Kategorie, neue Kategorie-Auswahl

- 4 neue Hauptkategorien (Internationale Küche mit Asia/Mexiko/Italien/Orient/Indien, Bio/Vegi/Vegan, Fertiggerichte & Convenience, Non-Food) und über 40 neue Unterkategorien (z. B. Gewürze, Öl & Essig, Hülsenfrüchte, Milchalternativen, Windeln, Erste Hilfe). Bestehende Nutzer bekommen sie automatisch dazu, eigene Anpassungen bleiben.
- Hunderte neue Stichwörter (inkl. Schweizer Marken). Grundwort am Ende entscheidet (Erdbeerjoghurt → Joghurt), Einzahl/Mehrzahl toleranter, Rückfall über das Symbol, Strichcode übernimmt Kategorie von Open Food Facts.
- Kategorie-Auswahl: grosse Zeilen untereinander mit Symbol und Farbe, Suche oben, Unterkategorien mit ▸ aufklappbar, aktuelle Kategorie markiert.

### Notiz vom 23.11.2026: Ähnliche Produkte nacheinander (nur festgehalten, noch nicht gebaut)

- Ziel: Ähnliche Produkte stehen in der Liste direkt nacheinander. Rico weiss z. B. nicht, wohin Essig gehört.
- Heute: Liste ist nach Haupt- und Unterkategorie sortiert; Essig → «Öl & Essig» in der Hauptkategorie «Teigwaren, Reis & Konserven» (Name passt schlecht).
- Vorschlag: Hauptkategorie umbenennen in **«Vorräte»** (Teigwaren, Reis, Konserven, Hülsenfrüchte, Öl & Essig, Gewürze, Saucen, Konfitüre, Müesli); innerhalb einer Unterkategorie alphabetisch sortieren (Olivenöl neben Rapsöl, Essig daneben); beim Gedrückthalten auf dem Kategorie-Symbol zeigen «gehört zu: Vorräte › Öl & Essig».
- Ergänzung: **«Frühstück»** als eigene Hauptkategorie (Müesli & Flocken, Konfitüre & Honig, Brotaufstrich), herausgelöst aus Vorräte; Unterkategorien in «Vorräte» nach typischer Ladenordnung (Teigwaren & Reis, Konserven, Hülsenfrüchte, Saucen, Öl & Essig, Gewürze). Echte Ladenreihenfolge lernt die App weiterhin mit «Einkauf starten».

- **Umgesetzt am 23.11.:** Hauptkategorie heisst «Vorräte» (Unterkategorien in Ladenordnung), neue Hauptkategorie «Frühstück» (Müesli & Flocken, Konfitüre & Honig, Brotaufstrich; bestehende Produkte automatisch verschoben), innerhalb einer Unterkategorie alphabetisch, Gedrückthalten aufs Produkt-Symbol zeigt «gehört zu …».

### Notiz vom 23.11.2026: Menü-Knopf auf Höhe der Anrede (nur festgehalten, noch nicht gebaut)

- ☰ nicht mehr neben dem Titel, sondern rechts auf der Zeile «Hallo Rico». Ohne Namen trotzdem eine Zeile mit ☰ rechts.
- **Umgesetzt am 23.11.:** ☰ steht rechts auf der Zeile «Hallo Rico» (Klasse `hrow`, in jeder Ansicht; Anrede nur in der Liste).
- **Umgesetzt am 23.11.:** Hinweis «Zum Löschen nach links wischen» verschwindet nach 3× Wischen (`S.set.swipeN`), «Wieder anzeigen» unter Darstellung. «Letzte Produkte»: Anzahl und Sortierung nur noch in den Einstellungen (nicht mehr in der Liste). Führung angepasst.
- **Umgesetzt am 24.11.:** Aktionshinweis oben hat ✕; blendet ihn für heute aus (`S.dismiss`, Schlüssel mit Datum und Inhalt), bei neuer Aktion erscheint er wieder. In der Führung erklärt.
- 24.11. korrigiert: Aktionshinweis erscheint bei jedem Öffnen der App; ✕ blendet ihn nur bis zum nächsten Öffnen aus (`dealHid`, wird beim Wechsel in den Hintergrund zurückgesetzt).
- 24.11.: ✕ beim Aktionshinweis grösser und immer rechts neben dem Text.

### Arbeitsregel (seit 24.11.2026)

- Bei unklarer Definition immer nachfragen, bevor gebaut wird – nicht raten (Anlass: ✕ beim Aktionshinweis zuerst «für heute» statt «bis zum nächsten Öffnen» gebaut).
- 24.11.: Aktionshinweis ohne Klammer und ohne «Beispiel»: «Butter Aldi −29%».

### Notiz vom 24.11.2026: Echte Aktionen aus dem Internet (nur festgehalten, noch nicht gebaut)

- Rico möchte echte Aktionen aus dem Internet statt Beispieldaten.
- Grenzen: Migros/Coop/Aldi/Lidl haben keine offene Schnittstelle; Aktionsportale (z. B. aktionis.ch, profital.ch) automatisch auslesen verstösst meist gegen deren Nutzungsbedingungen und wird vom Browser blockiert (bräuchte eigenen Server). Rechtliche Prüfung war zurückgestellt.
- Machbar ohne Server: (a) 🔥 «Aktionen im Internet suchen» über den KI-Ratgeber mit Websuche (eigener Schlüssel, auf Knopfdruck, Ergebnis mit Quelle und Datum, nur als Hinweis); (b) Link «Aktionen ansehen» zu den offiziellen Aktionsseiten der Händler; (c) Aktionsschild fotografieren (gibt es schon).
- Offen: Beispiel-Aktionen nicht mehr als Hinweis oben zeigen (Vorschlag), weil «Butter Aldi −29%» ohne «Beispiel» echt wirkt.
- **Entschieden 24.11.:** (1) Links «Aktionen ansehen» zu den offiziellen Aktionsseiten von Migros, Coop, Aldi, Lidl (gratis); (2) Beispiel-Aktionen nicht mehr als Hinweis oben zeigen (nur unter «Aktionen», markiert). KI-Suche (ca. 1–4 Rappen pro Suche, eigener Schlüssel) später, falls gewünscht. Noch nicht gebaut.
- **Umgesetzt am 24.11.:** Beispiel-Aktionen erscheinen nicht mehr als Hinweis oben (nur echte, z. B. fotografierte). Unter «Aktionen» neu «Aktionen der Händler ansehen»: Migros, Coop, Denner, Aldi, Lidl, Volg, Spar als Links (Google-Suche «Aktionen <Händler> Schweiz diese Woche», weil die genauen Händler-Adressen hier nicht prüfbar waren). In der Führung erklärt.
- 24.11.: Coop-Knopf führt direkt auf https://www.coop.ch/de/aktionen/aktuelle-aktionen/c/m_1011 (von Rico geliefert, Tracking-Teil entfernt). Weitere direkte Adressen in `DLINK` eintragen.
- 24.11.: Migros-Knopf direkt auf https://www.migros.ch/de/offers/home.
- 24.11.: Denner-Knopf direkt auf https://www.denner.ch/de/aktionen/aktuelle-aktionen.
- 24.11.: Aldi-Knopf direkt auf https://www.aldi-suisse.ch/de/aktionen-und-angebote.
- 24.11.: Volg-Knopf direkt auf https://www.volg.ch/sortiment/wochenaktionen/. Lidl: Startseite https://www.lidl.ch/de-CH/ (von Rico bestätigt). Spar: https://www.spar.ch/aktuelles/angebote. Alle 7 Händler direkt verlinkt (Tracking-Teile entfernt).
- 24.11.: Knöpfe Aligro und Otto's ergänzt (vorerst über Internetsuche, bis Rico die direkten Adressen schickt).

### Notiz vom 24.11.2026: KI-Aktionssuche als weitere Option (nur festgehalten, noch nicht gebaut)

- Zusätzlich zu den Händler-Links: Knopf «🔎 Aktionen für meine Liste suchen» – die KI (eigener Anthropic-Schlüssel, Websuche) sucht für die 🔥-Produkte der Liste aktuelle Aktionen bei den eingeschalteten Ketten und zeigt Treffer mit Händler, Preis/Rabatt, Gültigkeit und Quelle. Nur auf Knopfdruck, Kosten ca. 1–4 Rappen pro Suche (Hinweis vor dem ersten Mal). Ergebnisse als «aus dem Internet, ohne Gewähr» markiert; abschaltbar; in der Führung erklären.
- Die App liest Händlerseiten weiterhin nicht selbst aus (technisch/rechtlich nicht möglich ohne Server bzw. Zustimmung).
- 24.11.: Aligro-Knopf direkt auf https://www.aligro.ch/de/dokumente/prospekte (Prospekte).
- 24.11.: Otto's-Knopf direkt auf https://www.ottos.ch/de/aktionen/c/m_1000. Alle 9 Händler direkt verlinkt.

### Notiz vom 24.11.2026: Drehräder Menge/Einheit grösser + Vibration pro Schritt (nur festgehalten, noch nicht gebaut)

- Drehräder für Menge und Einheit grösser (höhere Zeilen, grössere Schrift), damit man schnell und präzise drehen kann; jede Stufe rastet sauber ein.
- Bei jedem Schritt eine gleich kurze Vibration. Achtung: Safari auf dem iPhone unterstützt Vibration aus Web-Apps nicht (navigator.vibrate fehlt) – auf Android geht es. Mögliche Alternative auf dem iPhone: kurzer, leiser Klick-Ton pro Schritt (abschaltbar) und deutliches Aufleuchten der gewählten Zahl.
- Entschieden: Klick-Ton pro Schritt auf iPhone **und** Android (abschaltbar); Vorschlag zusätzlich Vibration auf Android, wo möglich.
- **Umgesetzt am 24.11.:** Drehräder grösser (ca. 1,5-fach, grössere Schrift, gewählte Zahl fett und hinterlegt, jede Stufe rastet ein); Klick-Ton bei jedem Schritt auf iPhone und Android, auf Android zusätzlich kurze Vibration; abschaltbar unter «Favoriten und Letzte Produkte» → «Klick beim Drehrad». In der Führung erklärt. Hinweis: iPhone-Stummschalter macht den Klick stumm.

### Entscheid 24.11.2026: Kein automatisches Auslesen von Händlerseiten

- Kein Scraping (auch nicht «nur privat»): verstösst gegen Nutzungsbedingungen, wäre für die Händler sichtbar und wird blockiert, wackelig, und passt nicht zum fairen Brief an Migros/Coop. Keine Tarnung von Abrufen.
- Stattdessen: Händler-Links (gebaut), KI-Suche auf Knopfdruck (festgehalten), Zugang über den Brief an die Händler.
- **Behoben 24.11.:** 🔥-Farbe und «immer»-Anzeige rechnen nur noch mit echten Aktionen (`realDeals`), nicht mit Beispieldaten (Butter war fälschlich grün).
- **Umgesetzt am 24.11.:** Die 4 Knöpfe (🛒 📍 🔄 📷) stehen neben «Hallo …», wenn sie in die Zeile passen (`barUp()` misst nach dem Zeichnen), sonst in eigener Zeile darunter.
- **Umgesetzt am 24.11.:** Mikrofon-Beispiel «Brot 1 Stück und Mehl 1 Kilo – stopp»; «stopp» beendet das Zuhören sofort (alles danach wird ignoriert), sonst endet es nach einer Pause (continuous + interimResults). Führung angepasst.

### Notiz vom 24.11.2026: Menü-Knopf und grüne Umrandung (nur festgehalten, noch nicht gebaut)

- ☰ ist kleiner als die anderen Knöpfe → gleich gross machen.
- «Die grüne Umrandung könnte mehr auffallen» – welche genau, ist noch zu klären (Vorschlag: Rahmen um die Symbole der Produkte und das Kategorie-Feld, im dunklen Design kaum sichtbar → heller Neon-Grün statt Dunkelgrün).
- **Umgesetzt am 24.11.:** ☰ gleich gross wie die Kopf-Knöpfe (1,4-fache Breite, grösseres Symbol); im dunklen Design sind die Rahmen um Produkt-Symbole und das Kategorie-Feld in der Akzentfarbe (Neon-Grün) statt Dunkelgrün.
- 24.11.: Neon-Rahmen im dunklen Design eine Stufe dezenter (62 % Akzentfarbe), übrige Rahmen (--line) etwas heller (#3a4c46); ☰ wieder schmaler (1,15-fache Breite).
- 24.11.: Menü-Knopf zeigt drei fette Punkte untereinander (⋮) statt ☰, schmal, auf gleicher Höhe wie die Kopf-Knöpfe (Ausrichtung behoben). Texte in Führung/Hilfe angepasst.

### Notiz vom 24.11.2026: Antwort-Seite für den Händler-Brief (nur festgehalten, noch nicht gebaut)

- Kleine Seite im sEBU-Design auf GitHub Pages (z. B. `antwort.html?an=Migros`), nicht verlinkt, speichert nichts.
- Pro Zeile Ja/Nein antippen (gewählter Knopf mit ✓): Aktionsdaten, Produktdaten, Subito-Schnittstelle, persönliche Vorstellung; Feld für Bemerkungen.
- «Senden» öffnet eine einzige E-Mail (mailto) an Rico mit der Zusammenfassung, z. B. «Aktionsdaten: Ja · Produktdaten: Nein · …». Die Mail geht aus dem Mailprogramm des Händlers → geringes Spam-Risiko.
- Der Knopf «Antwort senden» in den PDFs zeigt dann auf diese Seite.
- **Umgesetzt am 24.11.:** `antwort.html` gebaut (Ja/Nein mit ✓, Name/Funktion und Bemerkungen freiwillig, Senden erst wenn alle Zeilen gewählt). PDFs verlinken «Antwort senden» auf https://schubiger-rico.github.io/smartshop-schweiz/antwort.html?an=Migros.
- 24.11.: Antwort-Seite: grosser grüner Ja-Knopf, rotes Nein, gewählte Antwort mit ✓ (andere blass), Tipp «Der grüne Knopf ist leichter zu treffen 😉» jetzt hier statt im PDF. PDFs: Ja/Nein gleich gross, Nein rot, Knopf heisst «✉️ Antworten».
- 24.11.: Coop-Versionen der beiden PDFs (Passabene, antwort.html?an=Coop); Antwort-Seite zeigt je nach Händler Subito/Passabene.

### Notiz vom 25.11.2026: Erinnerung an Produkte für andere Läden (nur festgehalten, noch nicht gebaut)

- Problem: In der Migros einkaufen, aber für Coop ist noch etwas eingeschrieben → nicht vergessen.
- Erinnerung wählbar, **Mehrfachauswahl**: bei jedem Öffnen der App · vor dem Einkaufen (beim Start) · nach dem Einkaufen (beim Ende, gibt es schon als «Noch offen») · «Dauer» = dauernd sichtbar oben in der Liste, bis das Produkt gekauft (abgehakt) ist.
- Einstellbar: allgemein in den Einstellungen **und** beim Zuordnen eines Produkts zu einem Laden als Abfrage (pro Produkt).
- Abschaltbar, in der Führung erklären.

### Notiz vom 25.11.2026: «Neu in sEBU» beim Öffnen (nur festgehalten, noch nicht gebaut)

- Nach einer Aktualisierung erscheint beim Öffnen einmal eine kurze Info «Neu in sEBU» – nur **neue Funktionen**, keine Design-Änderungen.
- Pro Neuheit ein Satz und ein Knopf «Kurz zeigen» (Mini-Führung zu genau dieser Funktion, freiwillig); dazu «OK» / «Später».
- Abschaltbar in den Einstellungen; ältere Neuheiten unter Einstellungen → Einführung nachlesbar.
- Arbeitsregel dazu: Bei jeder neuen Funktion einen Eintrag in die Neuheiten-Liste aufnehmen (wie bei der Wegleitung).

### Umgesetzt am 25.11.: Erinnerung an andere Läden, Neu in sEBU

- Erinnerung an Produkte für andere Läden: bei jedem Öffnen, vor dem Einkaufen (🛒), nach dem Einkaufen («Noch offen»), dauernd bis gekauft – Mehrfachauswahl unter Einstellungen → Einkaufsliste; beim Zuordnen eines Ladens fragt sEBU pro Produkt (abschaltbar). Hinweis oben mit 🧭 und ✕ (bei «dauernd» ohne ✕). Standard: vor und nach dem Einkaufen.
- «Neu in sEBU»: ruhige Zeile oben nach Aktualisierungen («Ansehen» / ✕), Liste der neuen Funktionen mit «Kurz zeigen» (Mini-Führung). Abschaltbar und nachlesbar unter Einstellungen → Einführung. Arbeitsregel: jede neue Funktion in `NEWS` aufnehmen.

### Notiz vom 25.11.2026: Produktfoto beim Aufschreiben (nur festgehalten, noch nicht gebaut)

- Beim Aufschreiben (und nachträglich beim Bearbeiten) ein Foto vom Produkt machen, damit man sicher das richtige kauft (z. B. genau dieses Mehl, diese Marke).
- Vorschlag: kleines Vorschaubild statt Symbol in der Produktzeile, Antippen zeigt es gross; Foto wird verkleinert gespeichert (Speicher auf dem Handy ist begrenzt); beim Teilen der Liste optional mitsenden; bleibt beim Produkt (auch in Favoriten/Letzte Produkte). Abschaltbar, in Führung erklären.
- Entschieden: Vorschaubild ersetzt das Symbol in der Zeile (Antippen = gross), das Produkt **bleibt aber in seiner Kategorie** (Farbstreifen, Sortierung, Kategorie ändern wie bisher).
- **Umgesetzt am 25.11.:** Produktfoto: 📸 bei der Eingabe und beim Bearbeiten, Foto ersetzt das Symbol (auch in Favoriten/Letzte Produkte), Antippen zeigt es gross (ersetzen/entfernen/Kategorie ändern), Kategorie bleibt. Gespeichert beim Produktnamen, verkleinert. Schalter «Produktfoto» in Einkaufsliste (bei «Einfach» aus). In Führung und «Neu in sEBU» aufgenommen. Fotos werden beim Teilen der Liste nicht mitgeschickt.

### Notiz vom 25.11.2026: Eigene Läden automatisch erkennen und Produkte zeigen (nur festgehalten, noch nicht gebaut)

- Rico: Wenn ich in einem selbst eingegebenen Laden bin (z. B. Hofladen, Metzger), sollen die dafür gespeicherten Produkte automatisch erscheinen.
- Heute: klappt nur, wenn der Laden unter Einstellungen → Filialen als «eigener Laden» mit Standort gespeichert ist («Hier speichern») und die Filialerkennung eingeschaltet ist. Von Hand getippte Ladennamen (Freitext bei 🏪) haben keinen Standort.
- Vorschlag: Bei einem getippten Ladennamen ohne Standort fragt sEBU später einmal «Bist du gerade bei ‹Metzgerei Müller›? Standort speichern» (ein Tipp) – danach erkennt sEBU den Laden automatisch und zeigt die Produkte oben mit Hinweis «📍 Metzgerei Müller – 3 Produkte».
- Ergänzung: Ortung für einen eingetippten Laden muss **jederzeit nachträglich** aktivierbar sein: bei jedem Laden ohne Standort (unter «Läden» und Einstellungen → Filialen) ein Knopf «📍 Hier bin ich – Standort speichern»; danach automatische Erkennung. Die Frage beim Öffnen ist nur ein zusätzlicher Hinweis (abschaltbar).

### Notiz vom 25.11.2026: Aktuellen Preis notieren (nur festgehalten, noch nicht gebaut)

- Möglichkeit, den aktuellen Preis eines Produkts zu notieren.
- Vorschlag (offen): Preisfeld «CHF» beim Bearbeiten; Preis wird mit Laden und Datum gespeichert (beim Produktnamen, wie die Fotos); in der Zeile klein «zuletzt 2.40 (Coop)»; Verlauf der Preise, später Vergleich zwischen Läden. Abschaltbar, in Führung und «Neu in sEBU».
- Entschieden: Preis eingeben **beim Abhaken** (kurze freiwillige Frage «Preis?») **und** beim nachträglichen Bearbeiten; in den Einstellungen wählbar (beim Abhaken fragen: ja/nein; Preisfeld beim Bearbeiten: ja/nein).

### Notiz vom 25.11.2026: «Heute nicht» beim Hinweis «Heute noch» (nur festgehalten, noch nicht gebaut)

- Der Hinweis «Heute noch: … (Aligro)» braucht einen Knopf «Heute nicht», der ihn für den Rest des Tages ausblendet (nervt sonst am gleichen Tag). Am nächsten Tag nicht mehr «heute» (Produkt bleibt normal in der Liste unter seinem Laden).
- Ergänzung 25.11.: «🔔 Erinnerung beim Wegfahren» umbauen zu «🔔 Nach dem Einkaufen erinnern»: sEBU merkt sich die Produkte und erinnert selbst nochmals, wenn der nächste Einkauf beendet wird (⏹) – ohne iPhone-Erinnerungen-App (Kurzbefehl-Variante bleibt optional).

### Umgesetzt am 25.11.: Heute nicht, Nach dem Einkaufen erinnern, Standort eigene Läden, Preise

- «Heute noch»-Hinweis mit «Heute nicht» (für den Rest des Tages weg).
- 🔔 heisst jetzt «Nach dem Einkaufen erinnern»: sEBU merkt sich die Produkte und erinnert beim Beenden des nächsten Einkaufs (Verstanden / Nicht mehr erinnern). iPhone-Erinnerung beim Wegfahren bleibt wählbar (Einstellungen → Einkaufsliste → Erinnerung).
- Eingetippte Läden ohne Standort: «📍 Hier bin ich – Standort speichern» unter Läden und Einstellungen → Filialen; Frage beim Öffnen (abschaltbar, pro Laden «Nicht fragen»).
- Preise: Frage beim Abhaken (Standard aus) und Preisfeld beim Bearbeiten (Standard an), wählbar unter Preise und Alarme; Zeile zeigt «💰 Preis (Laden)»; Schalter «Preise notieren» in Einkaufsliste.
- Alles in Führung und «Neu in sEBU» (n09–n11).

### Notiz vom 25.11.2026: Drehräder waagrecht, Händigkeit wählbar (nur festgehalten, noch nicht gebaut)

- Drehräder für Menge und Einheit **waagrecht** (nach links/rechts wischen) statt senkrecht – mit dem rechten Daumen einfacher.
- Wählbar machen: **Links**, **Rechts** oder **«zwei an Tipper»** (Bedeutung noch zu klären, vermutlich: mit beiden Daumen bedienen). Vermutete Wirkung: Bedienelemente auf die Daumen-Seite legen.
- **Umgesetzt am 25.11.:** Drehräder waagrecht (nach links/rechts wischen), Einstellung «Drehräder für»: Rechte Hand (Standard) / Linke Hand / Beide Daumen (unter Favoriten und Letzte Produkte). Klick pro Schritt bleibt. In Führung und «Neu in sEBU» (n12).
- Umgesetzt 25.11.: Begrüssung beginnt fett mit «Wer das volle Potenzial von sEBU ausschöpfen möchte, geht am besten die Führung durch.»
- Notiz 25.11.: Beim 📍 «Laden wählen» zusätzlich «＋ Neuer Laden hier»: Name eintippen, Standort wird sofort gespeichert (eigener Laden) und dieser Laden gewählt. Ebenso bei eingetippten Läden ohne Standort direkt dort «📍 Hier bin ich». Noch nicht gebaut.
- **Umgesetzt am 25.11.:** 📍 «Laden wählen» hat «＋ Neuer Laden hier» (Name eintippen → Standort gespeichert, Laden sofort gewählt). Standort: keine automatische Frage mehr beim Öffnen, solange Safari ihn nicht erlaubt hat; vor der ersten Safari-Frage kurze Erklärung («bitte Erlauben»); ist er gesperrt, zeigt sEBU eine Anleitung mit den iPhone-Einstellungen. In Führung und «Neu in sEBU» (n13).
- 25.11.: Standort-Hilfe um den Schritt «Einstellungen → Apps → Safari → Standort → Fragen/Erlauben» ergänzt (war bei Rico die entscheidende Sperre).

- 25.11.2026: Drehräder bei «Rechte Hand» ganz an den rechten Rand (Breite 62 %, Beschriftung rechtsbündig), damit der rechte Daumen von rechts nach links wischt; «Linke Hand» gespiegelt.

### Notiz vom 25.11.2026: Einkaufslisten, Schnellstart-Knopf, kurze Begrüssung (nur festgehalten, noch nicht gebaut)
- **Mehrere Einkaufslisten:** neu unter Einstellungen «Einkaufslisten». Standardliste heisst «Allgemein». Statt Produkte einzeln einem Laden zuzuordnen (z. B. Aligro), legt man eine Liste «Aligro» an und schreibt alles dort hinein. Die Liste holt man von Hand hervor oder sie erscheint automatisch über den Standort.
- **Schnellstart-Knopf:** frei wählbare Funktion aus dem Menü nach vorne holen.
- **Begrüssung «Hallo Rico»:** nur kurz, dafür gross anzeigen. Je nach Tageszeit (z. B. «Guten Morgen»), gern auch witzig. Ganz abschaltbar. Der frei gewordene Platz ist für den Schnellstart-Knopf.
- **Umgesetzt am 25.11.:** Mehrere Einkaufslisten, zusätzlich zur bisherigen Zuordnung pro Produkt. Einstellungen → «Einkaufslisten»: Liste anlegen, umbenennen, Laden wählen, löschen (Produkte kommen nach «Allgemein»). Über der Liste wechselt man per Knopf (erst ab 2 Listen sichtbar), ❗ Dringendes steht in jeder Liste. Mit Laden öffnet sich die Liste dort von selbst (abschaltbar) und springt nach dem Einkauf zurück zu «Allgemein». In Führung, Hilfe und «Neu in sEBU» (n14). Schnellstart-Knopf und Begrüssung noch offen.
- Notiz 25.11.: Schnellstart-Knopf steht in der Kopfzeile vor dem Einkaufswagen 🛒. Anzahl (1 oder mehrere) noch offen.
- **Umgesetzt am 25.11.:** Schnellstart-Knopf (ein Knopf) vor dem Einkaufswagen 🛒; Bereich wählbar unter Einstellungen → Einkaufsliste → «Schnellstart-Knopf» (Standard Aus). In Führung, Hilfe und «Neu in sEBU» (n15). Begrüssung (kurz, gross, Tageszeit) noch offen.
- Notiz 25.11.: Begrüssung darf witzig sein (sEBU soll Spass machen), passend zur Tageszeit. Dauer noch offen (Vorschlag 3 s).
- Notiz 25.11.: Begrüssung 3 s beim Öffnen (bestätigt). Witzige Sprüche je Tageszeit, innerhalb eines Monats keine Wiederholung.
- **Umgesetzt am 25.11.:** Begrüssung beim Öffnen 3 s gross, je Tageszeit 31 witzige Sprüche (pro Tag einer, kein Spruch doppelt im Monat), Antippen schliesst. Darstellung → «Begrüssung»: Witzig / Kurz / Aus. Das dauerhafte «Hallo Rico» ist weg, die Kopf-Knöpfe haben dort Platz. In Führung und «Neu in sEBU» (n16).
- 25.11.: «Einkaufslisten» in den Einstellungen ganz nach oben verschoben (vor Profil), auch in der Einstellungen-Führung.
- 25.11.: Korrektur: «Zwei Stufen nach oben» hiess: «📋 Einkaufslisten» direkt im Menü ⋮ unter «Einkaufsliste» (öffnet die Listen-Verwaltung). Einstellungen-Sparte wieder am alten Platz. Auch in der Führung und als Schnellstart wählbar.
- 25.11.: Listen-Leiste «Allgemein/Aligro» über der Eingabe entfernt (wirkte überladen). Ist der Schnellstart auf «Einkaufslisten» gestellt, steht neben 📋 klein die aktive Liste; Antippen öffnet die Auswahl. Unter Menü → Einkaufslisten pro Liste «Wählen»/«✓ Aktiv».

### Notiz vom 25.11.2026: Suche bei «Wo kaufst du das?» (nur festgehalten, noch nicht gebaut)
- Im Sheet «Wo kaufst du das?» (🏪 beim Produkt) ein Suchfeld, um vorhandene Geschäfte schneller zu finden.
- Überschrift «Lebensmittel-Läden» umbenennen in «Geschäfte».
- Suchfeld ganz oben, filtert schon beim Tippen (bestätigt). Menüpunkt «Läden» ebenfalls in «Geschäfte» umbenennen.
- **Umgesetzt am 25.11.:** «Wo kaufst du das?» mit Suchfeld oben (filtert beim Tippen nach Wortanfang), Überschrift «Geschäfte»; eingetippte Geschäfte wie Aligro erscheinen jetzt auch als Auswahl. Menüpunkt «Läden» heisst «Geschäfte» (nur Menüpunkt und Seitentitel). In Führung und «Neu in sEBU» (n17).
- 25.11.: Begrüssung neu 4 Sekunden statt 3.
- 25.11.: Letzte Produkte: Knopf «Zurückholen» ersetzt durch runden ↩-Knopf (Erklärung beim Gedrückthalten).
- 26.11.: 🛒 und 📍 in der Kopfzeile schmal (quadratisch wie 🔄, ausser mit «Knöpfe mit Text»), Listen-Knopf etwas kompakter – so passen die Knöpfe wieder auf die Zeile von ⋮.
- 26.11.: Dunkles Design: Rahmen von Knöpfen und Produkten heller grün (--line #55866a statt #3a4c46), Symbol-Rahmen 80 % Neon statt 62 %.
- 26.11.: Rahmen noch heller: --line #6fae86, Symbol-Rahmen 92 % Neon.
- Notiz 26.11.: Beim Begrüssungs-Spruch auch die dringenden Produkte ❗ rot anzeigen, mit ✕ zum Schliessen. Noch offen: bleibt die Anzeige dann bis ✕ stehen?
- **Umgesetzt am 26.11.:** Dringende ❗ Produkte erscheinen rot unter dem Begrüssungs-Spruch; dann bleibt die Anzeige stehen, bis man ✕ tippt. Ohne Dringendes wie bisher 4 s. In Führung und «Neu in sEBU» (n18).

### Notiz vom 26.11.2026: Zahl auf dem App-Symbol (nur festgehalten, noch nicht gebaut)
- Auf dem sEBU-Symbol am Homescreen die Anzahl dringender ❗ Produkte anzeigen, wie bei E-Mails (Badging API `navigator.setAppBadge`).
- iPhone: nur als Homescreen-App, ab iOS 16.4, Mitteilungen müssen einmal erlaubt werden (sEBU schickt trotzdem keine). Zahl wird aktualisiert, wenn sEBU offen ist; geschlossen ändert sie sich nicht von selbst.
- Wunsch 26.11.: Zahl soll sich auch bei geschlossener App ändern, wenn jemand über «Liste teilen» etwas Dringendes hinzufügt. Geht nur mit Web-Push von einem Server (z. B. Firebase Cloud Function bei Änderung in der Datenbank, iPhone ab 16.4 als Homescreen-App). Firebase-Functions brauchen den Blaze-Tarif (Kreditkarte, bei kleiner Nutzung praktisch gratis). Entscheid offen.
- Entscheid 26.11.: Zahl auf dem App-Symbol (einfach und Push) bleibt pendent, bis Rico bei Firebase die Cloud Functions (Blaze) aufgeschaltet hat. Dann zusammen bauen.
- 26.11.: Alle 124 Begrüssungs-Sprüche im frecheren Stil neu geschrieben (von Rico freigegeben).
- 26.11.: 🏪 (ohne Laden) und 🔥 (aus) haben jetzt den gleichen grünen Rahmen; nur das Symbol selbst ist blass.

### Notiz vom 26.11.2026: «Laden wählen» übersichtlicher (nur festgehalten, noch nicht gebaut)
- Suchfeld ganz oben (bestehende Geschäfte finden).
- Liste nach ABC; jeder Anfangsbuchstabe beginnt eine neue Zeile (bei voller Zeile darunter weiter).
- Wählbar: Suche per Eingabe oder per Scrollen. Bei Eingabe ist auch das Feld für neue Geschäfte gleich sichtbar.
- Präzisiert 26.11.: Keine Einstellung. Reihenfolge im Fenster «Laden wählen»: zuerst «＋ Neuer Laden hier», dann Suchfeld (sucht in allen Läden), dann Knopf «Alle anzeigen» → ganze Liste nach ABC, jeder Buchstabe neue Zeile.
- **Umgesetzt am 26.11.:** «Laden wählen»: zuoberst «Neuer Laden hier», dann Suchfeld über alle Läden, Knopf «Alle anzeigen» für die Liste nach ABC (jeder Buchstabe eigene Zeile). In Führung und «Neu in sEBU» (n19).
- 26.11.: «Laden wählen»: Eingabefelder über die ganze Breite, Knöpfe darunter – Platzhalter-Texte sind bei grosser Schrift ganz lesbar.
- 26.11.: «Anderer Laden (ohne Standort)» aus «Laden wählen» entfernt – «Neuer Laden hier» deckt es ab.

### Notiz vom 27.11.2026: «Weiterempfehlen» im Menü (nur festgehalten, noch nicht gebaut)
- Neuer Menüpunkt im Menü ⋮: QR-Code des App-Links (speicherbar) und den Link zum Kopieren.
- **Umgesetzt am 27.11.:** Menüpunkt «💚 Weiterempfehlen» nach Einstellungen: QR-Code (speichern), Link kopieren, Teilen. In Führung und «Neu in sEBU» (n20).
- Notiz 27.11.: QR-Code mit «sEBU» in der Mitte (Neon auf dunklem Feld, Fehlerkorrektur H, scannt). Vorschau gezeigt, noch nicht eingebaut.
- **Umgesetzt am 27.11.:** QR-Code unter «Weiterempfehlen» mit «sEBU» in der Mitte (geprüft: scannt). Erzeuger-Skript docs/qrlogo.py.

### Notiz vom 27.11.2026: Hilfe, wenn man etwas nicht findet (nur festgehalten, noch nicht gebaut)
- Eine Hilfe, um Funktionen und Einstellungen zu finden, die man nicht findet. Details (Ort, Art: Suche, Fragen, Führung) noch offen.
- Präzisiert 27.11.: Die Hilfe kommt ins Menü ⋮ (nicht auf die Startseite, dort ist schon viel). Vorschlag: Suchfeld «🔎 Was suchst du?» zuoberst im Menü, Treffer führen direkt hin.
- **Umgesetzt am 27.11.:** Hilfe-Suche «🔎 Was suchst du?» zuoberst im Menü ⋮: durchsucht Menüpunkte, Einstellungen und alle Führungstexte; Antippen springt direkt hin und hebt die Stelle kurz hervor. In Führung und «Neu in sEBU» (n21).
- 26./27.11.: Hilfe-Suche versteht ganze Sätze («wie kann ich den Witz ausschalten»): Füllwörter und «abstellen/ausschalten» werden übersprungen, Synonyme (Schriftgrösse→Textgrösse, Dunkelmodus). Nur «abstellen» zeigt alle abschaltbaren Einstellungen zur Auswahl.
- **Umgesetzt am 27.11.:** «Noch offen» hat den Knopf «✓ Erledigt»: hakt die genannten Produkte ab (schon gekauft) und schliesst den Hinweis. In Führung und «Neu in sEBU» (n22).
- **Umgesetzt am 27.11.:** Hinweis «Für andere Läden noch» hat den Knopf «🔕 Nicht mehr erinnern» (nur für die gezeigten Produkte; sie bleiben unter «Geschäfte»). In Führung und «Neu in sEBU» (n23).

### Notiz vom 29.11.2026: Eingabe für Menschen mit Koordinationsmühe (nur festgehalten, noch nicht bauen)
- Eigene, einfache Eingabe-Art: alles, was auf die Einkaufsseite kommt, ist auswählbar (statt tippen), mit sehr grossen Knöpfen.
- Rico: «Noch nicht ausführen.» Details offen.
- 29.11.: Grundidee: grosse Kacheln (Favoriten/Letzte zuerst, dann Kategorien mit Symbol → Produkte), Menge mit grossen −/＋. Soll beim ersten Öffnen in der Abfrage wählbar sein; danach separate Abfrage, um die Einkaufsseite zu strukturieren.
- 29.11.: Beim ersten Öffnen Frage «Hast du Mühe mit Koordination oder Sehen?» Ja/Nein. Bei Ja gezielte Zusatzfragen, damit die Einkaufsliste für diese Person gut bedienbar ist.
- 29.11.: Getrennt wählbar (bestätigt): 👁️ Sehen = sehr grosse Schrift, starker Kontrast, dicke Rahmen; ✋ Koordination = Kacheln statt Tippen, sehr grosse Knöpfe mit Abstand, Löschen per Knopf statt Wischen, Rückfrage vor Löschen. Beides möglich, später in den Einstellungen änderbar. Bereit zum Bauen, wartet auf «umsetzen».
- 29.11.: Ort danach: eigene Einstellungen-Sparte «🤝 Leichter bedienen» direkt nach «Profil» (Häkchen Sehen/Koordination + jede Anpassung einzeln). Auffindbar über Hilfe-Suche, in der Führung erklärt.
- **Umgesetzt am 29.11.:** «Leichter bedienen»: Frage beim ersten Öffnen (Ja → Sehen/Koordination ankreuzen), Einstellungen-Sparte «🤝 Leichter bedienen» nach Profil. Sehen: sehr grosse Schrift, starker Kontrast, dicke Rahmen. Koordination: grosse Kacheln statt Tippen (Favoriten/Letzte, dann Kategorien; Antippen +1, − weniger), sehr grosse Knöpfe, 🗑 statt Wischen, Rückfrage vor dem Löschen. In Führung, Hilfe-Suche und «Neu in sEBU» (n24).
- 29.11.: Menge/Einheit: OK-Knopf bei «Rechte Hand» ganz rechts (grösser), «Abbrechen» davor; bei «Linke Hand» links.
- **Umgesetzt am 29.11.:** Bei «Rechte Hand» steht in allen Fenstern (von unten) der Hauptknopf (OK, Übernehmen, Speichern, Fertig) ganz rechts und fett; «Linke Hand» bleibt links.
- 30.11.: Unter «Aktionen» bei «📷 Aktion per Foto» gelber Hinweis «🚧 TEST: Ist noch in Arbeit» (solange kein KI-Schlüssel), die Händler-Links funktionieren.
- 30.11.: Alle Hinweise für unfertige Funktionen heissen «👷💦 Ist noch im Bau» (schwitzender Arbeiter) statt «🚧 TEST: Ist noch in Arbeit».

### Notiz vom 01.12.2026: Antwort Migros
- Migros gibt keine Schnittstelle (API) frei. Bleibt: Händler-Links, Aktionen selbst erfassen (Foto/von Hand). Kein Auslesen der Webseiten (Entscheid 24.11. bleibt). Coop-Antwort noch offen.
- Wunsch 01.12.: Nur Weg 3: unter «Aktionen» Knopf «✍️ Aktion eintragen» – kopierten Text (iPhone Live Text vom Flyer) einfügen, sEBU erkennt Produkt/Preise (z. B. «Rapsöl 1 l 3.95 statt 5.50»), schlägt Felder vor, speichern. Ohne KI, gratis. Keine Gratis-Texterkennung (Weg 2). Noch nicht gebaut.
- **Umgesetzt am 01.12.:** Rico schickt Flyer-Fotos in die Sitzung, Claude trägt die Aktionen in `deals.json` ein; sEBU lädt die Datei beim Öffnen, zeigt sie unter «Aktionen» (📰 aus Prospekt, Stand) und mit 🔥 bei passenden Produkten; abgelaufene verschwinden. Für alle sichtbar (Rico einverstanden). «Neu in sEBU» (n25).
- 01.12.: Erster Prospekt eingetragen: Otto's (gültig ab 30.11.26, Ende nicht angegeben → bis 12.12.26 angenommen), 75 Aktionen mit Vergleichspreis; ohne Vergleichspreis (Preis-Hit) weggelassen.
- 01.12.: Coop-Prospekt (26.11.–2.12.26) eingetragen, 83 Aktionen; Superpreise ohne Vergleichspreis weggelassen, «ab 2 Stück» im Namen vermerkt.
- **Umgesetzt am 02.12.:** Vorschläge beim Tippen: häufigste zuerst (Verlauf, Favoriten, Anzahl Eingaben). «Neu in sEBU» (n26).
- 02.12.: Kategorien-Einstellung: Namensfeld mindestens 9em breit, Knöpfe ▲▼👁 rutschen bei Platzmangel in eine zweite Zeile – Namen wieder lesbar.
- 02.12.: Kategorien: Pfeile ▲▼ entfernt, Reihenfolge nur noch per Griff ⠿ ziehen (Führung angepasst).

### Notiz vom 02.12.2026
- Regel: Ab jetzt erst bauen, wenn Rico «go» schreibt.
- Wunsch: Verschiebe-Griff ⠿ bei den Kategorien für Rechtshänder auf die rechte Seite (bei «Linke Hand» links). Noch nicht gebaut.
- Wunsch 02.12.: Einstellungen → Kategorien: beim Öffnen nur Hauptkategorien zeigen, Unterkategorien erst nach Antippen (▸) aufklappen. Noch nicht gebaut (wartet auf «go»).
- **Umgesetzt am 02.12. (go):** Kategorien-Verwaltung: zuerst nur Hauptkategorien, Unterkategorien mit ▸ aufklappen; Verschiebe-Griff ⠿ bei «Rechte Hand» rechts (grösser), bei «Linke Hand» links.
- Wunsch 02.12.: Bei der Eingabe Mengen wie «3x 500g» schreiben können. Noch nicht gebaut (wartet auf «go»).
- 02.12.: «3x 500g» bestätigt: im Produktfeld («Mehl 3x500g» → Name + Menge, Anzeige «Mehl · 3× 500 g»), im Mengenfeld («3x500», Einheit g) und per Sprache («drei mal 500 Gramm Mehl»). Wartet auf «go».
- Wunsch 02.12.: Beim ersten Öffnen auch Händigkeit abfragen (Rechte Hand / Linke Hand / Beide Daumen). Wartet auf «go».
- **Umgesetzt am 02.12. (go):** Mehrfachpackungen «3x500g» im Produktfeld, Mengenfeld und per Sprache (Anzeige «3 × 500 g»). Beim ersten Öffnen Frage «Mit welcher Hand bedienst du dein Handy?» (rechts/links/beide). «Neu in sEBU» n27, n28.

### Notiz vom 03.12.2026: Kundenkarten speichern (nur festgehalten, wartet auf «go»)
- Kundenkarten (z. B. Cumulus, Supercard) in sEBU speichern und an der Kasse direkt vom Handy scannen lassen. Details offen.
- **Umgesetzt am 03.12. (go):** Kundenkarten: im Menü speichern (Strichcode scannen oder Nummer), im passenden Laden erscheint oben 💳 (auch beim Einkaufen), Anzeige gross mit Strichcode zum Scannen an der Kasse. Nur auf dem Handy. «Neu in sEBU» n29.
- Wunsch 03.12.: Kundenkarte digital importieren / Verknüpfung mit «Parkapp» (vermutlich Apple Wallet). Wallet ist für Web-Apps nicht lesbar; Vorschlag: Bildschirmfoto der Karte (aus Migros-/Coop-App oder Wallet) über «🖼️ Aus Fotos wählen» einlesen (heute erzwingt das Foto-Feld die Kamera, capture). Wartet auf Rückmeldung/«go».
- Präzisiert 03.12.: Gemeint ist Verknüpfung mit Park-Apps (EasyPark, «PP» – vermutlich ParkingPay), nicht Wallet. Idee: Knopf in sEBU, der die Park-App öffnet (z. B. beim Ankommen im Laden). Offen: genaues Verhalten; direktes Öffnen per App-Link nicht dokumentiert, Rückfall Webseite/App Store.
- 03.12.: Rico hat alle Kundenkarten in der Klarna-App → Import per Bildschirmfoto gewünscht («🖼️ Aus Fotos wählen» beim Kundenkarten-Scannen, Strichcode aus dem Bild lesen). Wartet auf «go».
- 03.12. Park-App öffnen: EasyPark hat keinen dokumentierten App-Link. Zuverlässiger Weg: iPhone-Kurzbefehl «Parken» mit Aktion «App öffnen → EasyPark/ParkingPay»; sEBU-Knopf 🅿️ startet ihn über shortcuts://run-shortcut?name=… (wie bei der Erinnerung). Rückfall: App-Store-Seite (dort «Öffnen»). Wartet auf «go».
- 03.12.: «PP» = ParkingPay («Park in pay»). Kurzbefehl-Weg funktioniert mit jeder Park-App (EasyPark, ParkingPay …); in den Einstellungen wählbar.
- **Umgesetzt am 03.12. (go):** Kundenkarten aus Bildschirmfoto («🖼️ Aus Fotos wählen», z. B. Karten aus Klarna). Park-App 🅿️ beim Laden: öffnet EasyPark/ParkingPay/andere über iPhone-Kurzbefehl «Parken» (Anleitung in den Einstellungen) oder ohne Kurzbefehl die App-Store-Seite. «Neu in sEBU» n30, n31.
- 03.12. (go): «Neu in sEBU»: Text über die ganze Breite, «Kurz zeigen» darunter auf der Seite der Hand.
- Wunsch 03.12.: Kundenkarten: Bildschirmfoto kopieren und direkt einfügen (statt aus Fotos wählen). Plan: Knopf «📋 Bild einfügen» (navigator.clipboard.read, iPhone zeigt «Einsetzen») + Einfügen per Gedrückthalten im Nummernfeld (paste-Ereignis mit Bild). Wartet auf «go».
- **Umgesetzt am 03.12. (go):** Kundenkarten: «📋 Bild einfügen» – kopiertes Bildschirmfoto einfügen (iPhone zeigt «Einsetzen»), auch lange Drücken → Einsetzen; Strichcode wird gelesen.
- 03.12.: Preis-Anzeige «💰 2.16» bricht nicht mehr zwischen Symbol und Betrag um (vorbereitet, nur auf Arbeitszweig; live erst nach «go»).
- **Umgesetzt am 03.12. (go):** Kundenkarten: Migros-App zeigt verschlüsselten, vermutlich wechselnden Aztec-Code (Token, nicht die Nummer). sEBU erkennt solche Codes (Aztec/QR/PDF417/DataMatrix) und bittet, die Kartennummer darunter einzutippen; diese wird als EAN-13 wie auf der Plastikkarte gezeigt (Punkte ja, App-Bons nein). Hinweis auch in der Führung.
- **Umgesetzt am 03.12. (go):** Aktionen finden mit Synonymen: Pasta/Nudeln = Teigwaren, Sahne = Rahm, WC-Papier = Toilettenpapier, Abwaschmittel = Geschirrspülmittel, Rüebli = Karotte, Mineralwasser = Wasser u. a. «Neu in sEBU» n32.
- **Umgesetzt am 03.12. (go):** Aktionshinweis oben antippen → Fenster mit allen passenden Aktionen (Preis, Normalpreis, Laden, gültig bis, 🧭). Farbiges 🔥 beim Produkt antippen → Details dieser Aktion (mit «Nicht mehr beobachten»). «Neu in sEBU» n33.
- 04.12. (go): Menü ⋮ nie breiter als der Bildschirm (max-width 100vw − Rand), lange Einträge brechen um, bei Bedarf scrollbar – bei Schrift 24 nicht mehr links abgeschnitten.
- **Umgesetzt am 04.12. (go):** Neue Kategorie: Fenster mit Name und Farbe (12 Farben + eigene), auch direkt aus «Kategorie wählen» → «＋ Eigene Kategorie», danach zurück zur Auswahl. Unterkategorien standardmässig «Wie Hauptkategorie». «Neu in sEBU» n34.
- 04.12. (go): Mengen-Knopf «0 Stk.» in der Eingabezeile bricht nicht mehr um (eine Zeile, gleiche Höhe wie die Nachbarknöpfe, bei Platzmangel schmaler mit …).
- Wunsch 04.12.: Einstellungen → Filialen: Liste der Ketten nach ABC sortieren. Wartet auf «go».
- **Umgesetzt am 04.12. (go):** Nach ABC: Filialen (Einstellungen), «Wo kaufst du das?», Favoriten, Kundenkarten, Einkaufslisten («Allgemein» bleibt oben). Kategorien/Letzte/Verlauf bleiben in ihrer Reihenfolge.
- 04.12.: Laden-Auswahl bei Kundenkarten/Einkaufslisten (storeOpts) ebenfalls nach ABC (gehörte zum ABC-go).
- **Umgesetzt am 04.12. (go):** Weitere Listen nach ABC: eigene Läden, Läden ohne Standort, Ladentypen («Sonstiges» zuletzt, auch in «Wo kaufst du das?»), Händler-Links unter Aktionen.
- 04.12. (go): Einstellungen → Filialen → Eigene Läden: Name über die ganze Breite, Radius/Weg/✕ darunter; Feld «Name des Ladens» volle Breite.
- 04.12.: Migros-Prospekt eingetragen: 6 Aktionen mit Preisen (10.–16.12. und 17.–24.12.). Nicht eingetragen: reine Prozent-Aktionen ohne Preis (z. B. «Alle Lindt Pralinés 20 %») und Tiefpreise ohne Vergleichspreis.
- 04.12.: Umgesetzt (go): Kommende Aktionen erscheinen unter «Aktionen» mit «ab Datum», lösen aber erst ab dem ersten Tag den 🔥-Hinweis aus. Offen: reine Prozent-Aktionen ohne Preis.
- 03.12.: Entscheid: Prozent-Aktionen ohne Preis werden nicht eingetragen (auch nicht für ganze Sortimente).
- 03.12.: Vorschlag (nicht gebaut) Aufräumen Einstellungen: oben bleiben Profil, Leichter bedienen, Einkaufsliste, Einkaufslisten, Darstellung, Kategorien, Filialen, Einführung, Daten; unter «▸ Weitere Einstellungen» (zugeklappt): Favoriten/Letzte Produkte, Filialerkennung, Smart-Lernen, Liste teilen, Ladentypen, Preise/Alarme, KI, Sprache, Abo. In «Einkaufsliste» (24 Einträge) Erinnerungen und Park-App zuklappbar. Nichts wird gelöscht.
- 03.12.: Umgesetzt (go): Einstellungen aufgeräumt wie vorgeschlagen (9 Sparten oben, Rest unter «▸ Weitere Einstellungen»; Erinnerungen und Park-App in «Einkaufsliste» zuklappbar).
- 04.12.: Coop-Prospekt 3.–9.12. eingetragen (74 Aktionen mit Preis; alte Coop-Aktionen ersetzt). Weggelassen: Superpreise ohne Vergleichspreis, reine Prozent-Aktionen, Superpunkte, «+10 % gratis».
- 04.12.: Coop-Prospekt S. 16–18 ergänzt (31 Aktionen: Getränke, Drogerie, Tierfutter, Mozzarella, Mehl …).
- 04.12.: Behoben (go): Mengen gingen bei geteilter Liste verloren (ganze Liste wurde vom anderen Handy überschrieben). Neu Abgleich je Produkt, eigene ungesendete Änderungen bleiben, Hinweis «⚠️ noch nicht gesendet». Echter Test mit zwei iPhones steht noch aus.
- Wunsch 04.12.: Drehräder Menge und Einheit: Reihenfolge umdrehen, damit der Daumen (rechte Hand, wischt nach links) die Zahlen nicht verdeckt: Menge links 4, 3, gewählte 2, rechts 1 (grösste links); Einheiten ebenso (letzte links, erste rechts). Position der Räder bleibt. Offen: nur bei «Rechte Hand» oder immer? Wartet auf «go».
- **Umgesetzt am 04.12. (go):** Drehräder Menge und Einheit bei «Rechte Hand» umgekehrt: Menge links 4, 3, gewählte 2, rechts 1; Einheiten ebenso (letzte links, erste rechts). Position der Räder unverändert. Bei «Linke Hand»/«Beide» bleibt die Reihenfolge wie bisher. Test t20 angepasst.
- 05.12.: Behoben: Menge vom Drehrad ging verloren, wenn man sofort «OK» tippte (Feld wurde erst 120 ms nach dem Anhalten nachgeführt) → bei Ricos Frau immer 1 Stk. Jetzt liest «OK» das Rad direkt; Getipptes hat Vorrang.
- 05.12.: Behoben: Drehrad speicherte bei rechter Hand und manchen Schriftgrössen eine Zahl daneben (Band 3, gespeichert 2; Rundungsfehler der Feldbreite, seit die Räder umgekehrt sind). Das war die eigentliche Ursache bei Ricos Frau.
- Wunsch 05.12. (nicht gebaut): Drehräder schöner: «Menge»/«Einheit» mittig, unter jedem Rad das zugehörige Feld; grünes Auswahlfeld bei rechter Hand ganz links, Rahmen nach rechts verlängert, Farbe links kräftig, nach rechts verlaufend bis ganz verwaschen; bei linker Hand gespiegelt. Rückfrage offen.
- 05.12.: Umgesetzt (go): Drehräder neu gestaltet: Beschriftung mittig, Feld unter jedem Rad, grünes Auswahlfeld bei rechter Hand ganz links mit Verlauf nach rechts (linke Hand gespiegelt). Die Umkehr der Zahlen bei rechter Hand fällt weg (Auswahlfeld steht jetzt am Rand, die nächsten Zahlen stehen rechts daneben).
- Wunsch 05.12. (nicht gebaut): «Beide Daumen»: ein Rad links, eines rechts. Rückfrage offen (welches wo).
- Wunsch 05.12. (nicht gebaut): Menge/Einheit-Fenster: Titel «Menge» bzw. «Einheit» mittig im Bildschirm, darunter das Feld mit der Zahl (mittig, grösser, grün), dann etwas Abstand, dann das Rad (bleibt auf der Hand-Seite).
  - Ergänzung: Position der Räder (links/rechts je nach Hand) bleibt unverändert.
  - Ergänzung: OK-Knopf bleibt, wo er ist.
- 05.12.: Umgesetzt (go): Titel und Zahl mittig über dem Rad, Zahl gross und grün, Abstand zum Rad; Räder und OK-Knopf unverändert.
- Wunsch 05.12. (nicht gebaut): Mehr Abstand zwischen dem Block «Menge» und dem Block «Einheit».
- Wunsch 05.12. (Skizze, nicht gebaut): Oben nebeneinander «Menge» (links) und «Einheit» (rechts), darunter je das Feld (2 | Stk.); Abstand; dann die zwei Räder untereinander auf der Hand-Seite ohne eigene Beschriftung; OK unten wie bisher.
- 05.12.: Umgesetzt (go) nach Skizze: Menge/Einheit oben nebeneinander mit Feldern, darunter mit Abstand die beiden Räder; OK unverändert.
- Gebaut 05.12.: Mengen-Fenster: nur noch Titel «Menge und Einheit» (mittig), die kleinen Beschriftungen «Menge»/«Einheit» über den Feldern weg.
- Gebaut 05.12.: Mengen-Fenster: Titel «Menge und Einheit» näher an die Felder (weniger Abstand).
- Gebaut 05.12.: Mengen-Fenster: statt «Menge und Einheit» nun «Menge» mittig über dem Mengenfeld und «Einheit» mittig über dem Einheitenfeld (gleiche Titelschrift).
- Gebaut 05.12.: Drehräder verschieben, Breite bleibt: rechte Hand → Räder etwas nach links, grüne Felder mittig unter «Menge»; linke Hand → grüne Felder mittig unter «Einheit».
- Gebaut 05.12.: Beide Daumen: Mengen-Rad wie rechte Hand (grünes Feld links, unter «Menge»), Einheiten-Rad wie linke Hand (grünes Feld rechts, unter «Einheit»). Führungstext angepasst.
- Gebaut 05.12.: Menü-Knopf ⋮ eine Zeile höher neben «smarter EinkaufsBerater», wenn er sonst allein auf einer Zeile stünde (ab Schrift 24, `hambUp`); bis 23 unverändert.
- Fehler behoben 05.12.: Kategorien verschieben – nach unten um eins ging nicht (landete vor dem Ziel = gleicher Platz). Jetzt nach unten = hinter dem Ziel. Dazu: Ziel wird beim Ziehen grün umrandet, am Bildschirmrand scrollt es mit (`dragOver`). Test t43.
- Gebaut 05.12.: «Kategorien und Reihenfolge» → «Kategorien + Reihenfolge» (passt auf eine Zeile), überall (Knopf, Titel).
- Gebaut 05.12.: Sicherung als Datei (Einstellungen → Daten und Datenschutz: «💾 Als Datei speichern», «📂 Aus Datei laden»), ohne KI-Schlüssel, gratis. NEWS n37, Führung, Test t44.
- Gebaut 05.12.: Einstellungen → Einkaufsliste: «⚡ Schnellstart-Knopf» ganz oben (auch in der Führung zuerst).
- Fehler behoben 05.12. (2.): Verschieben ging auf dem iPhone weiterhin nicht – Safari brach das Ziehen ab (Seite scrollte, pointercancel). Jetzt Touch-Ereignisse mit preventDefault; t43 prüft auch den Abbruch.
- Gebaut 06.12.: Menü-Knopf ⋮ auch in allen anderen Ansichten (Einstellungen usw.) neben «smarter EinkaufsBerater», wenn er sonst allein auf einer Zeile stünde (bisher nur Einkaufsliste).
- Gebaut 05.12.: Mengen-Rad bei g/ml in 50er-Schritten bis 2000 (NEWS n38, Test t45). Kopf: Untertitel wird bei grosser Schrift kleiner, damit er mit «sEBU» (und ⋮) auf eine Zeile passt.
- Gebaut 06.12.: Test & Feedback – «✉️ Rückmeldung senden» öffnet eine fertige E-Mail an Rico (mailto, Adresse wie Antwort-Seite), «Text kopieren» bleibt als Rückfall. NEWS n39, Test t46.
- Gebaut 06.12.: Drehräder: grünes Band bis ganz an den Rand (rechte Hand bis rechts, linke Hand bis links), grünes Feld bleibt unter Menge/Einheit – sonst muss man zu weit in die Mitte greifen.
- Idee 06.12. (nicht gebaut): **Geld verdienen mit sEBU.** Einschätzung: möglich, aber nicht einfach (starke Gratis-Konkurrenz: Bring!, Listonic, Migros-/Coop-Apps). Wege: Abo (Gratis/Smart/Premium, ca. 1–3 Fr./Monat für KI, Teilen, Prospekt-Aktionen – passt am besten zu «Alles kann, nichts muss»); Zusammenarbeit mit Händlern (bezahlte Aktionen, braucht viele Nutzer und Verträge); Werbung abgeraten (aufdringlich, bringt wenig). Stärken: Schweiz-Bezug, «Leichter bedienen», Laden-Erkennung, Prospekt-Aktionen. Braucht: Zahlungsweg, AGB/Datenschutz, evtl. App-Store-App (Apple 15–30 %), Werbung. Empfehlung: zuerst 20–50 Testpersonen mit «Rückmeldung senden», erst bei regelmässiger Nutzung über Geld entscheiden.
- Bestätigt 06.12.: Adresse für Rückmeldungen und Antwort-Seite stimmt (wie in antwort.html).
- Gebaut 06.12.: Unter «💚 Weiterempfehlen» Satz «Probier sEBU aus und schick mir deine Meinung über Test & Feedback».
- Gebaut 06.12.: Im Titelbereich «Testphase» anzeigen (Ort/Form noch offen; Vorschlag: kleines gelbes Schild nur mit dem Wort «Testphase» (ohne Symbol – 🧪 wäre nicht verständlich) unter dem Titel, antippen → Test & Feedback, abschaltbar über «Test-Hinweise anzeigen»).
- Gebaut 06.12. (ohne Einstellung, Rückbau-Punkt b3aa657): Eingabe aufräumen – weniger Symbole. Ein Knopf «Eingabe» öffnet ein Fenster (ähnlich wie Menge/Einheit) mit allen Eingabe-Knöpfen (Kategorie, Menge, Laden, Foto, dringend). Einschätzung Claude: gute Richtung, aber ein Extra-Tipp für jedes Produkt; Vorschlag: Feld + ＋ bleiben sichtbar (schnell tippen), die kleinen Knöpfe darunter wandern in ein Fenster hinter einem Text-Knopf «Mehr …».
  - Ergänzung 06.12.: Im Fenster «Mehr …» alles grösser und etwas abgehoben (grosse Kacheln mit Schatten, Symbol + Beschriftung).
  - Ergänzung 06.12. (ersetzt «Mehr …»): In der Liste nur das Feld «Produkt hinzufügen» (+ ＋). Antippen des Feldes blendet alles gross ein (Eingabe-Bereich oben, Tastatur sofort offen, grosse abgehobene Kacheln Kategorie/Menge/Laden/Foto/Dringend, Vorschläge). Offen: bleibt der Bereich nach dem Hinzufügen offen für das nächste Produkt (Vorschlag: ja, «Fertig» schliesst)?
  - Ergänzung 06.12.: Am Anfang nur zwei Dinge: «🎤 Sprechen» und «Produkt eingeben» (Feld). Erst danach erscheinen die passenden Knöpfe (Sprechen → bestehendes Sprach-Fenster; Produkt → grosser Eingabe-Bereich mit Kacheln). Vorschlag: Eingabe-Bereich bleibt nach dem Hinzufügen offen, «Fertig» schliesst.
- Rückbau-Punkt 06.12.: Stand vor der neuen Eingabe = Commit b3aa657 (bei Bedarf genau so zurück).
- Gebaut 06.12.: Offene Eingabe ohne Titel «Produkt eingeben» (war doppelt), Kacheln in 2 Zeilen à 3, «Fertig» als 6. Kachel unten rechts (✓).
- Gebaut 06.12.: Offene Eingabe niedriger und beim Tippen nach oben geschoben, damit die iPhone-Tastatur keine Kacheln verdeckt.
- Gebaut 06.12. (go): Rezept auf die Liste ohne KI-Schlüssel: Menü «📋 Zutaten einfügen» – Zutatenliste (PDF, Webseite, Foto mit Live-Text) kopieren, einfügen, sEBU macht pro Zeile ein Produkt mit Menge (EL/TL/Prise ohne Menge), kontrollieren, «＋ auf die Liste». Mehrere Zeilen direkt ins Eingabefeld eingefügt öffnet das Fenster ebenfalls. Mit KI-Schlüssel PDF direkt lesen: nicht gebaut (kostet pro Rezept).
- Behoben 06.12.: «Zutaten einfügen» – eingefügter Text ging verloren, wenn sEBU nach der Rückkehr aus dem PDF neu zeichnete (Ladenerkennung). Text wird jetzt laufend gemerkt; Knopf «📋 Einfügen» meldet leere Zwischenablage.
- Behoben 06.12.: Knopf «📋 Einfügen» meldete «leer», weil das PDF formatierten Text (HTML) kopiert. Liest jetzt auch text/html (`clipText`, `htmlTxt`); Bild in der Zwischenablage → eigener Hinweis.
- 06.12.: «Einsetzen» ins Textfeld blieb leer (Rezept-App). sEBU behandelt das Einsetzen jetzt selbst (Text, HTML, RTF) und zeigt sonst einen Hinweis mit den Arten in der Zwischenablage (zur Diagnose). Parser: «Optional:», «optional», Löffel mitten in der Zeile, Wörter wie klein/gut/kalt/getrocknet weg, «1 Zweig oder 0,5g Thymian» → Thymian.
- Gebaut 06.12. (go): Rezept per Bildschirmfoto – «🖼️ Aus Fotos wählen» unter «Zutaten einfügen», Texterkennung im Gerät (Tesseract.js, gratis, beim ersten Mal ca. 3 MB aus dem Internet). Mit Ricos Rahmsauce-Bildschirmfoto geprüft: alle Zutaten richtig, nur eine Zeile aus der Zubereitung kam mit (✕).
- Gebaut 06.12.: «← Zurück» oben links neben dem Titel bei Sprache und «Zutaten einfügen» (bleibt beim Scrollen sichtbar), schliesst ohne Produkte; die Knöpfe «Abbrechen/Schliessen» unten entfallen.
- Gebaut 06.12.: «📋 Rezept» als Knopf neben der Eingabe statt im Menü; geschlossen stehen «🎤 Sprechen», «📋 Rezept», «✍️ Produkt» als drei gleich breite Kacheln (Symbol oben, Wort unten) nebeneinander. Ausblendbar unter Einstellungen → Einkaufsliste («Rezept»).
- Behoben 06.12.: Hilfe-Suche «Sprache» → Treffer «🎤 Sprache» sprang zur Liste, obwohl Sprechen ausgeblendet ist. Jetzt Sprung zum Schalter unter Einstellungen → Einkaufsliste mit Hinweis «ist ausgeblendet». Treffer «Sprache» (Einstellungen) markiert jetzt den Knopf «Deutsch».
- Behoben 06.12.: Hilfe-Suche alle 125 Treffer durchgeprüft. Behoben: Menü-Punkte unter «Mehr» (Ratgeber, Anlässe, Premium-KI, Test und Feedback) öffnen jetzt «Mehr»; Zeilen mit Symbol vorne (👋 Begrüssung, ⚡ Schnellstart-Knopf) werden gefunden; Verlauf (`#histh`) und Kategorie ausblenden (`[data-a=hide]`) markiert; bedingte Knöpfe (🅿️, 💳, ⚡, 🧱) springen zur zugehörigen Einstellung mit Hinweis (`HCOND`, `needOk`); Ziel nicht vorhanden → Hinweis «erscheint erst, wenn es gebraucht wird» (`hFlash`); Suchwörter «Sortierung», «Tour», «Anleitung» finden jetzt etwas (`HSYN`).
- Behoben 06.12.: Banner «Für andere Läden noch» war gequetscht (Text ein Wort pro Zeile neben den Knöpfen). Jetzt Text oben in voller Breite mit ✕, Knöpfe 🧭/🔕 darunter (`.remban`).
- Erstellt 06.12.: Instagram-Reel (29 s, 1080×1920, ohne Musik): Sprechen, Rezept, Laden erkennen, Aktionen, Teilen, Kundenkarten, Schluss mit QR-Code. Aufnahmen per Playwright, Film aus HTML-Animation (nicht im Repo).

### Gewünscht, noch nicht gebaut – UX-Prüfung 06.12.2026
Geprüft: Liste, Eingabe, Menü, Einstellungen, Favoriten, Geschäfte, Aktionen, Kundenkarten; iPhone 13, Schrift 18 und 26 (Tippflächen, Kontrast, Schriftgrösse, Umbruch). Wartet auf Ricos Entscheid.
1. **Tippflächen in der Liste zu klein:** ❗, Produkt-Symbol, 🔥, ☆, ✓ sind bei Schrift 18 nur 21×21 px (Apple empfiehlt 44×44), Kopf-Knöpfe 🛒📍🔄📷 30×30, ⋮ 24×30. Vorschlag: unsichtbar grössere Tippfläche (Rand um das Symbol), Aussehen bleibt gleich.
2. **Wort mitten getrennt bei grosser Schrift:** Schrift 26, dringendes Produkt «Tomaten» → «Tom/aten». Vorschlag: Namen nur zwischen Wörtern umbrechen, sonst kürzen mit «…».
3. **Händler-Links unter Aktionen schwer lesbar:** Neon-Grün auf Weiss (Kontrast 1.4:1, nötig 4.5:1). Vorschlag: dunkelgrüne Schrift (#0a5c00) wie der Titel-Rand.
4. **Grammatik:** «1 Produkte warten auf ihren Laden» → «1 Produkt wartet auf seinen Laden».
5. **Leere Box «Letzte Produkte»** nimmt bei neuer Liste viel Platz. Vorschlag: nur Überschrift mit einer Zeile Hinweis.
In Ordnung: keine waagrechte Verschiebung (Seite passt in die Breite), Schrift überall ≥13 px, übrige Texte genug Kontrast.
- **Gebaut 06.12.** (alle 5 Punkte der UX-Prüfung): (1) unsichtbar grössere Tippflächen per `::after` bei ❗/Symbol/🔥/☆/✓ in der Zeile, Kopf-Knöpfen und ⋮ (Topbar mit Innenabstand, damit nichts abgeschnitten wird; in kompakter Zeilenhöhe begrenzt durch den Zeilenabstand – noch grösser mit Zeilenhöhe «normal»); (2) Produktname wird nie mitten im Wort getrennt – passt er nicht, rücken Menge und Knöpfe rechts in eine zweite Zeile (`.card[data-swk=i]` flex-wrap, `.nm` min-width:min-content); (3) Links dunkelgrün `--lnk` #0a6e00 (im Dunkelmodus Neon-Grün); (4) «1 Produkt wartet auf seinen Laden»; (5) leere «Letzte Produkte» nur noch eine Hinweiszeile. Test t50.

### Gewünscht, noch nicht gebaut – UX-Check 11.12.2026 (Regeln aus «ui-ux-pro-max»)
Geprüft gegen die rund 30 passenden der 141 UX-Regeln des Skills ui-ux-pro-max (Skill nicht installiert). Gemessen auf iPhone 13: Liste, Eingabe, Menü, Favoriten, Geschäfte, Kundenkarten, Aktionen, Einstellungen, Test & Feedback; dazu Code-Durchsicht. Geprüft auf dem Stand vom 11.12. abends (inkl. neuem Menü). Menühöhe in Safari war schon behoben (85284fc). Wartet auf Ricos Entscheid.
1. **Fehlermeldungen verschwinden zu schnell:** Alle Meldungen unten (`say`) sind nach 2,6 s weg, auch lange wie «Scanner konnte nicht geladen werden (Internet?). Gib die Nummer von Hand ein.» (17 Fehlermeldungen). Vorschlag: Anzeigedauer nach Textlänge (lange Texte länger), Fehlermeldungen bleiben, bis man sie antippt.
2. **Kategorien-Reihenfolge nur durch Ziehen:** Seit 02.12. ohne ▲▼. Für Menschen mit Mühe bei der Koordination ist Ziehen schwierig (Regel: es braucht eine Alternative ohne Ziehen). Vorschlag: ▲▼ nur einblenden, wenn unter «Leichter bedienen» Koordination eingeschaltet ist; sonst bleibt alles wie heute.
3. **Hinweis «© OpenStreetMap-Mitwirkende» fehlt:** Die Laden-Erkennung nutzt Daten von OpenStreetMap; deren Lizenz verlangt einen Quellenhinweis. Vorschlag: eine kleine Zeile unter Einstellungen → Daten und Datenschutz.
4. **Zurück-Geste verlässt die App:** Android-Zurück-Taste bzw. Zurückwischen in Safari schliesst sEBU, statt ein offenes Fenster zu schliessen oder zur Liste zurückzugehen. Vorschlag: Zurück schliesst zuerst das Fenster, dann zurück zur Liste. Ehrlich: mittlerer Aufwand, nützt v. a. Android und Safari im Browser, nicht der iPhone-Homescreen-App.
5. **«Weniger Bewegung» nur teilweise beachtet:** Ist auf dem Handy «Bewegung reduzieren» eingeschaltet, laufen Begrüssungs- und Fenster-Animationen trotzdem. Vorschlag: auch diese dann ausschalten.
In Ordnung: Rückgängig statt Rückfragen, Leer-Hinweise (z. B. «Letzte Produkte»), keine waagrechte Verschiebung, Schrift überall ≥ 12 px, alle Knöpfe haben einen Namen für VoiceOver, Führung überspringbar, Schriften blockieren nicht (swap), Klick/Vibration bei Drehrädern. Bekannt: ✓/☆/🔥 in der Liste haben bei kompakter Zeilenhöhe ca. 26×31 px Tippfläche (Apple empfiehlt 44); mit Zeilenhöhe «normal» oder «Leichter bedienen → grosse Knöpfe» grösser – bewusst so (UX-Prüfung 06.12.).
- **Gebaut 11.12.** (Rico: «1-5 go»): (1) Meldungen unten (`say`) bleiben je nach Länge 2,6–9 s; Fehlermeldungen (`say(m,'err')`, rund 30 Stellen) bleiben mit ✕ stehen, bis man das nächste Mal tippt – auf die Meldung = nur schliessen, anderswo = schliessen und das Angetippte ausführen (sonst lag die Meldung z. B. über «Einstellungen» im Menü); Meldung nutzt jetzt die volle Breite statt schmal in 3 Zeilen. (2) Neue Koordination-Option «↕️ Pfeile ▲▼ statt Ziehen (Kategorien)» (`S.set.axArr`, in `AXCO`); wer Koordination schon eingeschaltet hatte, bekommt sie automatisch; erstes ▲/letztes ▼ blass. (3) Einstellungen → Daten und Datenschutz → «Quellen»: © OpenStreetMap-Mitwirkende und Open Food Facts (beide ODbL). (4) Zurück-Geste: `histSync()` am Ende von `R()` legt einen Verlaufseintrag an, solange Fenster/Menü/andere Ansicht offen; Zurück schliesst Fenster → Menü → Unterseite der Einstellungen → Liste. (5) «Bewegung reduzieren» des Handys schaltet alle Animationen und weiches Scrollen aus (`RMO()`). Führung (Kategorien, Leichter bedienen), HELP für ▲▼, NEWS n56/n57, Test t69.

### Gewünscht 07.12.2026 – Besucherzähler («go» erteilt)
Rico möchte sehen, wie viele sEBU benutzen. Plan: GoatCounter (gratis, ohne Cookies, keine persönlichen Daten), Zählskript nur auf GitHub Pages (nicht bei file://), abschaltbar unter Einstellungen → Daten («Anonym mitzählen», Standard an), Satz zur Erklärung. Wartet auf den GoatCounter-Code von Rico (Konto legt Rico selbst an, z. B. sebu.goatcounter.com).
- **Gebaut 07.12.:** `gcCount()` meldet einmal pro Tag und Gerät `https://sebu.goatcounter.com/count?p=/app` (Bild-Anfrage, kein fremdes Skript, nichts Persönliches), nicht bei file://, Schalter «📊 Anonym mitzählen» unter Einstellungen → Daten (`S.set.stats`, Standard an, `S.set.statDay`). Einstellungen-Führung + NEWS n43, Test t51. Code `GC='sebu'` – Rico muss das GoatCounter-Konto mit genau diesem Code anlegen (sonst Code in `GC` ändern).
- 07.12.: GoatCounter-Konto «sebu» angelegt (sebu.goatcounter.com), Zähler aktiv. Der Hinweis «No data received / add JavaScript» dort ist zu ignorieren – sEBU zählt per Bild-Anfrage, die Meldung verschwindet mit dem ersten Besuch.

### Gebaut – Ketten für andere Länder (07.12.2026)
- Wunsch Rico: Geschäftsketten auch für andere Länder (Europa, USA, Kanada). Standard bleibt Schweiz.
- Heute: eine feste Liste `CHB` mit 46 Schweizer Ketten.
- Entscheid Rico: automatisch nach Standort. In Deutschland erscheinen die deutschen Ketten (nicht nur die Schweizer). Zu Hause bzw. ohne Standort gilt die Schweiz.
- Entscheid: 15–20 grösste Ketten pro Land (Lebensmittel, Drogerie, Baumarkt, Elektronik).
- Gebaut: `CTRY` mit 30 Ländern (DE, AT, FR, IT, NL, BE, LU, ES, PT, GB, IE, DK, SE, NO, FI, IS, PL, CZ, SK, HU, SI, HR, GR, RO, BG, EE, LV, LT, US, CA); Liechtenstein = Schweiz. Land kommt aus derselben Overpass-Abfrage (`is_in` → Land mit `ISO3166-1`, `ctrySet`, `S.set.ctryDet`), Hinweis beim Wechsel. Im Ausland: Ketten des Landes plus Schweizer Ketten. Einstellung «🌍 Land der Ketten» unter Filialen (`S.set.ctry`: auto/fest). Kurze Kettennamen (≤3 Buchstaben, z. B. ICA, BM) nur als ganzes Wort erkannt. NEWS n44, Tour, Test t52.
- Grenzen: Griechische/Bulgarische Läden mit Namen nur in eigener Schrift werden evtl. nicht erkannt. Kleinstaaten (Malta, Zypern, Andorra …) fehlen.
- 07.12.: Zweiter Otto's-Prospekt (gültig ab 7.12.26, Ende nicht angegeben → bis 19.12.26 angenommen) mit 48 Aktionen, nur solche mit Vergleichspreis. Unsicher gelesen: Gerber Microwave Vergleichspreis 4.95; bei Pink Stuff Bodentüchern ist die Zuordnung des Preises nicht eindeutig.
- 08.12.: Hilfe-Suche: «speichern», «abspeichern», «Backup» finden jetzt die Sicherung (Wortalternativen `HALT` in `hFind`, Sicherung zuerst). Wunsch Rico: «Speichern und Sicherung ist gleich».
- 08.12.: Sicherung laden: Teilen-Verknüpfung (Listen-Code, Datenbank-Adresse) bleibt erhalten, aber das Gerät behält seine eigene Kennung (`S.share.dev` in `doimport`), damit zwei Handys mit derselben Sicherung sich nicht verwechseln. Entscheid Rico «Ja, so machen, go». Test t53.
- 08.12.: Aldi-Prospekt 10.–16.12.26 eingetragen: 37 Aktionen mit Vergleichspreis (Weihnachtsdeals 10.–12.12. und 14.–16.12., Superdeals 10.–16.12., «Aktionen ab Mo 14.12.» bis 16.12. angenommen). Dauerhaftes Sortiment und Preise ohne Vergleich weggelassen. Unsicher gelesen: Grana Padano Vergleichspreis 3.69.

### Gewünscht, noch nicht gebaut – Übersetzung (08.12.2026)
- Wunsch Rico: ganze App auf Englisch, Französisch, Portugiesisch.
- Stand: Übersetzungstabelle `T` und `t()` sind vorhanden (ca. 700 Texte), Sprachwahl zeigt andere Sprachen als «bald verfügbar».
- Aufwand: Oberfläche + Führung + Neuheiten + Sprüche gut machbar. Schwierig: Produkterkennung (Kategorien-Stichwörter, Symbole, Sprach- und Rezept-Erkennung) ist auf Deutsch gebaut und bräuchte eigene Wortlisten je Sprache.
- Offen: Umfang (zuerst nur Oberfläche oder auch Produkterkennung). Rico 08.12.: «Warten» – zurückgestellt.

- 09.12.2026: Behoben: Beim Einkauf mit grosser Schrift ragten 💳 🅿️ «⏹ Laden» rechts aus dem Bild. Jetzt kommen sie in eine eigene Zeile unter dem Titel, ⋮ rechts daneben (`shopFit`, Test t54).
- 09.12.2026: Durchgetestet mit Schrift 10–40 und Handybreite 320–430 px. Behoben: «Neu in sEBU»-Knopf «Ansehen» ragte hinaus, «⏹ Laden» brach um, Kacheln Sprechen/Rezept/Produkt schnitten Text ab, «Weitere Einstellungen»/«Einkaufslisten» ragten über den Rand, 📷 war auf kleinen Handys versteckt. Test t54 prüft das nun dauerhaft.

### Gewünscht, noch nicht gebaut – Park-App-Anleitung (09.12.2026)
- Wunsch Rico 09.12.: Beim ersten Tippen auf 🅿️ soll eine Anleitung erscheinen, wie man die Park-App verbindet. Heute steht sie nur zugeklappt unter Einstellungen → Einkaufsliste → Park-App. Rico hatte einen leeren Kurzbefehl «Parken» («enthält keine Aktionen»).
- Vorschlag: Sheet «🅿️ Park-App verbinden» mit den 4 Schritten (wie `parkBlock`), Knopf «Kurzbefehle öffnen» (`shortcuts://create-shortcut`), «✓ Ist eingerichtet – öffnen» (merkt sich das, startet den Kurzbefehl), «Ohne Kurzbefehl» (App-Store-Seite). Danach öffnet 🅿️ direkt. Die Anleitung bleibt in den Einstellungen abrufbar.
- Entschieden 09.12. (Rico: «Ja, bis eingerichtet, go»): Anleitung kommt bei jedem Tippen auf 🅿️, bis «✓ Ist eingerichtet». **Umgesetzt 09.12.:** Sheet «🅿️ Park-App verbinden», Schalter «Kurzbefehl ist eingerichtet» in den Einstellungen (aus = Anleitung kommt wieder), Wechsel der Park-App zeigt die Anleitung wieder. NEWS n45, Test t55.
- Nebenbei behoben 09.12.: Die Neuheiten n36–n44 standen in umgekehrter Reihenfolge in `NEWS` (seit 04.12.). Darum zeigte «Neu in sEBU» bei Nutzern, die schon einmal ✕ getippt hatten, keine Neuheiten mehr. Jetzt aufsteigend; die verpassten Neuheiten erscheinen einmal.
- Wunsch 09.12. (Rico): «Und wähle dein Park-in-App. Und nicht EasyPark» – die Anleitung soll nicht fest EasyPark nennen. Sie nennt heute die App aus Einstellungen → Park-App (bei Rico vermutlich EasyPark eingestellt). Vorschlag: In der Anleitung oben eine Auswahl «Deine Park-App» (EasyPark / ParkingPay / Andere, gleiche Einstellung `S.set.park`), die Schritte nennen dann diese App. Wartet auf «go».
- Frage 09.12.: «Geht das auch auf Android?» – Android hat keine Kurzbefehle, `shortcuts://` geht dort nicht. Fremde Apps lassen sich aus Chrome nur mit einem dokumentierten App-Link direkt öffnen (bei EasyPark/ParkingPay nicht bekannt). Vorschlag: Auf Android öffnet 🅿️ die Seite der App im Play Store (dort «Öffnen», also 2 Tipps), ohne iPhone-Anleitung. Paketnamen beim Bauen prüfen; bei «Andere» die Play-Store-Suche. Wartet auf «go».
- **Umgesetzt 09.12. (go):** In der Park-App-Anleitung oben Auswahl «Deine Park-App» (EasyPark / Parkingpay / Andere mit Namen), die Schritte nennen die gewählte App. Android: 🅿️ öffnet direkt die Play-Store-Seite (EasyPark net.easypark.android, Parkingpay ch.parkingcard.customer, sonst Play-Store-Suche), keine iPhone-Anleitung, in den Einstellungen Hinweis statt Kurzbefehl-Zeilen. iPhone «Ohne Kurzbefehl» bei Parkingpay öffnet jetzt die App-Store-Seite (id1104202443) statt einer Google-Suche. Schreibweise «Parkingpay» wie die App. NEWS n46, Test t55.

### Gewünscht, noch nicht gebaut – Ketten in Thailand (09.12.2026)
- Wunsch Rico 09.12.: «Einkaufsketten von Thailand» (Ergänzung zu den 30 Ländern in `CTRY`).
- Vorschlag (18, Stand 2026): 7-Eleven, Lotus's, Tesco Lotus (alter Name, steht noch in alten Kartendaten), Big C, Makro, Tops (auch Tops Daily/Tops Food Hall), CJ More, CJ Express (alter Name), Lawson (Lawson 108), Villa Market, Gourmet Market, Foodland, Rimping (Chiang Mai), Boots, Watsons, HomePro, Global House, Thai Watsadu. Nicht mehr: FamilyMart (2023 zu Tops Daily), MaxValu (Aeon zieht sich zurück, ab 30.09.2026 Tops), Central Food Hall (heute Tops Food Hall).
- Dazu nötig: (1) Grossmärkte (`shop=wholesale`) sind nicht in der Overpass-Abfrage – Makro, auch Costco/Sam's Club (USA) und Metro werden heute nicht gefunden → «wholesale» ergänzen. (2) «Big C» würde als Teilwort auch «Big Camera» (Elektronik-Kette) treffen → Kettennamen mit einem kurzen Wort (≤2 Buchstaben) nur als ganze Wörter vergleichen. (3) In Thailand (auch Griechenland, Bulgarien) steht der Name oft in eigener Schrift → zusätzlich `brand:en`/`name:en` prüfen.
- **Umgesetzt 09.12. (go):** Thailand (TH) mit den 18 Ketten in `CTRY`; Overpass-Abfrage mit `wholesale`; Namen mit kurzem Wort nur als ganze Wörter; zusätzlich `brand:en`/`name:en`. NEWS n47, Test t52.

### Gewünscht, noch nicht gebaut – Wegleitung «Als App auf den Startbildschirm» (09.12.2026)
- Wunsch Rico 09.12.: «Beim ersten Öffnen Wegleitung anbieten für einen Programmknopf. Android und iOS.» Verstanden als: sEBU-Symbol auf dem Startbildschirm (wie eine App). Gibt es heute nicht.
- Vorschlag: neuer erster Schritt der Begrüssung (vor dem Namen), nur wenn sEBU im Browser läuft (nicht schon als App: `navigator.standalone` / `display-mode: standalone`). iPhone: 3 Schritte (Teilen-Symbol, bei neuem iOS zuerst «…» → «Zum Home-Bildschirm» → «Hinzufügen»), danach sEBU über das neue Symbol öffnen und dort einrichten. Android: Knopf «Installieren» (Chrome-Angebot `beforeinstallprompt`), sonst Schritte über ⋮. Knöpfe «Weiter ohne»/«Später». Später auffindbar unter Einstellungen → Einführung und in der Hilfe-Suche.
- Wichtig: Die iPhone-App vom Home-Bildschirm hat einen eigenen Speicher (was in Safari eingetragen ist, fehlt dort) – darum ganz am Anfang. Android teilt den Speicher mit Chrome.
- **Umgesetzt 09.12. (go):** erster Schritt der Begrüssung (vor dem Namen), nur im Browser auf iPhone/Android. iPhone: 4 Schritte mit Teilen-Symbol, Hinweis auf eigenen Speicher und auf WhatsApp/Instagram, «✓ Gemacht» (dann Hinweis: über das neue Symbol öffnen) und «Weiter ohne». Android: «Installieren» (Chrome-Angebot), sonst Schritte über ⋮. Später unter Einstellungen → Einführung. NEWS n48, Test t56.

### Erkennung Coop/Migros verbessern (Wunsch 09.12.2026, umgesetzt 09.12.)
- Rico 09.12.: «Erkennung von Coop und Migros ist recht schlecht.»
- Analyse (aus dem Code; echte Kartendaten hier nicht abrufbar, overpass-api.de ist in der Arbeitsumgebung gesperrt):
  1. Keine erneute Prüfung, solange sEBU offen bleibt: Erkennung nur beim Öffnen, beim Zurückkehren nach > 2 Min. oder per 🔄. Wer sEBU vor dem Laden öffnet (Auto, Parkplatz) und offen lässt, wird nie erkannt.
  2. Distanz zur Mitte des Ladens bzw. zum Kartenpunkt, nicht zum Gebäuderand: Beim Eingang eines grossen Ladens mit Parkplatz ist man oft 60–100 m von der Mitte weg → ausserhalb von 50–80 m.
  3. Nur ein Kartenserver (overpass-api.de), oft überlastet (Fehler/Zeitüberschreitung, kein eigener Abbruch) → dann nur schon gespeicherte Läden.
  4. Der erste GPS-Wert im Gebäude ist oft ungenau (100 m und mehr); sEBU nimmt ihn trotzdem.
- Vorschlag: (1) solange sEBU sichtbar ist und kein Einkauf läuft, etwa jede Minute den Standort prüfen (Kartendaten nur neu laden, wenn man sich > 100 m bewegt hat); (2) Distanz zum Gebäuderand (im Gebäude = 0); (3) zweiter Kartenserver als Rückfall + Abbruch nach 12 s; (4) bei ungenauem Wert kurz auf einen besseren warten.
- Antwort Rico 09.12.: Bei Migros «8 in der Nähe», aber nichts auswählbar → von Hand gesucht, dort stand 69 m (in Wirklichkeit ca. 20 m). Bei Coop wurde nur Dosenbach erkannt (Einkaufszentrum) → Coop von Hand. Ein Hofladen wurde gar nicht erkannt.
- Ursachen: Die gefundenen Läden in der Nähe sind nur über «Laden wählen» → Suche/«Alle anzeigen» erreichbar; die Distanz dort stammt von der letzten Suche (evtl. von weiter weg) und zielt auf die Ladenmitte. Bei mehreren Läden nah beieinander gewinnt einfach der nächste Kartenpunkt (Nachfrage nur unter 15 m Unterschied). Läden ohne bekannte Kette (Hofladen, Metzgerei) werden aus der Karte nie erkannt, nur als eigener Laden mit gespeichertem Standort.
- Erweiterter Vorschlag: (A) «In der Nähe»-Auswahl direkt antippbar (nächste Läden mit Distanz, auch Hofläden/Metzgereien/Bäckereien aus der Karte); (B) von Hand gewählter Laden: sEBU merkt sich den Standort → nächstes Mal sofort erkannt; (C) mehrere Läden nah beieinander (bis ca. 40 m Unterschied) → «Welcher Laden?» mit mehreren Möglichkeiten, Läden mit Produkten auf der Liste zuerst; (D) die vier Punkte oben (jede Minute neu prüfen, Gebäuderand, zweiter Kartenserver, besserer GPS-Wert).
- «go» 09.12. mit Zusatz von Rico: «Wenn es offen ist schneller messen. Beim Öffnen sofort.» → statt jede Minute laufend messen (watchPosition), beim Öffnen sofort.
- **Umgesetzt 09.12. (go):**
  - **Laufend messen:** solange sEBU sichtbar ist (nicht im Hintergrund, kein Einkauf, Erkennung nicht «Aus»), läuft das GPS dauernd. Bewertet wird höchstens alle 2 s. Kartendaten werden nur neu geholt, wenn man über 500 m vom letzten Abruf weg ist. Schalter «Laufend messen, solange sEBU offen ist» (`S.set.gpsLive`, Standard an; aus = einmal beim Öffnen/Zurückkehren und mit 🔄). Beim Öffnen sofort: gemerkte und eigene Orte werden schon erkannt, bevor die Karte geladen ist.
  - **Gebäuderand:** Läden mit Umriss werden ab dem Rand gemessen (drin = 0 m, Radius 25 m ab Rand). Läden als Punkt nach Ladenart: Supermarkt/Baumarkt 60 m, kleine Läden 35 m, sonst 50 m (`autoR`, `edgeD`). Anzeige unter 10 m «ganz nah», sonst gerundet.
  - **Ungenaues GPS:** Werte über ±60 m beim Start bis 12 s abwarten. Danach bei «Automatisch» nachfragen («Du scheinst bei …») statt selbst wechseln.
  - **Unterwegs:** meldet das Handy über 4 m/s (Velo, Auto), entscheidet sEBU erst 30 s nach dem Anhalten – kein Laden beim Vorbeifahren (sonst würde «Einkauf automatisch starten» auslösen).
  - **Zweiter/dritter Kartenserver:** overpass-api.de, dann overpass.kumi.systems, dann overpass.private.coffee, Abbruch nach 12 s (`ovp`, auch für die Ladentypen).
  - **In der Nähe:** Ist kein Laden sicher, zeigt eine Zeile oben bis 3 Läden im Umkreis von 100 m zum Antippen (`nearOffers`, `#nearban`), auch Läden ohne Kette aus der Karte (Hofladen, Metzgerei, Bäckerei, Käserei … `NEART`; Kleider/Elektronik ohne Kette nicht). ✕ = diese Läden nicht mehr anbieten (`S.learn.nearNo`). Schalter «Läden in der Nähe zum Antippen anbieten» (`S.set.nearBan`). «Laden wählen» zeigt zuoberst «📍 In der Nähe» (bis 8 Läden im Umkreis von 300 m, live). 🔄 ohne Treffer öffnet «Laden wählen» statt nur einer Meldung.
  - **Ort merken:** Wählt man einen Laden von Hand (In der Nähe, «Welcher Laden?», Suche), der laut Karte höchstens 150 m entfernt ist, speichert sEBU die eigene Position als Ort (`S.mine` mit `auto:1`, Radius 25 m bzw. 50 m bei grossen Läden; bei GPS über ±50 m nicht). Gemerkte Orte gehen vor Kartendaten. Sichtbar unter Filialen → Eigene Läden mit «📌 gemerkt», mit ✕ löschbar; «Gelerntes zurücksetzen» löscht sie auch; «Smart-Lernen» aus = nichts merken. Korrigiert man eine Erkennung (anderen Laden wählen), gewinnt der gewählte künftig und ein falsch gemerkter Ort dort wird gelöscht.
  - **Welcher Laden?** mit bis zu 4 Läden: alle, die bis 15 m (bei ungenauem GPS bis 25 m) gleich nah sind. Läden mit Produkten auf der Liste zuerst (mit Anzahl), dann oft besuchte, dann nahe. Gewählter Laden gewinnt künftig gegen alle anderen der Gruppe. Dazu «Anderer …» und «Keiner». Erkannter Laden bleibt, solange er passt, und wird nicht wegen GPS-Zittern gewechselt. Weit weg (über 300 m) verschwindet er.
  - **Ruhe:** Nach ✕, «Keiner» oder «Nein» schlägt sEBU im Umkreis von 150 m nichts mehr vor, bis man weitergeht, sEBU neu öffnet oder 🔄 tippt.
  - Kein Dazwischenfunken: Während getippt wird, ein Fenster offen ist oder die Führung läuft, wartet die Erkennung und holt danach nach.
  - Hinweis Datenschutz angepasst: «Gespeichert werden nur Orte von Läden, die du wählst – auf deinem Handy.»
  - NEWS n49, Führung (Filialen, 🔄, Einstellungen: zwei neue Schalter), Hilfe-Texte. Test t57 (neu), t10 angepasst.

### «FreeAllAPI» und Sicherheitsprüfung (09.12.2026)
- Rico 09.12.: «Freeallapi» – verstanden als «gesperrte Server in der Arbeitsumgebung freigeben». Vorschlag: eigene Umgebung mit nur den Adressen, die sEBU braucht (Kartendaten, Open Food Facts, jsdelivr, App-Seite). Von Rico abgelehnt → Umgebung bleibt, echte Kartendaten hier weiter gesperrt (Tests mit nachgebauten Daten).
- Rico 09.12.: «Ist das App sicher?» → Prüfung mit präparierten Daten in allen Quellen (geteilte Liste, Kartendaten, Open Food Facts, Rezept, Aktionen, Sicherung) und allen Ansichten.
- Gut: Daten nur auf dem Handy, kein Konto/Server; KI-Schlüssel nicht in Sicherung und Teilen; geteilte Liste nur mit 14-stelligem Zufallscode; Standort nur an die OpenStreetMap-Kartendienste (ohne Namen).
- Gefunden: (1) Ladennamen in «Wo kaufst du das?» nicht maskiert – Name aus geteilter Liste oder aus OpenStreetMap (über «gemerkter Ort») konnte Code starten. (2) Kennungen geteilter Produkte (id, Kategorie, Liste) wurden ungeprüft in die Seite geschrieben; fehlerhafte geteilte Daten (z. B. Läden als Text statt Liste) liessen sEBU abstürzen. (3) Klein: Kette in der Ansicht «Aktionen», Listenname im Schnellstart-Knopf, Farben/Schriftgrösse aus einer Sicherung.
- **Behoben 09.12. («bitte beheben»):** Maskieren mit `esc()` an den Stellen; neue Prüfung `cleanItem`/`cleanState` (geteilte Produkte in `remoteFull`, beim Laden und bei «Sicherung laden»): Kennungen nur `[\w-]` (sonst neu bzw. Verweis weg), Läden nur Text-Liste, Menge Zahl, Einheit Text, Erinnerung nur ja/nein, Farben nur `#rgb…`, Schriftgrösse Zahl. Test t58 (neu).
- Regel für später: Jeder Text aus Daten (Namen, Läden, Kennungen) in HTML immer mit `esc()`; neue Datenquellen von aussen durch `cleanItem`/`cleanState` schicken.

### Schriften lokal statt von Google (09.12.2026, umgesetzt)
- Rico 09.12.: «Ist das eine moderne, lesbare Schrift?» → Ja: Fliesstext Atkinson Hyperlegible (Braille Institute, für gute Lesbarkeit), Überschriften Quicksand, Titel Baloo 2 kursiv. Hinweis: Die Schriften kamen von Google Fonts (Google sieht die Internet-Adresse; in Deutschland deswegen Abmahnungen).
- «Umsetzen» 09.12.: Schriften liegen jetzt in `fonts/` (woff2, latin + latin-ext, zusammen ca. 150 KB, Lizenz SIL OFL 1.1 in `fonts/OFL.txt`), eingebunden über `fonts/fonts.css` in `index.html` und `antwort.html`. Keine Anfrage mehr an Google. `sw.js` (Cache `sebu-v3`) speichert die Schriften beim ersten Öffnen → auch offline. Test t59. Kein NEWS-Eintrag (keine neue Funktion, sieht gleich aus).

### Moderne Knöpfe (Wunsch 09.12.2026, umgesetzt 09.12.)
- Rico 09.12.: «Gibt es moderne Buttons? Sie sind altmodisch.»
- Vorschlag (Vergleichsbilder gezeigt): Knöpfe und Auswahlknöpfe ohne dünnen Rahmen, mit sanft getönter Fläche (hell `#e4ece7`, dunkel `#25332d`), stark gerundet (Pille, runde Symbol-Knöpfe), Hauptknopf/Gewähltes neon-grün mit leichtem Schatten, beim Antippen kurz kleiner (Rückmeldung). Das Feld «Produkt» (geschlossen) im gleichen Stil. Gleiche Grösse wie heute (Rahmen nur durchsichtig). Bei «Leichter bedienen → Sehen» (dicke Rahmen/hoher Kontrast) bleiben Rahmen.
- «Umsetzen» 09.12.: CSS-Block «Moderne Knöpfe» am Ende des Stils (`--soft`/`--softk`, `.btn`/`.chip` Rahmen durchsichtig, Radius `--rh`×0.5, `.btn.sq` rund, `.pri`/`.sel` grün mit Schatten, `:active` scale .95). `html.thick`/`html.hc` behalten Rahmen und weisse Fläche. Kein NEWS-Eintrag (Design). Alle Tests grün.

### Alle Flächen im gleichen Stil (Wunsch 09.12.2026, umgesetzt 09.12.)
- Rico 09.12. (nach Bildschirmfoto mit den neuen Knöpfen): «Alle Flächen oder Buttons den gleichen Stil.» Vergleichsbilder gezeigt (Liste, «Laden wählen», Darstellung). Hinweis von Claude: Die grünen Rahmen um die Produkt-Symbole (am 24./26.11. bewusst kräftiger gemacht) fallen damit weg; Kategorie-Farbe bleibt als Streifen links, «Sehen» behält Rahmen.
- Rico: «Flächen noch ein klein wenig grüner» + «Umsetzen».
- Umgesetzt: CSS-Block «Moderne Flächen» am Ende des Stils. Produktzeilen (`.card`), Kategorien-Zeilen (`.ordrow`), Hinweise (`.ban`, grün getönt), leere Kästen (`.empty`), Menü (Schatten statt Rahmen), Fenster (`.sheet>div`), Felder (`.field`), Kacheln (`.tile`, Eingabe-Kacheln), Suchtreffer (`.hres`), Symbol-Kästchen (`.ic`, ohne grünen Rahmen) und die Knöpfe − / + der Textgrösse ohne Rahmen, gerundet, sanft grüne Fläche. Farben grüner als im ersten Vorschlag: hell `--soft #dbeee1`, Zeilen `--surf #f6fcf8` mit leichtem Schatten; dunkel `--soft #20392b`, Zeilen `--surf #1a2c23`. Dringend bleibt rot umrandet, gewählte Kacheln grün umrandet, Kategorie-Streifen bleibt. Alles mit `:where(html:not(.thick):not(.hc))` → bei «Sehen» (dicke Rahmen/hoher Kontrast) wie früher. Nebenbei behoben: Eingabe-Kacheln waren seit den modernen Knöpfen oval (`.btn.sq` rund) → wieder abgerundete Rechtecke. Kein NEWS-Eintrag (Design). Alle Tests grün.

### Kontrast einstellbar (Wunsch 09.12.2026, umgesetzt 09.12.)
- Rico 09.12.: «Kontrast einstellbar.» Noch offen, was genau einstellbar sein soll. Vorschlag Claude: unter Darstellung Wahl «Kontrast»: Sanft / Normal (Standard) / Stark (Flächen kräftiger, Rahmen wie früher).
- **«Kontrast einstellbar umsetzen» 09.12.:** Wahl «🌗 Kontrast» unter Darstellung nach «Design» (`S.set.contrast` soft/normal/strong, Standard normal). `applyLook` setzt `html.ct-soft`/`html.ct-strong`. Sanft: blassere Flächen, kaum Schatten, Hinweise nur leicht grün (`--banp` 10 %). Normal: wie «Moderne Flächen». Stark: kräftigere Flächen, Rahmen um Knöpfe, Zeilen, Felder, Kacheln, Fenster (hell `--sline #7fb592`, dunkel `#6fae86`) und wieder grüne Rahmen um die Produkt-Symbole (`.ic` wie früher). Dringend bleibt rot, «Sehen» geht immer vor. NEWS n51, Einstellungen-Führung (wofür welche Stufe, «Wenn du trotzdem schlecht siehst → Leichter bedienen → Sehen»), Test t61.

### Vibrieren beim Antippen (Wunsch 09.12.2026, umgesetzt 09.12.)
- Rico 09.12.: «Druck auf Button vibrieren einstellbar.»
- Ehrlicher Hinweis Claude: Android kann vibrieren (`navigator.vibrate`, nutzt sEBU schon beim Drehrad). Das iPhone erlaubt Webseiten kein Vibrieren. Es gibt nur einen Trick: Ab iOS 18 gibt ein verstecktes Schalter-Feld (`<input type="checkbox" switch>`) beim Antippen ein kurzes Klopfen. Das funktioniert nur, wenn in den iPhone-Einstellungen «System-Haptik» an ist, und Apple kann es mit einem Update abschalten.
- Vorschlag Claude: neue Einstellung unter Darstellung «📳 Vibrieren beim Antippen», Aus (Standard) / An. Sie gilt für alle Knöpfe; auf Android wird echt vibriert, auf dem iPhone über den Trick. In der Führung steht «Wenn es nicht klappt: iPhone-Einstellungen → Töne & Haptik → System-Haptik einschalten».
- **«Go» 09.12., umgesetzt:** Schalter «📳 Vibrieren beim Antippen» unter Darstellung (`S.set.tapVib`, Standard aus, kurzer Hinweis darunter). Ein Klick-Ereignis (Capture) auf Knöpfe, `[data-a]`, 🔥, Links-Knöpfe, Häkchen ruft `buzz()`: Android `navigator.vibrate(12)`, sonst `hapIOS()` (verstecktes `<label><input type=checkbox switch>` im `<head>`, anklicken, sofort entfernen; seine Klicks werden gestoppt, damit die App nichts merkt). Nicht bei Textfeldern, nach Wischen oder unterdrückten Klicks (Gedrückthalten-Hilfe). Einschalten gibt sofort einmal Rückmeldung. NEWS n50, Einstellungen-Führung mit «Wenn du nichts spürst», Test t60. Der bestehende Schalter «Vibration» (Favoriten, für Meldungen wie «Laden erkannt») bleibt unverändert.

### 3D-Optik (Wunsch 09.12.2026, umgesetzt 09.12.)
- Rico 09.12.: «3D Optik».
- Vorschlag Claude (Vergleichsbilder hell/dunkel gezeigt): Knöpfe, Kacheln und Produktzeilen leicht gewölbt (Verlauf hell oben → dunkler unten, feine Lichtkante oben, Kante/Schatten unten), Hauptknopf grün gewölbt; beim Antippen sinkt der Knopf 2 px ein. Felder und Symbol-Kästchen leicht vertieft (Schatten innen). Rein optisch, gleiche Grössen. Ehrlich: Geschmackssache, wirkt etwas verspielter/unruhiger als flach – darum als Wahl, nicht fest.
- Vorschlag: unter Darstellung Wahl «Stil»: Flach (Standard, wie jetzt) / 3D; passt mit allen Kontrast-Stufen, «Sehen» geht vor.
- **«Go» 09.12., umgesetzt:** Wahl «🧊 Stil» unter Darstellung nach «Kontrast» (`S.set.depth` flat/3d, Standard flat), Klasse `html.s3d` (`applyLook`). CSS-Block «Stil 3D» am Ende des Stils: Knöpfe, Auswahlknöpfe, Kacheln, Feld «Produkt» mit Verlauf (`--d3top` → `--soft` → `--d3bot`), Lichtkante oben (`--d3hi`), Kante und Schatten unten (`--d3lo`); Hauptknopf grün gewölbt mit dunkelgrüner Kante; Antippen = 2 px einsinken; Zeilen/Hinweise mit Kante; Felder und Symbol-Kästchen vertieft. Werte hell/dunkel getrennt, Farben folgen dem Kontrast. Dringend bleibt rot, «Sehen» bleibt flach. NEWS n52, Einstellungen-Führung (wofür, «Wenn es dir zu unruhig ist»), Test t62.

### Klassisch/Modern wählbar (Wunsch 09.12.2026, umgesetzt 09.12.)
- Rico 09.12.: «klassisch/modern wählbar».
- Verständnis Claude: «Klassisch» = Aussehen wie vor dem 09.12. (weisse Flächen, dünne Rahmen, weniger runde Ecken, grüne Rahmen um die Produkt-Symbole); «Modern» = wie jetzt.
- Ehrlicher Hinweis: Unter Darstellung gibt es schon «Kontrast» und «Stil». Ein dritter Schalter macht es unübersichtlich; «Kontrast: Stark» bringt die Rahmen schon zurück.
- Vorschlag: «Stil» auf drei Werte erweitern: Klassisch (wie früher) / Modern (Standard) / Modern 3D. Kontrast gilt dann nur für Modern.
- **«Go» 09.12., umgesetzt:** «🧊 Stil» steht jetzt vor «Kontrast» mit Klassisch (wie früher) / Modern / Modern 3D (`S.set.depth` classic/flat/3d, Standard flat). Klasse `html.classic` (`applyLook`); die Blöcke «Moderne Knöpfe» (`:where(html:not(.classic))`) und «Moderne Flächen»/Kontrast (`:not(.classic)`) gelten dann nicht → Aussehen wie vor dem 09.12. (mit alter Version verglichen: gleich). Kontrast bei Klassisch ausgegraut mit «(nur bei Modern)». NEWS n53, Führung «Stil» und «Kontrast» ergänzt, Test t63.

### «Modern 3D» deutlicher (Rückmeldung 09.12.2026, umgesetzt 09.12.)
- Rico 09.12.: «3d gewölbt sieh man kaum etwas».
- Grund: Im dunklen Modus ist die Wölbung zu schwach (dunkler Schatten auf dunklem Grund). Ausserdem bleibt die Kachel «Kategorie» bei der Eingabe flach (Regel für Symbol-Kästchen `.ic` überdeckt sie). Das wird mitbehoben.
- Vergleichsbilder gezeigt: Heute / Deutlich / Sehr deutlich (obere Hälfte heller wie Glas, dickere Kante unten, im Dunkeln hellgrüne Lichtseite).
- Frage an Rico: welche Stärke (Vorschlag «Sehr deutlich»).
- Rico schickte ein Bildschirmfoto (dunkel, leere Liste); Vorschlag «Sehr deutlich» + leeres Feld auch gewölbt.
- **«Go» 09.12., umgesetzt:** Block «Stil 3D» neu: Knöpfe/Kacheln wie Glas gewölbt (obere Hälfte heller, Lichtkante, Schatten innen unten, Kante 5 px), Hauptknopf grün mit Kante 5 px, Zeilen/leeres Feld/Hinweise mit Kante 4 px, Antippen sinkt 3 px ein; im Dunkeln hellgrüne Lichtseite. Kachel «Kategorie» jetzt auch gewölbt (`.ic:not(.tile)`), ohne grünen Rahmen. Führungstext «Stil» angepasst (findet auch «gewölbt»). Test t62 erweitert. Keine Neuheit (Design-Änderung).

### Instagram-Reel «Teil 2.5/14» (Wunsch 10.12.2026, erstellt 10.12.)
- Rico 10.12.: «Ein Reel für Insta, 2.5/14. Runterladen, Einstellungen, Funktionen mit Wegleitung. Feedback geben, sehr wichtig.»
- Erstellt (nicht im Repo, wie die 14 Reels): ca. 49 s, 1080×1920, ohne Musik. Haken «So startest du mit sEBU» → 📲 Runterladen (Begrüssung «Als App auf den Home-Bildschirm», ohne App-Store) → ⚙️ Einstellungen (Menü → Einstellungen → Darstellung: Textgrösse, Stil, Kontrast) → 🧭 Wegleitung (Einführung, Führung durch die App, Einstellung mit «Wofür geeignet» und «Wenn es nicht klappt») → 💬 Feedback «Sehr wichtig!» (Schild «Testphase» antippen → «Rückmeldung senden») → Schluss «Als Nächstes – Teil 3: Sprechen statt tippen». Begleittext mit Hashtags dazu.

### Liste teilen ohne Einrichtung (Wunsch 10.12.2026, umgesetzt 11.12.2026)
- Rico 10.12.: «Kann ich OneDrive Cloud brauchen – für die Verknüpfung von zwei Personen».
- Heute: Beide müssen eine Firebase-Datenbank-Adresse eintragen (Einrichtung ca. 5 Min.) und dann den Listen-Code. Das ist für normale Nutzer zu umständlich.
- Ehrliche Einschätzung OneDrive: nicht gut. Beide bräuchten ein Microsoft-Konto und müssten sich in sEBU bei Microsoft anmelden; sEBU müsste bei Microsoft registriert werden; Änderungen kämen nicht sofort (nur durch regelmässiges Nachfragen); das Anmelden in der Home-Bildschirm-App auf dem iPhone ist unzuverlässig.
- Vorschlag Claude: Firebase behalten, aber Ricos Datenbank fest in sEBU einbauen. Teilen = «Person einladen» → Link/QR-Code (WhatsApp); die zweite Person tippt den Link an und ist verbunden – ohne Konto, ohne Einrichtung. Gratis-Stufe von Firebase reicht für die Testphase. Dazu strengere Firebase-Regeln (nur einzelne Listen lesbar, keine Übersicht, Grössenlimit). Eigene Datenbank bleibt unter «Weitere Einstellungen» möglich.
- Rico 10.12.: «Wie kann man teilen einfach, was kostet das?»
- Ablauf-Vorschlag: «👥 Person einladen» → WhatsApp öffnet sich mit Link + kurzem Code → andere Person tippt den Link an → «Liste von Rico beitreten?» → Ja. Achtung iPhone: Links öffnen in Safari, die Home-Bildschirm-App hat einen eigenen Speicher → dort «Beitreten» mit «📋 Einfügen» (Code aus der Nachricht) bzw. QR-Code scannen, wenn man nebeneinander steht.
- Technik-Verbesserung: statt alle 5 s die ganze Liste holen (heute) eine Live-Verbindung (Firebase-Stream, nur Änderungen) → Änderungen sofort da, viel weniger Datenverkehr.
- Kosten (Firebase Realtime Database): Gratis-Stufe «Spark» = 1 GB Speicher, 10 GB Download pro Monat, 100 gleichzeitig offene Verbindungen; reicht für die Testphase (grob einige hundert Haushalte). Wird es überschritten, hält die Datenbank bis Monatsende an (keine Rechnung). Danach «Blaze» nach Verbrauch: ca. 1 USD pro GB Download, 5 USD pro GB Speicher pro Monat → bei 1000 teilenden Haushalten mit Live-Verbindung grob wenige Franken pro Monat; Budget-Warnung in Google Cloud einrichten.
- Rico 11.12.: «Go – Verbindung möglichst einfach machen und genau erklären. Android und iOS.»
- Umgesetzt 11.12.: Menü ⋮ → «👥 Liste teilen» (eigene Ansicht). «📨 Person einladen» öffnet das Teilen-Menü (WhatsApp usw.) mit Link + Code. Android: Link antippen → «✓ Beitreten». iPhone mit sEBU auf dem Home-Bildschirm: Code kopieren → sEBU öffnen → «Liste teilen» → «📋 Code einfügen» (liest die ganze Einladung). iPhone ohne App: direkt in Safari beitreten. Neue Nutzer sehen die Einladung vor der Begrüssung. «So geht’s – genau erklärt» (Android, iPhone, Wenn es nicht klappt) direkt in der Ansicht. Live-Verbindung (Firebase-Stream), Rückfall alle 5 s abfragen. Codes 12 Zeichen in Gruppen (ABCD-EFGH-JKMN), alte Codes gehen weiter. Bisherige Einstellung heisst jetzt «🔗 Eigene Datenbank» (Weitere Einstellungen). Test t64.
- 11.12.: Rico hat seine Firebase-Adresse geliefert → fest eingebaut (`FBDEF`). Jetzt können alle ohne Einrichtung einladen; Einladungen enthalten kein `db=` mehr (nur bei eigener anderer Datenbank).
- 11.12.: Strengere Firebase-Regeln erstellt: `docs/firebase-regeln.json`. Erlaubt nur `/lists/<Code>` (Kleinbuchstaben/Ziffern, Sicherungen `bak-…`), keine Übersicht aller Listen, nur Felder `items`/`t`/`by` (Sicherung `t`/`j` bis 5 MB), höchstens 1000 Produkte, Texte bis 2000 Zeichen, Unterfelder nur `rem`/`stores`. Geprüft mit dem Firebase-Emulator (26 Fälle erlaubt/gesperrt) und mit der echten App (Einladen, Beitreten, Abgleich, Sicherung: keine Anfrage abgelehnt). Ehrlich: Regeln verhindern Unsinn und Riesen-Daten, aber nicht, dass jemand sehr viele Listen anlegt – dafür bräuchte es eine Anmeldung (App Check), vorerst nicht nötig. Rico fügt sie in der Firebase-Konsole ein (Realtime Database → Regeln → Veröffentlichen).

### KI-Schlüssel gratis? (Frage 11.12.2026, wartet)
- Rico 11.12.: «Gibt es für den KI-Token keine Gratis-Möglichkeit?»
- Antwort: Claude hat kein dauerhaftes Gratis-Angebot. Gemini gratis ist für Apps mit Nutzern in der Schweiz nicht erlaubt (nur bezahlt) und Google nutzt Gratis-Anfragen selbst. Mistral gratis: Anfragen dürfen fürs Training verwendet werden → nur für Ricos eigene Tests, nicht für Nutzer.
- Vorschlag Claude: Ratgeber von Sonnet 5.5 (ca. 1 Rappen pro Frage) auf Haiku 5.5 umstellen (ca. 20× günstiger, 5 Dollar ≈ 10'000 Fragen). Später mit Abo ein gemeinsamer Schlüssel über einen kleinen Server (Rico zahlt), dann braucht niemand einen eigenen Schlüssel.
- Rico 11.12.: «Warten». Nichts gebaut.

### Kürzerer Einstieg (11.12.2026, umgesetzt)
- Rico 11.12.: «Was kann ich besser machen gegenüber der Konkurrenz?» → Vorschlag: Einstieg kürzen (vorher 6–7 Fragen vor der ersten Liste). «Wann würdest du die Anfangsfragen einbringen?» → Plan, Rico: «Ändere das».
- Umgesetzt: Home-Bildschirm-Frage bleibt zuerst (nur im Handy-Browser, sonst gehen auf dem iPhone Produkte verloren) → ein Bildschirm mit Name + Schriftgrösse + Knopf «Mühe mit Sehen oder Koordination?» → «Los geht’s» direkt zur Liste. Neue Nutzer starten mit Ansicht «Einfach».
- Später, wenn es passt: Führung als ruhige Zeile «👋 Neu hier?» (Starten/✕); Hand-Frage beim ersten Öffnen der Mengen-Räder (Rechts/Links/Beide, ✕ = rechts bleibt); ab dem 3. Öffnen «✨ Möchtest du mehr Funktionen sehen?» (Mehr zeigen / Selbst wählen / ✕). Alles nur einmal, alles wegtippbar.
- Bestehende Nutzer merken nichts davon. Statt «Kurze Führung (1 Min.)» steht «Eine kurze Führung zeigt dir, was sEBU alles kann», weil die ganze Führung länger als 1 Minute dauert. Keine Neuheit (NEWS), weil nur neue Nutzer betroffen sind. Test t65.

### Menü übersichtlicher (umgesetzt 11.12.2026)
- Rico 11.12.: «Kann man das Menü noch irgendwie anders organisieren, übersichtlicher?»
- Heute: Suchfeld + 10 Einträge untereinander (Einkaufsliste, Einkaufslisten, Liste teilen, Favoriten, Geschäfte, Kundenkarten, Aktionen, Ideen, Einstellungen, Weiterempfehlen) + «⋯ Mehr» mit 5 (Ratgeber, Anlässe, Stammartikel, Premium-KI, Test & Feedback). Fertiges und «Ist noch im Bau» gemischt; «Test & Feedback» (wichtig) versteckt unter «Mehr».
- Vorschlag Claude: Suchfeld bleibt; drei kleine Gruppen mit Überschrift: «Einkaufen» (Einkaufsliste, Einkaufslisten, Favoriten, Aktionen), «Unterwegs» (Geschäfte, Kundenkarten), «Gemeinsam» (Liste teilen, Weiterempfehlen); darunter Einstellungen und Test & Feedback (nach oben geholt); «▸ Im Bau» zugeklappt mit Ratgeber, Ideen, Anlässe, Stammartikel, Premium-KI. Kein Kachel-Raster (bricht bei grosser Schrift).
- Rico 11.12.: «go» → umgesetzt wie vorgeschlagen. Gruppen `MGRP`, `menuGroups()`; Überschriften `.mgh` (klein, grau, bei Menü «minimal» versteckt), Trennlinien `.msep`; ausgeblendete Einträge (Aktionen aus, Favoriten aus) fallen weg, leere Gruppe ohne Überschrift; «▸ Im Bau» (`more`) zugeklappt. Führung und Hilfe-Suche in der neuen Reihenfolge. Keine Neuheit (nur Anordnung). Test t66.
- Rico 11.12.: «Im Bau» antippen zeigt zuerst nur den Anfang, man muss scrollen → «ja go»: Menü scrollt nach dem Aufklappen von selbst nach unten; Höhe nach dem sichtbaren Bereich (nicht unter der Safari-Leiste). Test t66 (390×664 und 390×844).
- Dabei behoben: Bei kurzer Liste war das Menü unten abgeschnitten (`#app` mit `overflow-x:hidden` wurde zur Scroll-Box) → jetzt `overflow-x:clip`. Ebenso: Beim Einkauf steht ⋮ bei mittlerer Schrift links unter dem Titel, das Menü ragte links aus dem Bild → `menuFit()` öffnet es dann nach rechts.
- Rico 11.12. (Bildschirmfoto iPhone, grosse Schrift, ⋮ neben dem Untertitel): Menü ragte rechts aus dem Bild (im Testbrowser nicht nachstellbar; Safari verschob ⋮ offenbar nach der Berechnung). Behoben: Menü steht jetzt fest am Bildschirm (`position:fixed`), rechtsbündig unter ⋮, nie näher als 8 px am Rand; scrollt mit (`menuTop`), wird bei Drehen/Grössenänderung neu ausgerichtet. Gleiche Breite wie vorher. Test t66.
- Rico 11.12.: «Kontrolliere alle Menüs und Untermenüs auf solche Sachen» → automatischer Prüfer über alle Ansichten, Einstellungs-Sparten, Menü/«Im Bau», offene Eingabe und alle per Knopf erreichbaren Fenster (eine Stufe tief), bei 375 px/Schrift 32 (Menü «Gross»), 393/24, 320/40 (Sehen) und 430/16. Gefunden und behoben: Favoriten/Verlauf brachen Namen Buchstabe für Buchstabe um (jetzt wie Listenzeilen); Eingabe-Kacheln «Kategorie», «Fertig» abgeschnitten (kleiner, sonst 2 Spalten); Firebase-Beispiel unter «Eigene Datenbank» ragte hinaus; Fenster «Welche Liste?», «Kategorie wählen» (▸ ausserhalb), Kundenkarte (Nummer abgeschnitten), Neuheiten (langes Wort) zu breit; «⏹ Ladenname» ohne «…»; bei 320 px/Schrift 40 zusätzlich Textgrösse-Knopf «+», «＋ Eigene Hauptkategorie», Schalter am Zeilenende, Kategorie-Namenfeld. Allgemeine Regel: lange Wörter brechen um statt hinauszuragen (ausser Produktnamen und Kopfzeile). Keine Neuheit (Fehlerbehebung). Test t70. Hinweis: Der Prüfer läuft in Chromium; Safari-Eigenheiten (wie beim Menü) kann er nicht sehen.

### Noch übersichtlicher (umgesetzt 11.12.2026, Punkte 1 und 2)
- Rico 11.12.: «Was kann man sonst noch übersichtlicher machen?» → Vorschlag 1 Einstellungen «Einkaufsliste» kürzer, 2 nur ein Hinweis auf der Liste, 3 Darstellung ordnen. Rico: «1 2 3 go».
- 1 umgesetzt: «Einzeln wählen» (17 Schalter) ist zugeklappt (`liOne`, Knopf `#lione` «▸ Einzeln wählen · n von 17 an»), geht bei «Manuell» von selbst auf (beim Wählen und beim Öffnen der Sparte), «Einfach»/«Umfänglich» klappt zu. Führung (`#lione`, Schalter-Schritte klappen selbst auf), Hilfe-Suche und Sprung zu ausgeblendeten Knöpfen klappen ebenfalls auf. Der Schnellstart war schon eine einzige Auswahlzeile (keine Änderung).
- 2 umgesetzt: `hintOne()` zeigt von den ruhigen Hinweisen nur einen, Reihenfolge: Ladentyp in der Nähe, 🔥 Aktion, Erinnerung andere Läden, Standort speichern, Neu in sEBU, Führung/«Mehr Funktionen?». Der nächste kommt nach ✕ oder beim nächsten Öffnen. Immer sichtbar bleiben: Sendefehler beim Teilen, Ladenerkennung («Welcher Laden?», «Du scheinst bei …», 📍, In der Nähe), Einkaufsende «Noch offen», Fragen; eine «dauernde» Erinnerung (ohne ✕) steht zusätzlich. Keine Neuheit (Anordnung). Test t67.
- 3 (Darstellung ordnen): noch nicht genau festgelegt → Rückfrage an Rico.

### Gewünscht, noch nicht gebaut – Mehrere Listen teilen (11.12.2026)
- Heute: eine Teilen-Verbindung (`S.share`), es gehen alle Produkte aller Listen mit; die Listen-Namen (`S.lists`) werden nicht übertragen → beim anderen landet alles in «Allgemein» (`listOf` fällt bei unbekannter Liste auf L0 zurück).
- Rico 11.12.: «ja» zu 1 = Listen-Namen mitschicken, damit beim anderen die gleichen Listen erscheinen und jedes Produkt in der richtigen Liste steht.
- Rico 11.12.: «wenn ich im Verein verbinden möchte, ist das ein anderer Abschnitt» → auch 2 gewünscht: verschiedene Listen mit verschiedenen Personen teilen (z. B. Familie: Allgemein + Aligro; Verein: nur «Verein»). Vereinsmitglieder sollen nur ihre Liste sehen.
- Vorschlag Claude: beim «Person einladen» per Häkchen wählen, welche Listen die Person sieht; pro Einladung ein Code; eine Liste gehört höchstens zu einer Verbindung. Wartet auf Ricos Bestätigung, dann «go».
- Rico 11.12. (nach «ja go», vor dem Bauen geändert): «nur mit einer einzigen Verbindung. Das andere ist dann unter Anlässe.» → **Kein** Teilen in mehreren Gruppen. Teilen bleibt eine Verbindung. Gemeinsame Listen für Verein o. ä. gehören später zu «Anlässe» (Im Bau). Punkt 1 (Listen-Namen mitschicken) ist mit einer Verbindung möglich – Rückfrage an Rico.

### Listen 1:1 spiegeln (umgesetzt 11.12.2026)
- Rico 11.12.: «eins zu eins spiegeln. go» → Wer verbunden ist, sieht dieselben Einkaufslisten (Name, Laden), auch leere, neue, umbenannte und gelöschte. Welche Liste offen ist, bleibt pro Gerät.
- Technik: Datensatz bekommt `ls`; Abgleich wie bei Produkten (3-Wege gegen den letzten gemeinsamen Stand). Beitreten: eigene Listen bleiben und kommen dazu, gleich benannte werden zusammengelegt.
- Firebase-Regeln erweitert (`ls`; `items`/`ls` nur als Objekt) → Rico muss die neuen Regeln einmal einsetzen. Bis dahin sendet sEBU nach einer Ablehnung ohne Listen weiter (Produkte kommen an, Listen-Namen noch nicht).
- Geprüft: Emulator (Regeln 15 Fälle + 26 alte Fälle), echte App gegen Emulator (neue Regeln: Listen, Zusammenlegen, Umbenennen, Löschen; alte Regeln: Rückfall), Test t68. Neuheit n55.

### Gebaut – Rezept: Portionen «wie viel mal» (11.12.2026)
- Rico 11.12.: «Bei Rezepte noch eine Frage Portion, wie viel mal, Standard 1.»
- Vorschlag Claude: Im Bestätigungs-Fenster nach «Erkennen» (📋 Rezept) oben eine Zeile «🍽️ Wie viel mal? − 1 +» (Standard 1). Ändern rechnet alle Mengen sofort um (auch die Felder in der Liste); Zutaten ohne Menge (Salz, Pfeffer) bleiben, Stück werden aufgerundet (3 Eier × 1½ = 5 Eier). Gilt nur für Rezepte, nicht für «Sprechen».
- Rico 11.12.: «Dreh-Button wie bei Stückzahl» → Auswahl über ein waagrechtes Drehrad wie das Mengen-Rad (gleiche Hand-Einstellung, Klick pro Schritt), Standard 1.
- Rico 11.12.: «Ja, halbe Schritte» → Rad mit ½, 1, 1½ … bis 10 (Standard 1).
- Rico 11.12.: «Direkt im Fenster, go» → gebaut: Rad oben im Bestätigungs-Fenster, Mengen ändern sich beim Drehen sofort. Stück & Co. aufgerundet, g/ml ganz, Zutaten ohne Menge bleiben ohne; getippte Menge zählt beim aktuellen Faktor; «Text ändern» behält den Faktor, ein neues Rezept beginnt bei 1. Nur bei Rezept, nicht bei Sprache. NEWS n58, Führung/Hilfe-Suche («Portionen», «verdoppeln», «halbieren»), Test t71.
- Nebenbei behoben: Bei Schrift 40 auf schmalem Handy war das ✕ in den Zeilen (Rezept und Sprache) abgeschnitten – Menge, Einheit und ✕ rücken jetzt gemeinsam unter den Namen.
- Rico 12.12.: «Insta Teil 4 anzeigen» → «Ja, neu aufnehmen mit dem Rad». Reel Teil 4/14 neu erstellt (nicht im Repo, wie die anderen): ca. 24 s – Zutaten einfügen → Erkennen → Rad dreht von 1× auf 2× (400 g → 800 g Spaghetti, 3 → 6 Eier) → auf die Liste. Begleittext ergänzt: «Mehr Gäste? Am Rad drehen – und alles ist doppelt so viel. 🍽️»
