# SOFTWARE REQUIREMENTS SPECIFICATION (SRS)
## Knowledge Driven IoT Fault Diagnosis Assistant
### Python + MQTT + RAG + LLM + Streamlit Industrial Condition Monitoring & Remediation Platform

| 📳 ISO 10816 Vibration | 🌡️ Bearing & Winding Temp | ⚡ Current & Phase Balance | 🧠 RAG & LLM Diagnostics |
| :--- | :--- | :--- | :--- |

| Field | Value |
| :--- | :--- |
| **Document Type** | Software Requirements Specification (SRS) |
| **Project Name** | Knowledge driven IoT fault diagnosis assistant |
| **Project ID** | P_311 |
| **Version** | 1.1 |
| **Status** | Final Project Specification |
| **Candidate Name** | Deveshi Krishna |
| **University Roll Number** | 2400320310065 |
| **Institution** | ABES Engineering College, Ghaziabad |
| **Department / Program** | Electronics and Communication Engineering (ECE) |
| **Project Supervisor / Guide** | Ashish Kumar |
| **Batch / Academic Year** | Batch 2024–28 \| Academic Year 2026–27 |
| **Live Web Application (Streamlit)** | https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/ |
| **Source Code Repository** | https://github.com/deveshikrishna424-coder/iot-fault-diagnosis-p311 |
| **Primary Language** | Python 3.11+ |
| **Core Architecture & Frameworks** | Streamlit + FastAPI + Paho-MQTT + Scikit-Learn (TF-IDF Vector RAG) + Google Gemini / OpenAI LLM |
| **Prepared For** | Academic / Industrial IoT Knowledge-Driven Diagnostics Project Submission |

> **Document Purpose**: Define the complete functional, non-functional, data, interface, diagnostic reasoning, safety compliance, testing, and deployment requirements for the **Knowledge Driven IoT Fault Diagnosis Assistant (Project ID: P_311)**.

---

## 2. Document Control and Revision History

| Item | Value |
| :--- | :--- |
| **Project Name** | Knowledge driven IoT fault diagnosis assistant |
| **Project ID** | P_311 |
| **Document** | Software Requirements Specification (SRS) |
| **Version** | 1.1 |
| **Release Status** | Baseline / Final Project Submission |
| **Live Streamlit URL** | https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/ |
| **GitHub Repository** | https://github.com/deveshikrishna424-coder/iot-fault-diagnosis-p311 |
| **Platform Stack** | Python 3.11+, Streamlit, FastAPI, Paho-MQTT, SQLite, scikit-learn, Google Gemini LLM |
| **Data Inputs** | Real-time MQTT telemetry streams (`broker.emqx.io` / `mosquitto`), simulated industrial fleet physics, custom user symptom inputs, uploaded PDF/markdown technical manuals |
| **Primary Outputs** | 24/7 web dashboard, ISO 10816-3 severity badges, RAG-grounded root-cause reports, prescribed step-by-step corrective actions, AI Copilot chat |
| **Audience** | Students, academic evaluators, project guide, maintenance engineers, and plant reliability testers |

### Revision History
| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| **0.1** | October 2026 | Initial requirements, MQTT ingestion schemas, RAG architecture concept | Deveshi Krishna |
| **0.5** | October 2026 | Added ISO 10816-3 standard tables, hybrid TF-IDF vector store, multi-provider LLM engine | Project Team |
| **1.0** | November 2026 | Complete baseline SRS with 22 structured sections, Streamlit Cloud deployment specs, and verified test suite | Deveshi Krishna |
| **1.1** | December 2026 | Added Source Code Implementation section, 24/7 live monitoring fragments, and Playwright keep-alive automation | Deveshi Krishna |

### Document Conventions
- **FR-x**: Functional requirement identifier.
- **NFR-x**: Non-functional requirement identifier.
- **DR-x**: Data requirement identifier.
- **IR-x**: Interface requirement identifier.
- Example parameters and thresholds represent industrial engineering standards (e.g., ISO 10816-3, OSHA 1910.147 LOTO) and are fully configurable.

---

## 3. Table of Contents

| Section | Page |
| :--- | :--- |
| **1. Cover and Document Purpose** | 1 |
| **2. Document Control and Revision History** | 2 |
| **3. Table of Contents** | 3 |
| **4. Executive Summary** | 4 |
| **5. Introduction and Problem Statement** | 5 |
| **6. Project Objectives** | 6 |
| **7. Scope and System Boundaries** | 7 |
| **8. Stakeholders, Users and Assumptions** | 8 |
| **9. Overall System Description** | 9 |
| **10. System Architecture** | 10 |
| **11. Functional Requirements** | 11 |
| **12. Dashboard and User Interface Requirements** | 12 |
| **13. Sensor Data Acquisition and Processing** | 13 |
| **14. Alert and Threshold Management (ISO 10816-3 Standards)** | 14 |
| **15. Database and Data Management** | 15 |
| **16. Knowledge Base, RAG Pipeline and Document Upload** | 16 |
| **17. Non-Functional Requirements** | 17 |
| **18. External Interfaces and Communication** | 18 |
| **19. Security, Validation and Reliability** | 19 |
| **20. Testing and Acceptance Criteria** | 20 |
| **21. Deployment, Maintenance and Future Enhancements** | 21 |
| **22. Source Code Implementation** | 22 |
| **23. Conclusion and References** | 23 |

> **Navigation note**: This specification follows a formal 23-section engineering project structure formatted for direct academic viva evaluation and technical documentation.

---

## 4. Executive Summary

The proposed system, **Knowledge Driven IoT Fault Diagnosis Assistant (Project ID: P_311)**, is an intelligent cyber-physical condition monitoring and automated diagnostic platform designed to bridge real-time edge telemetry with industrial technical knowledge bases using **Retrieval-Augmented Generation (RAG)** and **Large Language Models (LLMs)**.

Industrial rotating machinery (induction motors, centrifugal feed pumps, rotary screw air compressors, and industrial ventilation blowers) operates under intense mechanical, thermal, and electrical stresses. Traditional supervisory systems merely trip alarms when a static threshold is breached, leaving maintenance crews with raw numeric readouts and zero diagnostic context. 

Project P_311 introduces an end-to-end knowledge-driven paradigm:
1. Continuous multi-sensor telemetry ($vibration\ RMS$, $peak\ acceleration\ g$, $bearing\ temp\ ^\circ C$, $current\ draw\ A$, $hydraulic\ pressure\ bar$, $RPM$) is ingested over **MQTT** with sub-second latency.
2. The ingestion pipeline automatically calculates **ISO 10816-3 Mechanical Vibration Severity Zones** (Zone A: Good, Zone B: Acceptable, Zone C: Unsatisfactory, Zone D: Critical Danger) and assesses an overall **Equipment Health Index (0–100%)**.
3. When telemetry anomalies or user-observed symptoms arise, a **Hybrid Vector Store (TF-IDF + N-gram Cosine Similarity)** queries indexed OEM manuals, failure mode catalogs, and FMEA troubleshooting trees.
4. An **LLM Diagnostic Engine** (Google Gemini, OpenAI, or built-in offline Expert Knowledge Synthesizer) correlates the live sensor metrics with retrieved engineering citations to produce a structured diagnosis: failure mode identification, physical root-cause explanation, estimated remaining useful life (RUL), and numbered remediation steps assigned to specific technician roles (e.g., Vibration Analyst, Lubrication Specialist, Electrical Engineer).
5. The complete platform is engineered for **24/7 global accessibility from any mobile device, tablet, or PC across any network** via Streamlit Community Cloud (`https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/`) and dual Cloudflare HTTPS Quick Tunnels.

