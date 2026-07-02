# KI-gestützte Automatisierung der Bearbeitung von Kundenanfragen im Versicherungsbereich

## Projektübersicht

Dieses Projekt ist ein Proof of Concept zur Automatisierung eines wiederkehrenden Geschäftsprozesses im Kundenservice einer Versicherung.

Das System verarbeitet eingehende Kundenanfragen automatisch und entscheidet, ob es sich um eine allgemeine Frage oder um eine Beschwerde handelt. Anschließend wird die Anfrage von einem passenden KI-Agenten bearbeitet.

Zusätzlich werden Beschwerden gespeichert, ausgewertet und bei auffälligen Entwicklungen automatisch an einen Vorgesetzten gemeldet.

---

# Problemstellung

Versicherungen erhalten täglich viele Kundenanfragen.

Die manuelle Bearbeitung verursacht unter anderem:

- hohen Zeitaufwand
- wiederkehrende Standardaufgaben
- unterschiedliche Antwortqualität
- fehlende automatische Auswertung von Beschwerden
- verzögerte Information der Teamleitung bei kritischen Entwicklungen

Insbesondere Standardfragen sowie wiederkehrende Beschwerden eignen sich sehr gut für eine Automatisierung.

---

# Ziel der Lösung

Ziel des Projekts ist die Entwicklung eines automatisierten Systems, das

- Kundenanfragen automatisch klassifiziert,
- Standardfragen selbstständig beantwortet,
- Beschwerden professionell beantwortet,
- Beschwerden in einer Datenbank speichert,
- Beschwerdetrends erkennt,
- und bei einer erhöhten Anzahl kritischer Beschwerden automatisch eine E-Mail an einen Vorgesetzten sendet.

Es handelt sich um einen Proof of Concept und nicht um eine produktive Unternehmenslösung.

---

# Systemarchitektur

Das System besteht aus mehreren spezialisierten KI-Agenten.

```text
                   Kunde
                       │
                       ▼
             Klassifizierungs-Agent
            (Frage oder Beschwerde?)
                       │
         ┌─────────────┴─────────────┐
         │                           │
         ▼                           ▼
   Frage erkannt               Beschwerde erkannt
         │                           │
         ▼                           ▼
     RAG-Agent                 Complaint-Agent
         │                           │
         ▼                           ▼
  Antwort erzeugen          Analyse der Beschwerde
                                     │
                                     ▼
                           Speicherung in SQLite
                                     │
                                     ▼
                             Monitoring-Agent
                              (Alarmprüfung)
                                     │
                       ┌─────────────┴─────────────┐
                       │                           │
                       ▼                           ▼
                     Alarm                     Kein Alarm
                 (Eskalation)                 (Normalfall)
                       │                           │
                       ▼                           ▼
                Supervisor-Agent                 Ende
                    (E-Mail)
```

---

# Verwendete Technologien

- Python
- LangChain
- Grok LLM
- SQLite
- SQLAlchemy
- BM25 Retrieval
- Recursive Character Text Splitting
- Pydantic
- SMTP (Gmail)
- python-dotenv

---

# Projektstruktur

```text
insuranceAi/
├── database/                 
│   ├── complaints.db         SQLite-Datenbankdatei
│   ├── database.py           Datenbanklogik und -funktionen
│   └── testdb.py             Skript zum Testen der Datenbank
├── documents/                Wissensbasis für den RAG-Agent
│   ├── claims.txt
│   ├── faq.txt
│   └── tariffs.txt
├── src/                      
│   ├── classifier.py         Klassifizierung von eingehenden Nachrichten
│   ├── complaint_agent.py    Bearbeitung von Beschwerden
│   ├── llm.py                Verbindung zum LLM
│   ├── main.py               Hauptprogramm
│   ├── monitor_agent.py      Analyse aller Beschwerden
│   ├── question_agent.py     Beantwortung von Fragen
│   ├── supervisor_agent.py   Erstellung und Versand der E-Mail
│   └── templates.py          Antwortvorlagen
├── .env                      Umgebungsvariablen (API-Keys, Passwörter)
├── README.md                 Projektdokumentation
├── TechnicalDocumentation.md Technische Entscheidungen
└── requirements.txt          Python-Abhängigkeiten


```
# Ausführung

1. Abhängigkeiten installieren

```bash
pip install -r requirements.txt
```

2. `.env` Datei anlegen

```
GROK_API_KEY=...
SENDER_ADDRESS=...
SENDER_PASSWORD=...
SUPERVISOR_EMAIL=...
```

3. Projekt starten

```bash
python -m src.main
```

---

# Mögliche Erweiterungen

- Einsatz einer Vektordatenbank (z. B. ChromaDB oder FAISS)
- Dokumente in einem Sharepoint
- Dashboard zur Visualisierung der Beschwerden
- Unterstützung mehrerer Sprachen
- Anbindung an Microsoft Outlook oder Microsoft Power Automate