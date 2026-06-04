# AI-Powered Master Data Management (MDM) Pipeline

An enterprise-ready product data cleansing and data governance pipeline built using **FastAPI** and **Gemini (via the Google GenAI SDK)**. 

## Features
- **Semantic Text Cleansing:** Automatically repairs vendor brand typos (e.g., `Nke` to `Nike`, `Smsung` to `Samsung`) and extracts attributes.
- **Structured Data Extraction:** Converts messy, unstructured text string inputs into standard, valid JSON payloads based on an expected schema.
- **Programmatic Data Governance:** Implements custom data quality gates to automatically flag records missing mandatory master attributes before they hit core systems.
- **Asynchronous Microservice Hub:** Exposes high-performance web endpoints using FastAPI to allow seamless communication between batch scripts and the AI engine.

## Tech Stack
- **Backend Framework:** FastAPI / Uvicorn
- **AI Integration:** Google GenAI SDK (`gemini-2.5-flash`)
- **Automation Client:** Python `requests` & `csv` libraries