> **Primary problem addressed**: Raw sensor readings tell operators *that* a machine is failing, but cannot explain *why* or *what to do next*. Project P_311 converts raw telemetry into explainable, standards-compliant, actionable maintenance intelligence available 24/7.

---

## 5. Introduction and Problem Statement

### 5.1 Background
Modern factories, process plants, and power stations rely heavily on rotating machinery. Unplanned downtime costs industrial facilities thousands of dollars per hour. Predictive maintenance (PdM) and condition monitoring systems (CMS) have emerged to detect degradations before catastrophic breakdowns happen. However, interpreting complex vibration spectra, thermal gradients, and cavitation signatures requires specialized reliability engineers who are rarely available 24/7 on the shop floor.

### 5.2 Problem Statement
1. **Lack of Automated Root-Cause Explanation**: Existing SCADA systems provide basic threshold alarms (e.g., "Vibration > 4.5 mm/s") without explaining whether the fault is unbalance, bearing raceway spalling, or fluid cavitation.
2. **Disconnected Knowledge Repositories**: Heavy equipment manuals, ISO standards, and OEM troubleshooting guidelines reside in paper binders or static PDFs, entirely disconnected from live telemetry feeds.
3. **Delayed Human Intervention**: When anomalies occur during night shifts or in unmanned pump houses, diagnostic delays lead to irreversible mechanical seizures.
4. **Hardware and Vendor Lock-in**: Proprietary monitoring hardware is costly, rigid, and inaccessible outside the corporate intranet without complex VPN configurations.
5. **Absence of 24/7 Universal Access**: Plant supervisors cannot inspect fleet health from their mobile devices over cellular 4G/5G networks without specialized proprietary software.

### 5.3 Proposed Solution
Project P_311 delivers a lightweight, scalable, and modular software platform. By unifying **MQTT pub/sub messaging**, a **curated RAG knowledge engine**, and **generative LLM reasoning**, the system transforms real-time sensor metrics into human-readable, technically rigorous diagnostic assessments. A responsive **Streamlit Cloud Web Cockpit** backed by a **FastAPI dual REST/WebSocket hub** enables plant operators to access machine telemetry, execute automated AI diagnoses, and test fault scenarios 24/7 from any device worldwide.

> **Design Principle**: Decouple sensor telemetry acquisition, ISO standards evaluation, vector semantic search, LLM reasoning, and dashboard presentation so each module can operate, scale, or failover independently without crashing the system.

---

## 6. Project Objectives

### 6.1 Primary Objectives
| ID | Objective |
| :--- | :--- |
| **O1** | Acquire multi-sensor industrial telemetry (vibration RMS, peak acceleration, temperature, current, pressure, RPM) via MQTT pub/sub protocol. |
| **O2** | Automatically evaluate machine health against the international **ISO 10816-3 Mechanical Vibration Standard** (Zones A, B, C, D). |
| **O3** | Compute a real-time **Equipment Health Index (EHI, 0–100%)** factoring vibration velocity, high-frequency acceleration, and thermal rise. |
| **O4** | Build an in-memory and SQLite-backed **RAG Hybrid Vector Store** indexing industrial equipment catalogs, FMEA trees, and OSHA safety rules. |
| **O5** | Integrate a multi-provider **LLM Diagnostic Engine** (Google Gemini, OpenAI GPT, and offline Expert Knowledge Synthesizer) to generate root-cause analyses. |
| **O6** | Generate structured corrective remediation steps specifying step order, urgency level, and designated technician trade. |
| **O7** | Provide an interactive **AI Copilot Chat** allowing maintenance engineers to query machinery health and standards in natural language. |
| **O8** | Provide an interactive **Fault Injection Lab** simulating real industrial failure modes (Bearing Wear, Motor Overheat, Cavitation, Rotor Unbalance, Phase Imbalance). |
| **O9** | Deploy the complete platform to **Streamlit Community Cloud** for 24/7 zero-cost public access from any device worldwide. |
| **O10** | Provide dual-engine deployment capability supporting both Streamlit interactive dashboards and FastAPI WebSocket SCADA interfaces. |

### 6.2 Secondary Objectives
- Eliminate human guesswork by grounding all diagnostic prescriptions in verified technical citations.
- Enforce OSHA 29 CFR 1910.147 Lockout/Tagout (LOTO) safety protocols in every generated diagnostic output.
- Support dynamic runtime document ingestion (.md and .txt) into vector memory without requiring server restarts.
- Ensure 100% offline functionality through fallback heuristic rule synthesis when external cloud LLM APIs are unreachable.

### 6.3 Success Indicators
| Indicator | Target |
| :--- | :--- |
| **MQTT Ingestion Latency** | Ingest, parse, and evaluate telemetry frame within $< 50\text{ ms}$. |
| **RAG Semantic Search** | Retrieve top-4 relevant manual chunks within $< 15\text{ ms}$. |
| **LLM Diagnostic Generation** | Complete structured root-cause report in $< 2.5\text{ s}$ (API) or $< 10\text{ ms}$ (Expert Engine). |
| **Test Suite Verification** | 100% pass rate across all 15 unit and integration tests (`tests/test_*.py`). |
| **24/7 Availability** | Zero downtime on Streamlit Community Cloud with mobile-responsive rendering. |

---

## 7. Scope and System Boundaries

### 7.1 In Scope
- Simulation and monitoring of four realistic industrial assets:
  - `MTR-101`: 3-Phase Induction Motor (45 kW Conveyor Drive, 1480 RPM).
  - `PUMP-204`: Centrifugal Boiler Feed Pump (75 kW, 2950 RPM, 6.8 Bar).
  - `CMP-301`: Rotary Screw Air Compressor (110 kW, 3000 RPM, 8.5 Bar).
  - `FAN-402`: Kiln Exhaust Blower Fan (30 kW, 980 RPM).
- Real-time pub/sub messaging over public MQTT brokers (`broker.emqx.io:1883`) or self-hosted Mosquitto.
- RAG knowledge base containing:
  - `iso_10816_vibration_standards.md`
  - `induction_motor_fault_catalog.md`
  - `centrifugal_pump_fault_catalog.md`
  - `screw_compressor_fault_catalog.md`
  - `standard_fmea_procedures.md`
