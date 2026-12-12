# AegisAI — AI Cybersecurity & Leak Prevention Platform

AegisAI is a unified **Web Dashboard**, **Mobile Shield**, and **FastAPI Security Engine** built to detect and prevent data leaks across applications, codebases, internal/wireless networks, and telecom smishing threats. Designed for **US & UK** users with tiered SaaS subscriptions (**Free Starter $0/mo**, **Pro Shield $19/mo**, and **Enterprise / Team $79/mo**) powered by Stripe.

## Key Capabilities

* **App & Code Leak Scanner:** Detects exposed API keys (AWS, GitHub, Stripe), hardcoded secrets, private keys, and insecure HTTP endpoints.
* **Network & Wireless Guard:** Inspects target domains, DNS resolution, SSL/TLS certificates, and unencrypted transport risks.
* **Telecom & SIM Shield:** Analyzes incoming SMS messages and links for smishing triggers, redirects, and spoofed sender IDs.
* **AI Threat Assistant:** English-first security assistant for triage, hardening, and incident response.
* **SaaS Subscriptions (Stripe):** Supports **Free Starter ($0/mo)**, **Pro Shield ($19/mo)**, and **Enterprise / Team ($79/mo)** plans with SQLite persistence.

## Repository Structure

```text
aegisai-security/
├── README.md
├── .env.example
├── .gitignore
├── backend/
│   ├── main.py
│   ├── billing.py
│   ├── database.py
│   └── requirements.txt
├── frontend/
│   └── index.html
└── mobile/
    └── App.js

Quick start 
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
