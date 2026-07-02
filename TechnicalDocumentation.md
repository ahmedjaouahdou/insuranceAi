# Technische Dokumentation

## Projektübersicht

Das System wurde als modulare Multi-Agenten-Anwendung entwickelt. Jeder Agent übernimmt genau eine Aufgabe und kann unabhängig erweitert oder ausgetauscht werden.

---

# 1. Klassifizierungs-Agent

Datei:

```
classifier.py
```

Aufgabe:

- Analyse jeder eingehenden Kundenanfrage
- Entscheidung, ob es sich um eine allgemeine Frage oder um eine Beschwerde handelt
- Weiterleitung an den passenden Agenten

Für die Klassifizierung verwenden wir ein kleines Modell(llama-3.1-8b-instant), da die Aufgabe nicht kompliziert ist.

---

# 2. Frage-Agent (RAG)

Datei:

```
question_agent.py
```

Aufgabe:

Beantwortung allgemeiner Versicherungsfragen anhand interner Dokumente.

Verwendete Dokumente:

- claims.txt
- tariffs.txt
- faq.txt

Technischer Ablauf:

1. Dokumente laden
2. Recursive Character Splitting
3. BM25-Suche
4. Auswahl der drei relevantesten Textabschnitte
5. Antwortgenerierung mit dem LLM

Für dieses Proof of Concept wurde bewusst auf eine Vektordatenbank verzichtet, da nur wenige Dokumente verarbeitet werden.
Wir verwenden hier das leistungsfähigere Modell(llama-3.3-70b-versatile) für bessere Ergebnisse.
---

# 3. Complaint-Agent

Datei:

```
complaint_agent.py
```

Aufgaben:

- Analyse eingehender Beschwerden
- Bestimmung des Schweregrades (LOW, MEDIUM, HIGH)
- Ermittlung der Beschwerdekategorie
- Erstellung einer kurzen Zusammenfassung

Die strukturierte Ausgabe erfolgt mit Pydantic und LangChain Structured Output.

Anschließend wird anhand des Schweregrades eine passende Antwortvorlage ausgewählt und mithilfe des LLM personalisiert.

Die Vorlagen befinden sich in:

```
templates.py
```

Nach der Antwortgenerierung wird die Beschwerde automatisch in der Datenbank gespeichert.

---

# 4. Datenbank

Datei:

```
database.py
```

Verwendete Datenbank:

SQLite

Gespeicherte Informationen:

- Beschwerdetext
- Kategorie
- Schweregrad
- Bearbeitungsstatus
- Erstellungsdatum

SQLAlchemy übernimmt die automatische Erstellung und Verwaltung der Datenbank.

---

# 5. Monitoring-Agent

Datei:

```
monitor_agent.py
```

Aufgaben:

- Einlesen aller gespeicherten Beschwerden
- Zählen der Kategorien
- Analyse der Schweregrade
- Erkennen auffälliger Entwicklungen

Der Agent erstellt täglich eine Zusammenfassung aller Beschwerden.

Wird eine definierte Anzahl kritischer Beschwerden überschritten, wird automatisch ein Alarm ausgelöst.

---

# 6. Supervisor-Agent

Datei:

```
supervisor_agent.py
```

Aufgaben:

- Erstellung einer Management-Zusammenfassung mit dem LLM
- Priorisierung der wichtigsten Beschwerden
- Automatischer Versand einer Eskalations-E-Mail an den Vorgesetzten

Der E-Mail-Versand erfolgt über Gmail SMTP mit einem App-Passwort.

---

# 7. Hauptprogramm

Datei:

```
main.py
```

Das Hauptprogramm verbindet alle Komponenten des Systems.

Ablauf:

1. Eingang einer Kundenanfrage
2. Klassifizierung als Frage oder Beschwerde
3. Weiterleitung an den passenden Agenten
4. Antwortgenerierung
5. Speicherung von Beschwerden
6. Tägliche Analyse der Datenbank
7. Automatischer Versand einer Eskalations-E-Mail bei kritischen Entwicklungen

---

# Verwendete Bibliotheken

- LangChain
- Pydantic
- SQLAlchemy
- SQLite
- rank-bm25
- RecursiveCharacterTextSplitter
- python-dotenv
- smtplib

---

# Annahmen

- Es handelt sich um einen Proof of Concept.
- Es werden ausschließlich lokale Testdaten verwendet.
- Die Wissensbasis besteht aus drei Beispieldokumenten.
- Die Datenbank ist lokal gespeichert.
- Es erfolgt keine Anbindung an produktive Unternehmenssysteme.

---

# Designentscheidungen

Für dieses Projekt wurden bewusst einfache und leicht verständliche Technologien gewählt.

- Ein kleineres LLM übernimmt die Klassifizierung, um Kosten gering zu halten.
- Für den Frage-Agenten wurde BM25 anstelle einer Vektordatenbank verwendet, da nur wenige Dokumente verarbeitet werden.
- Mehrere spezialisierte KI-Agenten sorgen für eine klare Trennung der Verantwortlichkeiten.
- Strukturierte LLM-Ausgaben mit Pydantic ermöglichen eine zuverlässige Weiterverarbeitung.
- SQLite bietet eine einfache lokale Speicherung ohne zusätzliche Infrastruktur.
- Das modulare Design ermöglicht eine spätere Erweiterung, beispielsweise durch eine Vektordatenbank, ein CRM-System oder Microsoft Power Automate.