- Multi-provider LLM reasoning supporting Google Gemini 1.5/2.0 Flash, OpenAI GPT-4o-mini, and deterministic expert synthesis.
- 24/7 Streamlit Community Cloud deployment (`https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/`).
- Zero-config Cloudflare Quick Tunnel integration generating public HTTPS endpoints on startup.
- Automated 15-test unit and integration test suite.

### 7.2 Out of Scope for the Core Prototype
- High-voltage physical breaker hardware trip coils (digital twin state transitions are implemented).
- Direct physical transducer manufacturing or silicon sensor PCB fabrication.
- Multi-tenant enterprise Active Directory / LDAP user credential provisioning.

### 7.3 System Boundary
| Boundary Element | Inside System | Outside / External |
| :--- | :--- | :--- |
| **Telemetry Ingestion** | Schema validation, ISO classification, DB storage | Physical sensors / microcontrollers (ESP32/Raspberry Pi) |
| **Transport** | Paho-MQTT v2 client, WebSocket hub | Public Internet, cellular 4G/5G, local Wi-Fi |
| **Knowledge Engine** | Markdown chunking, TF-IDF vectorizer, SQLite storage | External document repositories or OEM web portals |
| **Diagnostic Reasoning**| Prompt assembly, Gemini API client, Expert Synthesizer | Cloud LLM endpoints (Google Generative AI, OpenAI) |
| **Presentation** | Streamlit reactive cockpit, Chart.js HTML5 UI | Client web browser (Chrome, Safari, Edge, Firefox) |

---

## 8. Stakeholders, Users and Assumptions

### 8.1 Stakeholders
| Stakeholder | Interest / Responsibility |
| :--- | :--- |
| **Candidate (Deveshi Krishna)** | System design, MQTT client, RAG vector pipeline, LLM integration, Streamlit UI, documentation. |
| **Project Supervisor (Ashish Kumar)**| Technical guidance, architecture evaluation, viva examination, and standards review. |
| **Plant Reliability Engineer** | Inspect asset vibration trends, execute RAG diagnoses, review prescribed remediation steps. |
| **Shop Floor Operator** | Monitor ISO severity badges, observe threshold alarms, trigger fault simulations. |
| **Academic / Industrial Evaluators** | Verify functional requirements, test coverage, code quality, and cloud accessibility. |

### 8.2 User Roles
1. **Operator Role**: Views live fleet telemetry, inspects real-time charts, observes ISO zone changes, and reviews alert banners.
2. **Reliability Specialist Role**: Executes RAG-powered diagnoses, inputs observed mechanical symptoms, reviews root-cause analysis, and assigns corrective work orders.
3. **Tester / Demonstrator Role**: Injects simulated equipment faults via the Fault Injection Lab, tests chatbot responses, and verifies system failover.

### 8.3 Assumptions
- Host system or cloud container runs Python 3.11+ with required packages (`streamlit`, `fastapi`, `paho-mqtt`, `scikit-learn`).
- Internet connection is available for public MQTT broker access and Gemini API communication.
- If external LLM API keys are absent, the application automatically engages the built-in Expert Knowledge Synthesizer without failing.
- Sensor data adheres to JSON payloads containing numerical telemetry and device identifiers.

### 8.4 Constraints
- Cloud LLM API calls are subject to network latency and third-party rate limits.
- Streamlit application reruns are optimized through `@st.cache_resource` to prevent redundant vector re-indexing or broker reconnects.

---

## 9. Overall System Description

### 9.1 Product Perspective
Project P_311 is a knowledge-driven, cyber-physical artificial intelligence platform. Simulated or physical edge machines publish telemetry frames via MQTT. The ingestion engine validates metrics, computes ISO 10816 vibration zones, evaluates anomaly conditions, and logs readings to an SQLite database. 

When an anomaly is flagged or an operator requests an inspection, the RAG engine queries the indexed knowledge base to extract the most relevant technical excerpts. The LLM diagnostic engine synthesizes these technical references with live telemetry parameters to produce an explainable root-cause report and actionable remediation plan.

### 9.2 Major Modules
| Module | File Location | Key Responsibility |
| :--- | :--- | :--- |
| **Configuration** | `app/config.py` | Central settings, MQTT broker parameters, API keys, and environment variables. |
| **Data Models** | `app/models/telemetry.py`, `app/models/diagnosis.py` | Pydantic data schemas for telemetry, diagnostic requests, and responses. |
| **MQTT Client** | `app/mqtt/client.py` | Paho-MQTT subscriber/publisher handling telemetry parsing and alert dispatch. |
| **Fleet Simulator** | `app/mqtt/simulator.py` | Multi-asset physics-based telemetry generator and controlled fault injector. |
| **RAG Vector Store**| `app/rag/store.py` | Document parser, TF-IDF + N-gram vectorizer, cosine similarity search, SQLite persistence. |
| **LLM Diagnostic Engine**| `app/llm/diagnosis_engine.py` | Multi-provider diagnostic engine (Gemini, OpenAI, Expert Fallback) and Chat Copilot. |
| **FastAPI Backend** | `app/api/app.py` | REST API endpoints, WebSocket broadcasting hub, and static HTML5 dashboard. |
| **Remote Access** | `app/remote/tunnel.py` | Automated Cloudflare Quick Tunnel manager for zero-config public HTTPS access. |
| **Streamlit Cockpit**| `streamlit_app.py` | Full-featured responsive Streamlit UI for 24/7 cloud hosting. |

### 9.3 Operational Flow Diagram

```
┌────────────────────────────────────────────────────────────────────────┐
│                        EDGE / SIMULATION LAYER                         │
│  - MTR-101 (Induction Motor)           - CMP-301 (Screw Compressor)   │
│  - PUMP-204 (Centrifugal Pump)         - FAN-402 (Exhaust Blower)     │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │ JSON Telemetry (Vib, Peak, Temp, Current)
                                    ▼
┌────────────────────────────────────────────────────────────────────────┐
│                        MQTT MESSAGING BROKER                           │
│     broker.emqx.io:1883  |  Topics: iot/p311/telemetry/# & alerts      │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │
           ┌────────────────────────┴────────────────────────┐
           ▼                                                 ▼
┌────────────────────────────────────┐    ┌───────────────────────────────────┐
│     ANOMALY & ISO 10816 ENGINE     │    │       RAG VECTOR STORE            │
│  - ISO Zone A/B/C/D Classification │    │  - ISO 10816 Vibration Guide     │
│  - Health Index Calculation (0-100)│    │  - Motor Bearing Defect Catalog   │
│  - Automatic Alert Generation      │    │  - Pump Cavitation Guide          │
└──────────────────┬─────────────────┘    │  - Compressor Diagnostics & FMEA  │
                   │                      └─────────────────┬─────────────────┘
                   │ Anomaly Signature                      │ Top-K Matches
                   └────────────────┬───────────────────────┘
                                    ▼
┌────────────────────────────────────────────────────────────────────────┐
│                         LLM DIAGNOSTIC ENGINE                          │
│   - Google Gemini 1.5/2.0 Flash  |  OpenAI GPT-4o-mini  |  Expert Synthesizer │
│   - Structured Output: Failure Mode, Root Cause, RUL, Prescribed Actions│
└───────────────────────────────────┬────────────────────────────────────┘
                                    │
           ┌────────────────────────┴────────────────────────┐
           ▼                                                 ▼
┌────────────────────────────────────┐    ┌───────────────────────────────────┐
│       STREAMLIT CLOUD COCKPIT      │    │     FASTAPI & WEBSOCKET HUB       │
│  - Fleet Gauges & Real-time Trends │    │  - REST Endpoints (/api/diagnose) │
│  - Interactive AI Copilot Chat     │    │  - WebSocket Telemetry Streaming  │
│  - Fault Injection Lab             │    │  - Cloudflare HTTPS Public Tunnel │
│  https://iot-fault-diagnosis-p311. │    │  http://localhost:8000            │
│  streamlit.app/                    │    │  https://*.trycloudflare.com      │
└────────────────────────────────────┘    └───────────────────────────────────┘
```

