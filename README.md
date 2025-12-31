# 🛡️ Automated SAST & Vulnerability Analysis Pipeline

![License](https://img.shields.io/badge/license-MIT-blue.svg) ![Build Status](https://img.shields.io/badge/build-passing-brightgreen.svg) ![Tech Stack](https://img.shields.io/badge/tech-React%20%7C%20FastAPI%20%7C%20n8n%20%7C%20Gemini-orange)

An automated **Static Application Security Testing (SAST)** and reverse engineering pipeline. This tool bridges the gap between manual reverse engineering and automated auditing by ingesting binary executables (`.exe`), decompiling them via **Headless Ghidra**, and using **Google Gemini 1.5 Pro** to perform semantic vulnerability analysis.

> **Key Capability:** Can be used to verify patch efficacy by comparing pre-patch and post-patch binaries for remediation of specific CVEs.

---

## 🏗️ System Architecture

The system operates on a microservice architecture orchestrated by **n8n**, ensuring modularity and scalability.

```mermaid
graph TD
    subgraph Client ["🖥️ Client Side (React)"]
        UI[User Interface]
        File[File Upload]
    end

    subgraph Orchestration ["⚙️ Automation (n8n)"]
        Webhook[Webhook Receiver]
        Router{Route Logic}
        Response[Response Handler]
    end

    subgraph Analysis_Engine ["🛡️ Analysis Engine (Docker/HF Spaces)"]
        Ghidra[Headless Ghidra]
        Decompiler[Decompiler Service]
    end

    subgraph Intelligence ["🧠 AI & Storage"]
        Gemini[Google Gemini 1.5 Flash]
        DB[(PostgreSQL DB)]
    end

    %% Workflow Connections
    UI -->|1. Upload Binary (.exe)| Webhook
    Webhook --> Router
    Router -->|2. Send Binary| Ghidra
    Ghidra -->|3. Extract C Code| Decompiler
    Decompiler -->|4. Return Source| Router
    Router -->|5. Send Code Prompt| Gemini
    Gemini -->|6. SAST Report| Router
    Router -->|7. Log Vulnerabilities| DB
    Router -->|8. Return Report (JSON/Text)| Response
    Response -->|9. Display Results| UI

    %% Styling
    style Client fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style Orchestration fill:#fff3e0,stroke:#ff6f00,stroke-width:2px
    style Analysis_Engine fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    style Intelligence fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
```

---

## 🚀 Key Features

* **Automated Decompilation:** Leverages **Headless Ghidra** inside a Docker container to strip binaries to C pseudo-code without user intervention.
* **AI-Powered Vulnerability Scanning:** Uses **Gemini 1.5** to detect logic flaws, buffer overflows (CWE-121), and insecure API usage that regex scanners often miss.
* **Smart Filtering:** Custom prompt engineering filters out standard compiler boilerplate (MinGW/CRT artifacts) to reduce false positives.
* **Database Logging:** All reports and source code are indexed in **PostgreSQL** for historical tracking and audit trails.
* **Interactive Frontend:** A clean **React.js** interface allows users to upload files and view real-time analysis reports via Webhooks.

---

## 🛠️ Tech Stack

| Component | Technology |
| :--- | :--- |
| **Frontend** | React.js, Tailwind CSS (Hosted on Vercel) |
| **Orchestration** | n8n Workflow Automation |
| **Analysis Engine** | Ghidra (Headless), Java, Python (FastAPI) |
| **Infrastructure** | Docker, Hugging Face Spaces (Linux Containers) |
| **AI Model** | Google Gemini 1.5 Flash (via API) |
| **Database** | PostgreSQL (NeonDB / Supabase) |

---

## ⚙️ Installation & Setup

### Prerequisites
* Docker Desktop
* Node.js v18+
* Google Gemini API Key
* PostgreSQL Database URL

### 1. Analysis Engine (Backend)
The decompiler runs as a Dockerized API service.

```bash
# Clone the repository
git clone [https://github.com/siddhantlal/app_vulnfinder.git](https://github.com/siddhantlal/app_vulnfinder.git)
cd app_vulnfinder/backend

# Build the Docker image (Includes Ghidra & Java dependencies)
docker build -t ghidra-server .

# Run the container locally
docker run -p 7860:7860 ghidra-server
```

### 2. Frontend (React)
```bash
cd ../frontend
npm install
npm start
```

### 3. Workflow (n8n)
1.  Import the `workflow.json` file found in the `/n8n` folder of this repo.
2.  Set your Credentials in n8n for **Postgres** and **Google Gemini**.
3.  Update the **Webhook URL** in the React Frontend (`App.tsx`) to match your n8n Production URL.

---

## 🛡️ Example Audit Report

The tool generates ISO-standard text reports for easy integration into CLI workflows or dashboards.

```text
================================================================================
                     AUTOMATED VULNERABILITY AUDIT REPORT                       
================================================================================

[ 1. AUDIT SUMMARY ]
The program accepts user input via command line arguments but fails to validate 
length before copying to a fixed-size stack buffer.

[ 2. SEVERITY ASSESSMENT ]
OVERALL RATING: HIGH RISK
CONFIDENCE: High

[ 3. VULNERABILITY SCAN ]
[-] BUFFER SAFETY: FAIL
    > Details: Function 'FUN_004015a' uses strcpy() on argv[1] without bounds check.
      Risk: Stack Buffer Overflow (CWE-121).

[-] INPUT VALIDATION: FAIL
    > Details: No sanitization of special characters before printf().
      Risk: Format String Vulnerability.

[ 4. REMEDIATION ]
ISSUE #1: Stack Buffer Overflow
   Remediation: Replace unsafe 'strcpy' with 'strncpy_s' or 'StringCbCopy'.
```

---

## 📄 License
Distributed under the MIT License. See `LICENSE` for more information.

---

### 👨‍💻 Author
**Siddhant Lal**
* [GitHub Profile](https://github.com/siddhantlal)
* [LinkedIn](https://www.linkedin.com/in/siddhantlal/)
