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
    UI -->|"1. Upload Binary (.exe)"| Webhook
    Webhook --> Router
    Router -->|"2. Send Binary"| Ghidra
    Ghidra -->|"3. Extract C Code"| Decompiler
    Decompiler -->|"4. Return Source"| Router
    Router -->|"5. Send Code Prompt"| Gemini
    Gemini -->|"6. SAST Report"| Router
    Router -->|"7. Log Vulnerabilities"| DB
    Router -->|"8. Return Report (JSON/Text)"| Response
    Response -->|"9. Display Results"| UI

    %% Styling
    style Client fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style Orchestration fill:#fff3e0,stroke:#ff6f00,stroke-width:2px
    style Analysis_Engine fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    style Intelligence fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
