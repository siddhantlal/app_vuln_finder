# 🛡️ Automated SAST & Vulnerability Analysis Pipeline

![License](https://img.shields.io/badge/license-MIT-blue.svg) ![Build Status](https://img.shields.io/badge/build-passing-brightgreen.svg) ![Tech Stack](https://img.shields.io/badge/tech-React%20%7C%20FastAPI%20%7C%20n8n%20%7C%20Gemini-orange)

An automated **Static Application Security Testing (SAST)** and reverse engineering pipeline. This tool bridges the gap between manual reverse engineering and automated auditing by ingesting binary executables (`.exe`), decompiling them via **Headless Ghidra**, and using **Google Gemini 1.5 Pro** to perform semantic vulnerability analysis.

> **Key Capability:** Can be used to verify patch efficacy by comparing pre-patch and post-patch binaries for remediation of specific CVEs.

---

## 🚀 Key Features

* **Automated Decompilation:** Leverages **Headless Ghidra** inside a Docker container to strip binaries to C pseudo-code without user intervention.
* **AI-Powered Vulnerability Scanning:** Uses **Gemini 1.5** to detect logic flaws, buffer overflows (CWE-121), and insecure API usage that regex scanners often miss.
* **Smart Filtering:** Custom prompt engineering filters out standard compiler boilerplate (MinGW/CRT artifacts) to reduce false positives.
* **Real-Time Linear Analysis:** Streamlined architecture that processes files and returns ISO-standard reports instantly to the frontend.
* **Interactive Frontend:** A clean **React.js (Vite)** interface allows users to upload files and view real-time analysis reports via Webhooks.

---

## 🛠️ Tech Stack

| Component | Technology |
| :--- | :--- |
| **Frontend** | React.js, Tailwind CSS, Vite (Hosted on Vercel) |
| **Orchestration** | n8n Workflow Automation |
| **Analysis Engine** | Ghidra (Headless), Java, Python (FastAPI) |
| **Infrastructure** | Docker, Hugging Face Spaces (Linux Containers) |
| **AI Model** | Google Gemini 1.5 Flash (via API) |

---

## ⚙️ Installation & Setup

### Prerequisites
* Docker Desktop
* Node.js v18+
* Google Gemini API Key

### 1. Analysis Engine (Backend)
The decompiler runs as a Dockerized API service found in the `backend/` directory.

```bash
# Navigate to the backend folder
cd backend

# Build the Docker image (Includes Ghidra, Java & Python dependencies)
docker build -t ghidra-server .

# Run the container locally
docker run -p 7860:7860 ghidra-server
```

### 2. Frontend (React + Vite)
The user interface is located in the `frontend/` directory.

```bash
# Navigate to the frontend folder
cd ../frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

### 3. Workflow (n8n)
1.  Locate the `workflow.json` file inside the `n8n/` folder of this repository.
2.  Import this file into your **n8n** instance.
3.  Set your Credentials in n8n for **Google Gemini**.
4.  Update the **Webhook URL** in the React Frontend (`src/App.tsx`) to match your n8n Production URL.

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