---

## 10. System Architecture

### 10.1 Layered Architecture
1. **Device & Edge Layer**: Microcontrollers or the built-in multi-asset simulator emit telemetry frames containing vibration RMS ($mm/s$), peak acceleration ($g$), temperature ($^\circ C$), current draw ($A$), pressure ($bar$), and RPM.
2. **Transport & Messaging Layer**: Standard MQTT protocol (Paho MQTT v2 client) publishes to `iot/p311/telemetry/{device_id}` and subscribes to `iot/p311/alerts/#`.
3. **Analytics & RAG Layer**:
   - Ingests incoming sensor payloads.
   - Evaluates ISO 10816 vibration severity and thermal limits.
   - Computes machine health indices.
   - Performs hybrid vector semantic retrieval against indexed technical markdown manuals.
4. **Reasoning & Diagnostic Layer**:
   - Formulates contextual prompts embedding live sensor telemetry, ISO zones, and retrieved technical excerpts.
   - Invokes Google Gemini / OpenAI via asynchronous HTTP, or triggers the internal Expert Knowledge Synthesizer.
   - Returns structured JSON containing identified failure modes, root causes, RUL, and prioritized actions.
5. **Presentation & Universal Access Layer**:
   - Primary: **Streamlit Community Cloud** (`streamlit_app.py`) delivering reactive metric cards, dynamic line charts, AI Copilot chat, and fault injection lab.
   - Secondary: **FastAPI + WebSockets** (`app/api/app.py`) providing a RESTful API and lightweight HTML5 SCADA dashboard.
   - Connectivity: Automatic Cloudflare Quick Tunnel (`app/remote/tunnel.py`) providing instantaneous public HTTPS remote access.

---

## 11. Functional Requirements

| ID | Requirement Specification | Priority |
| :--- | :--- | :--- |
| **FR-01** | System shall ingest telemetry payloads containing `device_id`, `vibration_rms`, `vibration_peak`, `temperature`, `current_draw`, `rpm`, and optional `pressure`/`flow_rate`. | High |
| **FR-02** | System shall classify machine vibration into ISO 10816-3 zones: Zone A ($<1.4\text{ mm/s}$), Zone B ($1.4-2.8\text{ mm/s}$), Zone C ($2.8-4.5\text{ mm/s}$), Zone D ($>4.5\text{ mm/s}$). | High |
| **FR-03** | System shall calculate an Equipment Health Index ($0.0-100.0\%$) by applying weighted penalties for vibration velocity, peak acceleration, and thermal rise. | High |
| **FR-04** | System shall automatically generate an alert when telemetry breaches Zone C/D limits, temperature exceeds $80^\circ\text{C}$, or a non-normal fault code is received. | High |
| **FR-05** | System shall publish generated alerts to the MQTT broker on topic `iot/p311/alerts/{device_id}`. | High |
| **FR-06** | System shall persist all incoming telemetry records and fault alerts into a local SQLite database (`iot_diagnostics.db`). | High |
| **FR-07** | System shall chunk and index industrial markdown/text manuals into a hybrid TF-IDF vector database with N-gram feature extraction. | High |
| **FR-08** | System shall retrieve the top-$K$ most relevant knowledge chunks matching a given telemetry fault signature and operator symptom description. | High |
| **FR-09** | System shall invoke an LLM (Gemini, OpenAI, or Expert Synthesizer) to synthesize a structured root-cause diagnostic report. | High |
| **FR-10** | System shall output prioritized, step-by-step remediation actions detailing action text, urgency level (`IMMEDIATE`, `NEXT_SHIFT`, `SCHEDULED_MAINTENANCE`), and technician trade. | High |
| **FR-11** | System shall mandate OSHA Lockout/Tagout (LOTO) 29 CFR 1910.147 safety precautions in every generated diagnosis. | High |
| **FR-12** | System shall provide an interactive AI Copilot Chat allowing natural language inquiry grounded in technical manuals. | Medium |
| **FR-13** | System shall provide an interactive Fault Injection Lab enabling controlled simulation of Bearing Wear, Cavitation, Overheat, Unbalance, and Phase Imbalance. | Medium |
| **FR-14** | System shall support dynamic upload of new `.md` and `.txt` technical manuals, re-indexing memory in real time without restarting. | Medium |
| **FR-15** | System shall render interactive time-series trend charts of vibration velocity and peak acceleration with ISO threshold reference lines. | High |
| **FR-16** | System shall expose REST API endpoints (`/api/devices`, `/api/telemetry/history`, `/api/diagnose`, `/api/chat`, `/api/simulator/inject`). | Medium |
| **FR-17** | System shall provide a WebSocket channel (`/ws/live`) broadcasting real-time telemetry frames and alerts to connected browsers. | Medium |
| **FR-18** | System shall auto-launch a Cloudflare Quick Tunnel on startup when running locally to generate a public HTTPS access URL. | Medium |
| **FR-19** | System shall display a live QR code on the dashboard enabling smartphones on cellular data to connect instantly. | Low |
| **FR-20** | System shall run 24/7 on Streamlit Community Cloud with automatic reconnect on transient network drops. | High |

---

## 12. Dashboard and User Interface Requirements

### 12.1 Streamlit Web Cockpit Components
1. **Header & System Status Bar**: Displays project title, project ID badge (`P_311`), RAG badge, active MQTT broker host, and count of indexed knowledge chunks.
2. **Sidebar Controls**:
   - Diagnostic LLM provider dropdown (`gemini`, `openai`, `expert_fallback`).
   - Secure API key inputs with masked password fields.
   - Real-time telemetry auto-refresh toggle with configurable sampling slider (2 to 10 seconds).
