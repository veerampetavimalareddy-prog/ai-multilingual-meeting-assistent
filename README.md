# AI Real-Time Multilingual Meeting Assistant

## Overview

AI Real-Time Multilingual Meeting Assistant is a Streamlit-based web application that helps users communicate across language barriers during meetings.

The application can:

* Convert speech to text
* Detect spoken language
* Translate speech into another language
* Generate AI-powered meeting summaries
* Extract action items automatically
* Store meeting history

---

## Problem Statement

Multilingual meetings often face communication challenges due to language differences. Participants may also spend time manually taking notes and documenting discussions.

This project solves these problems by providing real-time translation and automated meeting documentation.

---

## Features

### Speech-to-Text

Convert spoken audio into text using Whisper.

### Language Translation

Translate transcripts into multiple languages.

Supported Languages:

* English
* Telugu
* Hindi
* Tamil
* Kannada
* Malayalam

### AI Meeting Summary

Generate concise summaries of discussions.

### Action Item Extraction

Identify tasks and responsibilities discussed during meetings.

### Meeting History

Store transcripts, summaries, and action items for future reference.

---

## Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### AI Models

* Whisper
* Gemini API

### Translation

* Deep Translator

### Database

* SQLite

---

## Project Structure

ai-multilingual-meeting-assistant/

├── app.py

├── requirements.txt

├── README.md

├── .gitignore

├── specs/

│ ├── project.md

│ ├── architecture.md

│ ├── user-stories.md

│ └── tasks.md

├── src/

│ ├── speech/

│ ├── translation/

│ ├── ai/

│ ├── database/

│ └── ui/

---

## Installation

### Clone Repository

git clone <repository-url>

cd ai-multilingual-meeting-assistant

### Create Virtual Environment

python -m venv venv

### Activate Environment

Windows:

venv\Scripts\activate

Linux/Mac:

source venv/bin/activate

### Install Dependencies

pip install -r requirements.txt

---

## Run Application

streamlit run app.py

---

## Future Enhancements

* Real-time live captions
* Voice translation output
* Multi-user meeting rooms
* Speaker identification
* Meeting analytics

---

## Team
- Charvi
- Vimala

Hackathon Project

AI Real-Time Multilingual Meeting Assistant
