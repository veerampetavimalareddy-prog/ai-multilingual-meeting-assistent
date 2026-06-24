# Contributing Guide

Thank you for your interest in contributing to the AI Real-Time Multilingual Meeting Assistant.

This document describes the development workflow, coding standards, and contribution process for the project.

---

# Project Overview

The AI Real-Time Multilingual Meeting Assistant enables multilingual communication through:

* Speech-to-text conversion
* Language translation
* AI-generated meeting summaries
* Action item extraction
* Meeting history management

---

# Development Workflow

## Branch Strategy

Never commit directly to the main branch.

Create feature branches:

feature/audio-translation

feature/ai-dashboard

Example:

git checkout -b feature/new-feature

---

# Commit Message Format

Use meaningful commit messages.

Examples:

feat: add speech transcription module

feat: implement translation service

fix: resolve language detection bug

docs: update project documentation

---

# Pull Request Process

1. Update your branch with the latest changes.
2. Ensure code runs successfully.
3. Resolve all merge conflicts.
4. Submit a Merge Request.
5. Wait for review before merging.

---

# Coding Standards

## Python

* Follow PEP 8.
* Use descriptive variable names.
* Write reusable functions.
* Add comments where necessary.

Example:

def translate_text(text):
"""Translate text to target language."""
pass

---

# Testing

Before submitting changes:

* Run the application locally.
* Verify translation works.
* Verify summaries are generated.
* Verify database operations succeed.

Example:

streamlit run app.py

---

# Project Structure

src/

├── speech/

├── translation/

├── ai/

├── database/

└── ui/

---

# Reporting Issues

When reporting issues include:

* Description
* Steps to reproduce
* Expected result
* Actual result
* Screenshots if applicable

---

# Contributors

Person 1

* Speech Processing
* Translation
* Specifications

Person 2

* AI Processing
* UI Development
* Database
* Deployment

---

Thank you for contributing.