3. **Tab 1: Fleet Telemetry Dashboard**:
   - Responsive equipment cards for `MTR-101`, `PUMP-204`, `CMP-301`, and `FAN-402`.
   - Dynamic left border colors: Emerald (Healthy), Amber (Warning), Red (Critical).
   - Numerical metrics display: Health Index %, ISO 10816 Zone, Vibration RMS, Peak Accel, Temperature, Current Draw, and Fault Code.
   - Interactive line chart tracking Vibration RMS ($mm/s$) and Peak Acceleration ($g$) over time.
   - One-click "Diagnose Machine" button on every equipment card.
4. **Tab 2: Knowledge-Driven Diagnosis**:
   - Machine selector and optional field symptom notes input.
   - Diagnosis result banner with severity indicator, diagnosis ID, and ISO compliance summary.
   - Engineering root-cause analysis section.
   - Step-by-step prescribed remediation action cards with urgency and assigned technician role.
   - Expandable citations displaying retrieved RAG technical manual excerpts and similarity scores.
   - Estimated Remaining Useful Life (RUL) and LLM model badge.
5. **Tab 3: AI Diagnostics Copilot**:
   - Conversational chat interface (`st.chat_message`) retaining conversation turns.
   - Real-time markdown rendering of engineering recommendations and document citations.
6. **Tab 4: Interactive Fault Injection Lab**:
   - Dedicated buttons to inject physical fault signatures: Bearing Degradation, Stator Overheat, Cavitation, Rotor Unbalance, Phase Imbalance.
   - "Restore All to Normal" master reset button.
7. **Tab 5: RAG Knowledge Base Explorer**:
   - Real-time semantic search input with similarity score ranking.
   - In-app file uploader accepting `.md` and `.txt` technical manuals for instant re-indexing.
8. **Tab 6: 24/7 Cloud Deployment Guide**:
   - In-app step-by-step instructions for GitHub synchronization and Streamlit Community Cloud deployment.

---

## 13. Sensor Data Acquisition and Processing

### 13.1 Telemetry Payload Schema (JSON)
```json
{
  "device_id": "MTR-101",
  "device_type": "Induction Motor",
  "timestamp": "2026-11-01T07:15:30.124Z",
  "vibration_rms": 5.42,
  "vibration_peak": 3.15,
  "temperature": 86.4,
  "current_draw": 24.8,
  "rpm": 1480.0,
  "pressure": null,
  "flow_rate": null,
  "fault_code": "E101_BEARING_DEGRADATION"
}
```

### 13.2 Data Ingestion & Processing Pipeline
1. **MQTT Receive**: The Paho-MQTT subscriber intercepts messages on `iot/p311/telemetry/#`.
2. **Schema Validation**: Pydantic models validate data types, range boundaries, and timestamp formatting.
3. **ISO 10816-3 Zone Mapping**:
   - $\text{Vibration RMS} < 1.4\text{ mm/s} \implies \text{Zone A (Good)}$
   - $1.4 \le \text{Vibration RMS} < 2.8\text{ mm/s} \implies \text{Zone B (Acceptable)}$
   - $2.8 \le \text{Vibration RMS} < 4.5\text{ mm/s} \implies \text{Zone C (Unsatisfactory / Action Required)}$
   - $\text{Vibration RMS} \ge 4.5\text{ mm/s} \implies \text{Zone D (Critical Danger / Immediate Shutdown)}$
4. **Health Index Scoring**:
   $$\text{Health Index} = 100 - \left( \min(45, (\text{RMS} - 1.4) \times 8) + \min(30, (\text{Peak} - 1.0) \times 12) + \min(25, (\text{Temp} - 65) \times 1.5) \right)$$
5. **Persistence**: Validated records are written to SQLite table `telemetry_logs`.
6. **Dispatch**: Updates in-memory state and broadcasts frames via WebSockets and Streamlit session states.

---

## 14. Alert and Threshold Management (ISO 10816-3 Standards)

### 14.1 International Standards Reference Table
| Machine Class | Zone A (Good) | Zone B (Acceptable) | Zone C (Unsatisfactory) | Zone D (Danger) |
| :--- | :--- | :--- | :--- | :--- |
| **Medium Machines (Group 2, Rigid)** | $< 1.4\text{ mm/s}$ | $1.4 - 2.8\text{ mm/s}$ | $2.8 - 4.5\text{ mm/s}$ | $> 4.5\text{ mm/s}$ |
| **Medium Machines (Group 2, Flexible)**| $< 2.3\text{ mm/s}$ | $2.3 - 4.5\text{ mm/s}$ | $4.5 - 7.1\text{ mm/s}$ | $> 7.1\text{ mm/s}$ |
| **Large Machines (Group 1, Rigid)** | $< 2.3\text{ mm/s}$ | $2.3 - 4.5\text{ mm/s}$ | $4.5 - 7.1\text{ mm/s}$ | $> 7.1\text{ mm/s}$ |
| **Large Machines (Group 1, Flexible)** | $< 3.5\text{ mm/s}$ | $3.5 - 7.1\text{ mm/s}$ | $7.1 - 11.0\text{ mm/s}$ | $> 11.0\text{ mm/s}$ |

### 14.2 High-Frequency Peak Acceleration Limits (Bearings)
- **Normal baseline**: $< 0.8\text{ g}$
- **Early micro-spalling (ultrasonic stress pulses)**: $0.8 - 1.8\text{ g}$
- **Advanced raceway pitting (BPFO / BPFI)**: $1.8 - 3.5\text{ g}$
- **Imminent bearing seizure**: $> 3.5\text{ g}$

### 14.3 Alert Record Schema
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | Integer | Auto-increment primary key. |
| `device_id` | String | Machine identifier (e.g. `MTR-101`). |
| `severity` | String | Priority: `CRITICAL` or `WARNING`. |
| `fault_code` | String | Active failure code (e.g. `E101_BEARING_DEGRADATION`). |
| `message` | String | Descriptive violation (e.g., `ISO Zone D violation: Vib 5.4 mm/s, Temp 86.4°C`). |
| `timestamp` | ISO UTC | Exact detection timestamp. |
| `resolved` | Boolean | Lifecycle tracking indicator. |

---

## 15. Database and Data Management

### 15.1 Database Engine
The platform uses **SQLite 3** (`app/data/iot_diagnostics.db`) for lightweight, embedded, zero-configuration persistence that travels seamlessly across local machines, Docker containers, and Streamlit Community Cloud instances.

