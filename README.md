# DataForge AI - Governance & Ingestion Engine

A Python-based backend service designed to ingest raw data streams and route them to a secure processing pipeline with unique transaction tracking.

## Technical Stack
- **Language:** Python
- **Framework:** Flask
- **Automation:** Requests library for API testing
- **Identification:** UUID4 for transaction tracking

## How to Run
1. Start the server: `python3 app.py`
2. Run the automation test: `python3 test_pipeline.py`

## Features
- Secure POST endpoint for data ingestion.
- Automated unique transaction ID generation.
- Real-time logging of incoming data packets.