# AegisAI Security

AegisAI is a free, open-source cybersecurity threat and data-leak assistant built to flag suspicious activity across mobile, network, wireless, internal, and telecommunications channels.

## Features
- **100% Free & Open Source:** No paywalls, subscriptions, or billing tiers.
- **Multi-Channel Threat Triage:** Checks text, URLs, logs, and alerts for phishing, SIM/telecom hijacking indicators, wireless exposure, and credential leaks.
- **Privacy-First Local Storage:** Uses lightweight SQLite (`aegisai.db`) to store risk metadata without saving raw message content.

## Project Structure
```text
aegisai-security/
├── backend/
│   ├── db.py        # SQLite connection & scan event logging
│   └── main.py      # FastAPI endpoints (/health, /scan, /history)
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