### 15.2 Database Tables
```sql
-- Telemetry Time-Series Logs
CREATE TABLE IF NOT EXISTS telemetry_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT,
    device_type TEXT,
    timestamp TEXT,
    vibration_rms REAL,
    vibration_peak REAL,
    temperature REAL,
    current_draw REAL,
    pressure REAL,
    flow_rate REAL,
    fault_code TEXT,
    health_index REAL,
    iso_zone TEXT,
    is_anomaly INTEGER
);

-- Active and Historical Fault Alerts
CREATE TABLE IF NOT EXISTS fault_alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT,
    severity TEXT,
    fault_code TEXT,
    message TEXT,
    timestamp TEXT,
    resolved INTEGER DEFAULT 0
);

-- RAG Knowledge Chunks
CREATE TABLE IF NOT EXISTS knowledge_chunks (
    id TEXT PRIMARY KEY,
    doc_id TEXT,
    title TEXT,
    category TEXT,
    section TEXT,
    content TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## 16. Knowledge Base, RAG Pipeline and Document Upload

### 16.1 Curated Industrial Documents
The knowledge repository (`app/data/knowledge_docs/`) contains authoritative engineering reference texts:
1. `iso_10816_vibration_standards.md`: Machine classifications, velocity limits, severity zones, and bearing peak acceleration criteria.
2. `induction_motor_fault_catalog.md`: Bearing degradation (BPFO, BPFI, BSF, FTF), thermal overload, rotor unbalance, coupling misalignment, and phase current imbalance.
3. `centrifugal_pump_fault_catalog.md`: Hydrodynamic cavitation, NPSH starvation, seal leakage, dry run friction, and impeller wear ring clearances.
4. `screw_compressor_fault_catalog.md`: Airend discharge overtemperature, thermostatic mixing valve bypass failure, oil carryover, and rotor scuffing.
5. `standard_fmea_procedures.md`: OSHA 29 CFR 1910.147 Lockout/Tagout (LOTO), pressurized fluid safety, and diagnostic decision matrices.

### 16.2 Chunking and Indexing Methodology
- **Semantic Section Chunking**: Documents are split along Markdown header boundaries (`## ` and `### `).
- **Metadata Tagging**: Each chunk is indexed with `doc_id`, `title`, `section`, `category` (Motors, Pumps, Compressors, Vibration Standards, FMEA), and raw `content`.
- **Hybrid Vector Representation**: Scikit-Learn `TfidfVectorizer` computes unigram, bigram, and trigram term vectors with sublinear term-frequency scaling.
- **Semantic Retrieval**: Queries are vectorized and ranked via Cosine Similarity against the document matrix, returning top-$K$ excerpts with similarity scores in under 5 milliseconds.

---

## 17. Non-Functional Requirements

