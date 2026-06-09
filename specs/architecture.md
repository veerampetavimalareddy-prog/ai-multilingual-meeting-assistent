# System Architecture

## Overview

The AI Real-Time Multilingual Meeting Assistant enables participants speaking different languages to communicate effectively through speech transcription, translation, and AI-generated meeting insights.

---

# Architecture Diagram

User Speech
↓
Audio Recorder
↓
Audio File (.wav)
↓
Whisper Speech-to-Text
↓
Transcript
↓
Language Detection
↓
Translation Engine
↓
Translated Transcript
↓
Gemini AI
├── Summary Generation
├── Action Item Extraction
└── Key Decisions
↓
Streamlit Interface
↓
SQLite Database

---

# Components

## 1. Speech Processing Layer

Responsible for:

* Recording audio
* Converting speech to text
* Detecting language

Technologies:

* sounddevice
* scipy
* Whisper
* langdetect

Files:

* recorder.py
* transcriber.py
* language_detector.py

---

## 2. Translation Layer

Responsible for:

* Translating transcripts
* Supporting multiple languages

Technologies:

* deep-translator

Files:

* translator.py

---

## 3. AI Processing Layer

Responsible for:

* Meeting summaries
* Action items
* Meeting notes

Technologies:

* Gemini API

Files:

* summarizer.py
* action_items.py

---

## 4. User Interface Layer

Responsible for:

* User interaction
* Displaying outputs
* Language selection

Technologies:

* Streamlit

Files:

* app.py
* streamlit_pages.py

---

## 5. Storage Layer

Responsible for:

* Meeting history
* Summaries
* Action items

Technologies:

* SQLite

Files:

* db.py

---

# Data Flow

Step 1:
User records speech.

Step 2:
Audio saved temporarily.

Step 3:
Whisper converts audio into text.

Step 4:
Language detector identifies spoken language.

Step 5:
Translation engine translates transcript.

Step 6:
Gemini generates summary and action items.

Step 7:
Results displayed in Streamlit.

Step 8:
Meeting data stored in SQLite.

---

# Deployment Architecture

User Browser
↓
Streamlit Cloud
↓
Python Backend
↓
Whisper + Gemini + Translation Services
↓
SQLite Database
