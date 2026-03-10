# Sales-to-Ops Automation Engine 🚀

Dieses Projekt demonstriert eine robuste, modulare Prozessautomatisierung zwischen Sales-Systemen (CRM) und operativen Einheiten (Buchhaltung/Projektmanagement). Entwickelt mit Fokus auf **Resilienz** und **Compliance**, wie sie in hochregulierten Branchen wie dem Versicherungswesen gefordert wird.

---

## 🛠 Features & Kernkompetenzen

- **Single Source of Truth (SSOT):** Automatisierte Datensynchronisation zur Vermeidung von Medienbrüchen und manuellen Übertragungsfehlern.
- **Enterprise Logging (Audit Trail):** Lückenlose Dokumentation aller Transaktionen im JSON-Format inklusive Transaction-IDs – bereit für Compliance-Audits.
- **Resilienz & Error-Handling:** Implementierte Retry-Logik für API-Schnittstellen (simuliertes Handling von 403/500 Fehlern), um Geschäftskontinuität zu garantieren.
- **Datenvalidierung:** Proaktive Prüfung von Datensätzen vor der Verarbeitung zur Sicherung der Datenqualität.

---

## 📂 Architektur

| Datei / Ordner | Beschreibung |
|---|---|
| `main.py` | Zentrale Prozesssteuerung |
| `crm_client.py` | CRM-Anbindung (HubSpot Mock) |
| `invoice_client.py` | Buchhaltungs-API mit Retry-Logik |
| `project_board.py` | IT Projekt-Board Erstellung |
| `validator.py` | Business-Logic zur Qualitätsprüfung |
| `audit.py` | Strukturiertes JSON-Audit-Logging |
| `config.py` | Zentrale Konfiguration & Logging-Setup |
| `logs/` | Revisionssichere Audit-Logs |
| `failed_syncs/` | Automatische Recovery-Queue für fehlgeschlagene Transaktionen |

---

## 💡 Bezug zu RPA & Low-Code

Obwohl hier Python als Core-Technologie genutzt wird, folgt die Architektur den Prinzipien moderner **RPA (Robotic Process Automation)** und **LCDP** Lösungen:

1. **End-to-End Automatisierung:** Nahtlose Verbindung disparater Systeme.
2. **Exception Handling:** Professioneller Umgang mit Systemausfällen.
3. **Skalierbarkeit:** Modularer Aufbau für einfache Erweiterbarkeit um weitere Geschäftsprozesse.

---

## 🚀 Quickstart

```bash
# Dependencies installieren
pip install -r requirements.txt

# Automatisierung starten
python main.py
```