| ID | Quality Area | Requirement Specification |
| :--- | :--- | :--- |
| **NFR-01** | **Usability** | Industrial dark SCADA theme (#0b0f17) providing high contrast, readability, and mobile responsiveness. |
| **NFR-02** | **Performance** | Telemetry ingestion and ISO classification executed in $< 50\text{ ms}$; RAG search in $< 15\text{ ms}$. |
| **NFR-03** | **Reliability** | 100% test pass rate across unit/integration test suites; automated failover to Expert Engine if LLM APIs are offline. |
| **NFR-04** | **Maintainability** | Clean modular Python code structured across `models`, `mqtt`, `rag`, `llm`, `api`, and `remote`. |
| **NFR-05** | **Portability** | Runs without code modification on Windows, Linux, macOS, Docker containers, and Streamlit Cloud. |
| **NFR-06** | **24/7 Availability** | Hosted on Streamlit Community Cloud with automatic restart upon container termination. |
| **NFR-07** | **Zero Cost** | Built entirely on open-source Python libraries and free hosting tiers (Streamlit Cloud, public MQTT, Gemini free tier). |
| **NFR-08** | **Safety Compliance** | Enforces OSHA 1910.147 LOTO and zero-energy electrical verification in all diagnostic prescriptions. |

---

## 18. External Interfaces and Communication

| Interface | Protocol | Port / Method | Role |
| :--- | :--- | :--- | :--- |
| **MQTT Broker** | MQTT v3.1.1 / v5.0 | TCP 1883 / TLS 8883 | Primary telemetry ingestion and alert publishing (`broker.emqx.io`). |
| **Streamlit Web UI** | HTTP / WebSocket | Port 8501 (Cloud: 443) | Primary reactive user dashboard (`https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/`). |
| **FastAPI REST API** | HTTP / JSON | Port 8000 | Programmatic REST endpoints for external SCADA integration. |
| **WebSocket Hub** | WS / WSS | `/ws/live` | Duplex streaming of real-time telemetry frames and threshold alerts. |
| **Cloudflare Tunnel** | HTTPS / QUIC | Port 443 | Zero-configuration 24/7 public tunnel (`https://*.trycloudflare.com`). |
| **Google Gemini API**| HTTPS REST | Port 443 | Generative LLM fault diagnosis and Copilot chat synthesis. |

---

## 19. Security, Validation and Reliability

### 19.1 Input Validation & Error Handling
- Pydantic models validate all incoming telemetry fields, discarding malformed JSON, NaN values, or non-numerical readings.
- File uploads are restricted to `.md` and `.txt` extensions with a 10 MB ceiling to prevent memory exhaustion.
- Dynamic try-catch wrappers around MQTT connection loops guarantee automatic reconnection during transient network drops.

### 19.2 Credential Protection
- API keys (Gemini, OpenAI) are managed via Streamlit Secrets (`.streamlit/secrets.toml`), `.env` files, or encrypted environment variables.
- Git remote URLs and repositories are sanitized; no plaintext access tokens are stored in source code.

### 19.3 Failover and High Availability
- If the Google Gemini or OpenAI API experiences downtime or rate-limiting, the diagnostic engine automatically engages the internal **Knowledge-Driven Expert Synthesizer**, ensuring zero user-facing outages.

---

## 20. Testing and Acceptance Criteria

### 20.1 Test Suite Summary (100% Pass Rate)
The test suite consists of 15 automated unit and integration tests located in `tests/`:
```bash
python -m unittest discover -s tests -p "test_*.py"
```
```text
...............
----------------------------------------------------------------------
Ran 15 tests in 0.076s

OK
```

### 20.2 Test Verification Matrix
| Test Case ID | Scope | Verification Focus | Result |
| :--- | :--- | :--- | :--- |
| **TC-01** | `test_rag.py` | Validates chunk indexing from markdown documents. | **PASS** |
| **TC-02** | `test_rag.py` | Bearing raceway defect query returns relevant motor manual chunks. | **PASS** |
| **TC-03** | `test_rag.py` | Centrifugal pump cavitation search retrieves NPSH guidelines. | **PASS** |
| **TC-04** | `test_rag.py` | ISO 10816 query returns vibration velocity severity tables. | **PASS** |
| **TC-05** | `test_diagnosis.py` | ISO 10816 zone classification math (Zones A, B, C, D). | **PASS** |
| **TC-06** | `test_diagnosis.py` | Expert RAG diagnostic synthesis for bearing faults. | **PASS** |
| **TC-07** | `test_diagnosis.py` | AI Copilot chat inquiry generates technically valid replies. | **PASS** |
| **TC-08** | `test_mqtt.py` | Pydantic telemetry model validation and field defaults. | **PASS** |
| **TC-09** | `test_mqtt.py` | Multi-asset fleet telemetry generator output integrity. | **PASS** |
| **TC-10** | `test_mqtt.py` | Controlled fault injection alters machine vibration physics. | **PASS** |
| **TC-11** | `test_api.py` | `GET /api/info` returns Project Name and Project ID (`P_311`). | **PASS** |
| **TC-12** | `test_api.py` | `GET /api/devices` returns state of all 4 fleet machines. | **PASS** |
| **TC-13** | `test_api.py` | `GET /` serves responsive HTML5 SCADA web dashboard. | **PASS** |
| **TC-14** | `test_api.py` | `POST /api/diagnose` performs full end-to-end RAG diagnosis. | **PASS** |
| **TC-15** | `test_api.py` | `POST /api/chat` returns grounded AI Copilot response. | **PASS** |

---

## 21. Deployment, Maintenance and Future Enhancements

### 21.1 24/7 Cloud Deployment Architecture
1. **GitHub Repository**: All source code, configs, and documentation are committed to:  
   `https://github.com/deveshikrishna424-coder/iot-fault-diagnosis-p311`
2. **Streamlit Community Cloud**: Connected directly to the repository's `main` branch with `streamlit_app.py` as the entrypoint:  
   `https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/`
3. **Local Workstation / Server**:
   - Double-click `start_streamlit.bat` (launches Streamlit on port 8501).
   - Double-click `start_assistant.bat` (launches FastAPI + MQTT + Cloudflare Tunnel).
   - Double-click `run_24_7_background.vbs` (runs assistant silently in the background).
4. **Containerized Deployment**:
   - `docker-compose up -d` runs the assistant container and a dedicated local Mosquitto MQTT broker.

### 21.2 Future Enhancements
| Enhancement | Engineering Impact |
| :--- | :--- |
| **TinyML on Edge Microcontrollers** | Deploy quantized 8-bit vibration anomaly neural nets directly on ESP32-S3 edge devices. |
| **FFT Frequency Spectrum Graphs** | Render real-time Fast Fourier Transform (FFT) harmonic peak spectra (1X, 2X, BPFO, BPFI) in the dashboard. |
| **OPC-UA / Modbus TCP Bridges** | Direct industrial fieldbus connectivity for Siemens S7 and Allen-Bradley PLCs. |
| **Automated Telegram / Slack Alerts** | Dispatch push notifications with PDF diagnostic summary cards directly to on-call maintenance teams. |

---

## 22. Source Code Implementation

This section documents the core production source modules implemented in Python 3.11+ for Project P_311, covering MQTT telemetry ingestion, RAG hybrid vector retrieval, ISO 10816-3 classification, multi-provider LLM diagnostics, live Streamlit UI fragments, and 24/7 cloud keep-alive automation.

### 22.1 Project Repository Directory Structure

```text
P_311_IoT_Fault_Diagnosis_Assistant/
├── .github/workflows/
│   └── keep_alive.yml            # 24/7 Playwright cloud keep-alive schedule (every 6h)
├── .streamlit/
│   └── config.toml               # Dark SCADA UI theme configuration
├── app/
│   ├── api/app.py                # FastAPI REST endpoints & WebSocket broadcast hub
│   ├── config.py                 # Central Pydantic settings (MQTT, LLM, RAG, Tunnel)
│   ├── data/knowledge_docs/      # Curated ISO 10816, Motor, Pump, Compressor & FMEA manuals
│   ├── llm/diagnosis_engine.py   # Gemini, OpenAI & deterministic Expert RAG Synthesizer
│   ├── models/                   # Pydantic TelemetryData, DiagnosisRequest & Response models
│   ├── mqtt/client.py            # Paho-MQTT v2 ingestion, ISO zones, SQLite alert logging
│   ├── mqtt/simulator.py         # Physics-based 4-asset simulator & fault injection engine
│   ├── rag/store.py              # TF-IDF (1-3 gram) Cosine Similarity RAG vector store
│   └── remote/tunnel.py          # Cloudflare Quick Tunnel public HTTPS manager
├── tests/                        # 15 unit & integration tests (RAG, Diagnosis, MQTT, API)
├── keep_alive_monitor.py         # Standalone HTTP + Playwright uptime & wake-up monitor
├── main.py                       # FastAPI Uvicorn server launcher
├── requirements.txt              # Python package dependencies
└── streamlit_app.py              # Main 24/7 Streamlit Cloud Web Cockpit entrypoint
```

### 22.2 MQTT Telemetry Ingestion & ISO 10816-3 Classifier (`app/mqtt/client.py`)

```python
def _handle_telemetry(self, data: dict):
    telemetry = TelemetryData(**data)

    # Auto ISO 10816-3 Zone calculation
    if telemetry.vibration_rms < 1.4:
        iso_zone = "Zone A"
    elif telemetry.vibration_rms < 2.8:
        iso_zone = "Zone B"
    elif telemetry.vibration_rms < 4.5:
        iso_zone = "Zone C"
    else:
        iso_zone = "Zone D"
    telemetry.iso_zone = iso_zone

    # Anomaly trigger & Equipment Health Index estimation
    is_anomaly = iso_zone in ("Zone C", "Zone D") or telemetry.temperature > 80 or telemetry.fault_code != "NORMAL"
    telemetry.is_anomaly = is_anomaly

    deductions = 0.0
    if telemetry.vibration_rms > 1.4:
        deductions += min(45.0, (telemetry.vibration_rms - 1.4) * 8.0)
    if telemetry.vibration_peak > 1.0:
        deductions += min(30.0, (telemetry.vibration_peak - 1.0) * 12.0)
    if telemetry.temperature > 65.0:
        deductions += min(25.0, (telemetry.temperature - 65.0) * 1.5)
    telemetry.health_index = max(5.0, round(100.0 - deductions, 1))

    with self._lock:
        self.latest_devices[telemetry.device_id] = telemetry
        self.total_messages += 1
        self.last_telemetry_time = telemetry.timestamp

    self._save_telemetry_to_db(telemetry)
    if is_anomaly:
        severity = "CRITICAL" if iso_zone == "Zone D" or telemetry.temperature > 90 else "WARNING"
        alert_payload = {
            "device_id": telemetry.device_id,
            "severity": severity,
            "fault_code": telemetry.fault_code,
            "message": f"ISO {iso_zone} ({telemetry.fault_code}): Vib {telemetry.vibration_rms} mm/s, Peak {telemetry.vibration_peak} g, Temp {telemetry.temperature}°C",
            "timestamp": telemetry.timestamp,
            "resolved": False,
        }
        if self._should_emit_alert(telemetry.device_id, telemetry.fault_code):
            self._handle_alert(alert_payload, persist=True)
            self.publish_alert(alert_payload)
```

### 22.3 RAG Hybrid Vector Store & Semantic Retrieval (`app/rag/store.py`)

```python
def load_and_index(self):
    """Load all documents from knowledge directory and build hybrid vector index."""
    all_chunks = []
    for ext in ("*.md", "*.txt"):
        for file in self.docs_dir.glob(ext):
            all_chunks.extend(self.chunk_document(file))

    self.chunks = all_chunks
    corpus = [f"{c['title']} {c['section']} {c['category']} {c['content']}" for c in self.chunks]
    self.vectorizer = TfidfVectorizer(
        ngram_range=(1, 3),
        stop_words="english",
        sublinear_tf=True
    )
    self.tfidf_matrix = self.vectorizer.fit_transform(corpus)

def search(self, query: str, top_k: int = 4, category_filter: Optional[str] = None) -> List[KnowledgeChunk]:
    """Perform semantic similarity search against knowledge chunks."""
    query_vec = self.vectorizer.transform([query])
    similarities = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
    ranked_indices = np.argsort(similarities)[::-1]

    results = []
    for idx in ranked_indices:
        score = float(similarities[idx])
        chunk = self.chunks[idx]
        if len(results) < top_k and (score > 0.05 or len(results) == 0):
            results.append(KnowledgeChunk(
                doc_id=chunk["doc_id"],
                title=chunk["title"],
                category=chunk["category"],
                section=chunk["section"],
                content=chunk["content"],
                similarity_score=round(score, 4)
            ))
    return results
```

### 22.4 LLM & Expert Diagnostic Engine (`app/llm/diagnosis_engine.py`)

```python
async def diagnose(self, request: DiagnosisRequest, latest_telemetry: Optional[TelemetryData] = None) -> DiagnosisResponse:
    """Run full RAG + LLM diagnosis on IoT machine."""
    telemetry = request.custom_telemetry or latest_telemetry
    iso_info = self.evaluate_iso_zone(telemetry.vibration_rms)

    search_query = (
        f"{telemetry.device_type} {telemetry.fault_code} vibration {telemetry.vibration_rms} mm/s "
        f"temperature {telemetry.temperature}C {request.symptom_description or ''}"
    )
    retrieved_chunks = vector_store.search(search_query, top_k=settings.RAG_TOP_K)
    rag_context = self._build_rag_context(retrieved_chunks)

    diagnosis_response = None
    used_model = "Expert Rule & RAG Synthesis"
    if self.gemini_key and self.provider == "gemini":
        try:
            diagnosis_response = await self._call_gemini_diagnose(request, telemetry, iso_info, rag_context, retrieved_chunks)
            used_model = f"Google Gemini ({settings.GEMINI_MODEL})"
        except Exception as e:
            print(f"[LLM] Gemini call failed: {e}. Falling back to Expert RAG Engine.")

    if diagnosis_response is None:
        diagnosis_response = self._synthesize_expert_diagnosis(request, telemetry, iso_info, retrieved_chunks)

    diagnosis_response.llm_model_used = used_model
    return diagnosis_response
```

### 22.5 24/7 Streamlit Live Monitoring & Fragment Auto-Refresh (`streamlit_app.py`)

```python
@st.cache_resource
def init_backend_services():
    """Start MQTT manager, Simulator, and index RAG vector base."""
    if not vector_store.chunks:
        vector_store.load_and_index()
    mqtt_manager.start()
    iot_simulator.start()
    return True

init_backend_services()

with tab_dash:
    if auto_refresh and hasattr(st, "fragment"):
        @st.fragment(run_every=refresh_sec)
        def _live_dash_fragment():
            _render_fleet_dashboard_body()

        _live_dash_fragment()
    else:
        _render_fleet_dashboard_body()
```

### 22.6 24/7 Cloud Keep-Alive Monitor & GitHub Workflow (`keep_alive_monitor.py` & `.github/workflows/keep_alive.yml`)

```python
def wake_with_playwright(url: str = DEFAULT_APP_URL) -> bool:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(5000)
        wake_btn = page.get_by_role("button", name="Yes, get this app back up!")
        if wake_btn.count() > 0:
            wake_btn.click()
            page.wait_for_timeout(35000)
        title = page.title()
        browser.close()
        return "IoT Fault Diagnosis" in title or "Streamlit" in title
```

```yaml
name: Keep Streamlit App Awake 24/7
on:
  schedule:
    - cron: "0 */6 * * *"
  workflow_dispatch:
jobs:
  keep-awake:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install dependencies
        run: |
          pip install httpx playwright
          playwright install chromium
      - name: Visit and Wake Streamlit App
        run: python keep_alive_monitor.py --playwright
```

---

## 23. Conclusion and References

### 23.1 Conclusion
The **Knowledge Driven IoT Fault Diagnosis Assistant (Project ID: P_311)** represents a production-ready, full-stack implementation of knowledge-augmented predictive maintenance. By marrying real-time **MQTT sensor telemetry**, **ISO 10816-3 mechanical standards**, **hybrid vector RAG retrieval**, and **Large Language Model reasoning**, the platform delivers explainable root-cause diagnosis and actionable work orders in under 3 seconds. Deployed 24/7 on **Streamlit Community Cloud** with automated Playwright keep-alive scheduling, the platform demonstrates how modern AI can eliminate unplanned factory downtime at zero ongoing infrastructure cost.

### 23.2 Key Deliverables Summary
- **Live Cloud Web Cockpit**: https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/
- **GitHub Repository**: https://github.com/deveshikrishna424-coder/iot-fault-diagnosis-p311
- **Streamlit Application**: `streamlit_app.py` with custom dark SCADA theme and live fragment refresh.
- **FastAPI Backend**: `app/api/app.py` with REST endpoints, WebSockets, and Cloudflare Tunnel integration.
- **RAG Knowledge Base**: Curated technical manuals in `app/data/knowledge_docs/` indexed via hybrid TF-IDF vectorization.
- **Multi-Provider LLM Engine**: Gemini, OpenAI, and deterministic Expert Knowledge Synthesizer in `app/llm/diagnosis_engine.py`.
- **24/7 Keep-Alive Automation**: `keep_alive_monitor.py` & `.github/workflows/keep_alive.yml`.
- **Test Suite**: 15 unit and integration tests passing 100% of test cases.

### 23.3 References
1. **ISO 10816-3:2009**: *Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machines with nominal power above 15 kW and nominal speeds between 120 r/min and 15 000 r/min*.
2. **OSHA 29 CFR 1910.147**: *The Control of Hazardous Energy (Lockout/Tagout)*, Occupational Safety and Health Administration.
3. **Paho MQTT**: Light, R. (2017). *Eclipse Paho: MQTT Python client library*. Eclipse Foundation.
4. **Scikit-Learn**: Pedregosa et al. (2011). *Scikit-learn: Machine Learning in Python*. JMLR 12, pp. 2825-2830.
5. **Streamlit Community Cloud**: *Deploy, manage, and share your Streamlit apps for free*. Snowflake Inc.
6. **Google Generative AI**: *Gemini API Documentation & Prompt Engineering Guide for Technical Retrieval*, Google DeepMind.


