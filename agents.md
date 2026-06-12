# AGENTS.md

## Project

AI Real-Time Multilingual Meeting Assistant

---

# Overview

This project uses multiple development agents (team responsibilities) to build and maintain the application.

The application provides:

* Speech-to-text conversion
* Language translation
* AI-generated summaries
* Action item extraction
* Meeting history management

---

# Agent 1: Speech & Translation Agent

Owner: Person 1

Responsibilities:

* Audio recording
* Speech transcription
* Language detection
* Translation
* Project specifications

Managed Files:

src/speech/recorder.py

src/speech/transcriber.py

src/speech/language_detector.py

src/translation/translator.py

specs/

Deliverables:

* Working audio pipeline
* Accurate transcription
* Language identification
* Translation support

---

# Agent 2: AI Processing Agent

Owner: Person 2

Responsibilities:

* Meeting summaries
* Action item extraction
* AI integration

Managed Files:

src/ai/summarizer.py

src/ai/action_items.py

Deliverables:

* Meeting summaries
* Action items
* AI-generated insights

---

# Agent 3: UI Agent

Owner: Person 2

Responsibilities:

* Streamlit interface
* User experience
* Integration of outputs

Managed Files:

app.py

src/ui/

Deliverables:

* Functional dashboard
* Responsive layout
* User interaction flow

---

# Agent 4: Database Agent

Owner: Person 2

Responsibilities:

* Database design
* Meeting history storage
* Data retrieval

Managed Files:

src/database/db.py

Deliverables:

* SQLite integration
* Meeting persistence
* Query functions

---

# Communication Rules

Agents must:

* Keep modules independent.
* Avoid modifying another agent's files unless required.
* Document significant changes.
* Resolve merge conflicts before merging.

---

# Integration Workflow

Speech Agent

↓

Translation Agent

↓

AI Agent

↓

UI Agent

↓

Database Agent

↓

Deployment

---

# Deployment Agent

Owner: Person 2

Responsibilities:

* Streamlit deployment
* Environment configuration
* Dependency management

Deployment Target:

Streamlit Community Cloud

---

# Success Criteria

The project is considered complete when:

* Speech is transcribed successfully.
* Translation is generated correctly.
* AI summary is generated.
* Action items are extracted.
* Meeting history is stored.
* Application is deployed successfully.

---

Version: 1.0
