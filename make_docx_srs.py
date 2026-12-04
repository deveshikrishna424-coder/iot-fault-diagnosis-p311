"""
Script to build the full 22-section Software Requirements Specification (.docx)
for Knowledge Driven IoT Fault Diagnosis Assistant (P_311).
Candidate: Deveshi Krishna | Roll No: 2400320310065
"""
import sys
from pathlib import Path
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

from make_docx_helpers import (
    set_cell_background,
    set_cell_margins,
    set_table_borders,
    add_callout,
    style_heading_1,
    style_heading_2,
    style_heading_3,
    add_body_p,
    add_bullet,
    add_styled_table,
    add_code_block
)

def build_srs_docx():
    doc = Document()
    
    # Page Setup: Standard A4 / Letter, 0.8 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)
        
    # =========================================================================
    # SECTION 1: COVER AND DOCUMENT PURPOSE
    # =========================================================================
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_before = Pt(20)
    title_p.paragraph_format.space_after = Pt(2)
    r1 = title_p.add_run("SOFTWARE REQUIREMENTS SPECIFICATION")
    r1.font.name = "Arial"
    r1.font.size = Pt(20)
    r1.bold = True
    r1.font.color.rgb = RGBColor(11, 44, 91)
    
    sub_p = doc.add_paragraph()
    sub_p.paragraph_format.space_after = Pt(4)
    r2 = sub_p.add_run("Knowledge Driven IoT Fault Diagnosis Assistant")
    r2.font.name = "Arial"
    r2.font.size = Pt(15)
    r2.bold = True
    r2.font.color.rgb = RGBColor(8, 145, 178)
    
    tag_p = doc.add_paragraph()
    tag_p.paragraph_format.space_after = Pt(14)
    r3 = tag_p.add_run("Python + MQTT + RAG + LLM + Streamlit Industrial Condition Monitoring & Remediation Platform")
    r3.font.name = "Arial"
    r3.font.size = Pt(10)
    r3.font.color.rgb = RGBColor(100, 116, 139)

    # 4 Quick Badges Table
    badge_data = [["📳 ISO 10816 Vibration", "🌡️ Bearing & Winding Temp", "⚡ Current & Phase Balance", "🧠 RAG & LLM Diagnostics"]]
    add_styled_table(doc, ["Vibration Analysis", "Thermal Monitoring", "Electrical Metrics", "Intelligent AI Engine"], badge_data)

    # Metadata Table
    cover_data = [
        ["Document Type", "Software Requirements Specification (SRS)"],
        ["Project Name", "Knowledge driven IoT fault diagnosis assistant"],
        ["Project ID", "P_311"],
        ["Version", "1.1"],
        ["Status", "Final Project Specification"],
        ["Candidate Name", "Deveshi Krishna"],
        ["University Roll Number", "2400320310065"],
        ["Institution", "ABES Engineering College, Ghaziabad"],
        ["Department / Program", "Electronics and Communication Engineering (ECE)"],
        ["Project Supervisor / Guide", "Ashish Kumar"],
        ["Batch / Academic Year", "Batch 2024–28 | Academic Year 2026–27"],
        ["Live Web Application", "https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/"],
        ["Source Code Repository", "https://github.com/deveshikrishna424-coder/iot-fault-diagnosis-p311"],
        ["Primary Language", "Python 3.11+"],
        ["UI & AI Framework", "Streamlit + FastAPI + Paho-MQTT + Scikit-Learn + Google Gemini LLM"],
        ["Prepared For", "Academic / Industrial IoT Knowledge-Driven Diagnostics Project Submission"]
    ]
    add_styled_table(doc, ["Field", "Value"], cover_data, col_widths=[2.4, 4.4])
    
    add_callout(
        doc,
        "Define the complete functional, non-functional, data, interface, diagnostic reasoning, safety compliance, testing, and deployment requirements for the Knowledge Driven IoT Fault Diagnosis Assistant (Project ID: P_311).",
        title="Document Purpose"
    )

    doc.add_page_break()

    # =========================================================================
    # SECTION 2: DOCUMENT CONTROL AND REVISION HISTORY
    # =========================================================================
    style_heading_1(doc, "2. Document Control and Revision History")
    
    doc_control_data = [
        ["Project Name", "Knowledge driven IoT fault diagnosis assistant (P_311)"],
        ["Document", "Software Requirements Specification"],
        ["Version", "1.1"],
        ["Release Status", "Baseline / Final Project Submission"],
        ["Live Web Application", "https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/"],
        ["GitHub Repository", "https://github.com/deveshikrishna424-coder/iot-fault-diagnosis-p311"],
        ["Platform", "Python 3.11+, Streamlit, FastAPI, Paho-MQTT, SQLite, scikit-learn, Google Gemini"],
        ["Data Inputs", "MQTT telemetry streams (broker.emqx.io) + simulated fleet physics + user symptoms + uploaded PDF/markdown technical manuals"],
        ["Primary Outputs", "24/7 web dashboard, ISO 10816-3 severity badges, RAG root-cause reports, prescribed step-by-step corrective actions, AI Copilot chat"],
        ["Audience", "Students, project guide, evaluators, reliability engineers, and testers"]
    ]
    add_styled_table(doc, ["Item", "Value"], doc_control_data, col_widths=[2.2, 4.6])
    
    style_heading_2(doc, "Revision History")
    rev_data = [
        ["0.1", "October 2026", "Initial requirements, MQTT ingestion schemas, RAG architecture concept", "Deveshi Krishna"],
        ["0.5", "October 2026", "Added ISO 10816-3 standard tables, hybrid TF-IDF vector store, multi-provider LLM engine", "Project Team"],
        ["1.0", "November 2026", "Complete baseline SRS with 22 structured sections, Streamlit Cloud deployment specs, and verified test suite", "Deveshi Krishna"],
        ["1.1", "December 2026", "Added Source Code Implementation section, 24/7 live monitoring fragments, and Playwright keep-alive automation", "Deveshi Krishna"]
    ]
    add_styled_table(doc, ["Version", "Date", "Description", "Author"], rev_data, col_widths=[0.8, 1.2, 3.4, 1.4])

    style_heading_2(doc, "Document Conventions")
    add_bullet(doc, "Functional requirement identifier.", bold_prefix="FR-x: ")
    add_bullet(doc, "Non-functional requirement identifier.", bold_prefix="NFR-x: ")
    add_bullet(doc, "Data requirement identifier.", bold_prefix="DR-x: ")
    add_bullet(doc, "Interface requirement identifier.", bold_prefix="IR-x: ")
    add_body_p(doc, "Example thresholds represent industrial engineering standards (e.g., ISO 10816-3, OSHA 1910.147 LOTO) and are fully configurable demonstration values.")

    # =========================================================================
    # SECTION 3: TABLE OF CONTENTS
    # =========================================================================
    style_heading_1(doc, "3. Table of Contents")
    toc_data = [
        ["1. Cover and Document Purpose", "1"],
        ["2. Document Control and Revision History", "2"],
        ["3. Table of Contents", "3"],
        ["4. Executive Summary", "4"],
        ["5. Introduction and Problem Statement", "5"],
        ["6. Project Objectives", "6"],
        ["7. Scope and System Boundaries", "7"],
        ["8. Stakeholders, Users and Assumptions", "8"],
        ["9. Overall System Description", "9"],
        ["10. System Architecture", "10"],
        ["11. Functional Requirements", "11"],
        ["12. Dashboard and User Interface Requirements", "12"],
        ["13. Sensor Data Acquisition and Processing", "13"],
        ["14. Alert and Threshold Management (ISO 10816-3 Standards)", "14"],
        ["15. Database and Data Management", "15"],
        ["16. Reporting, RAG Knowledge Base and Document Upload", "16"],
        ["17. Non-Functional Requirements", "17"],
        ["18. External Interfaces and Communication", "18"],
        ["19. Security, Validation and Reliability", "19"],
        ["20. Testing and Acceptance Criteria", "20"],
        ["21. Deployment, Maintenance and Future Enhancements", "21"],
        ["22. Source Code Implementation", "22"],
        ["23. Conclusion and References", "23"]
    ]
    add_styled_table(doc, ["Section", "Page"], toc_data, col_widths=[5.6, 1.2])

    add_callout(
        doc,
        "The report is intentionally structured as a 23-page submission-ready SRS matching academic evaluation criteria.",
        title="Navigation Note"
    )

    doc.add_page_break()

    # =========================================================================
    # SECTION 4: EXECUTIVE SUMMARY
    # =========================================================================
    style_heading_1(doc, "4. Executive Summary")
    add_body_p(doc, "The proposed system is a Knowledge Driven IoT Fault Diagnosis Assistant (Project ID: P_311) that continuously senses industrial rotating machinery telemetry (vibration RMS, peak acceleration, casing temperature, phase current, hydraulic pressure, RPM), evaluates international ISO 10816-3 mechanical vibration standards, detects anomalies in real time, and synthesizes root-cause diagnoses and actionable work orders using Retrieval-Augmented Generation (RAG) and Large Language Models (LLM). The platform models four realistic industrial assets: a 3-Phase Induction Motor (MTR-101), a Centrifugal Boiler Feed Pump (PUMP-204), a Rotary Screw Air Compressor (CMP-301), and a Kiln Exhaust Blower Fan (FAN-402).")
    
    style_heading_2(doc, "Core Value of the System")
    add_bullet(doc, "Real-time acquisition of multi-parameter telemetry via MQTT protocol with sub-second latency.", bold_prefix="Centralizes Multi-Sensor Telemetry: ")
    add_bullet(doc, "Maps vibration velocity into Zone A (Good), Zone B (Acceptable), Zone C (Unsatisfactory), and Zone D (Critical Danger) with continuous Equipment Health Index (0-100%) scoring.", bold_prefix="Automated International Standard Compliance: ")
    add_bullet(doc, "Indexes equipment manuals, failure catalogs, and FMEA trees into an in-memory and SQLite-backed hybrid TF-IDF vector database for sub-10ms semantic retrieval.", bold_prefix="Grounding via Technical RAG: ")
    add_bullet(doc, "Employs Google Gemini, OpenAI, or a deterministic expert synthesis engine to explain root causes and prescribe numbered remediation steps assigned to specific technician roles.", bold_prefix="Actionable LLM Root-Cause Reasoning: ")
    add_bullet(doc, "Enables maintenance engineers to ask technical questions in natural language and receive grounded citations.", bold_prefix="Interactive AI Copilot & Fault Lab: ")
    add_bullet(doc, "Deployed 24/7 on Streamlit Community Cloud and backed by dual Cloudflare HTTPS Quick Tunnels for instant mobile access across cellular 4G/5G networks.", bold_prefix="24/7 Universal Remote Access: ")

    style_heading_2(doc, "Expected Outcome")
    add_body_p(doc, "A fully functional prototype deployed 24/7 on Streamlit Cloud (https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/) and backed by a dual FastAPI REST/WebSocket server that enables plant operators to inspect streaming telemetry, inject realistic physical faults (Bearing Spalling, Stator Overheat, Cavitation, Rotor Unbalance, Phase Imbalance), review explainable AI root-cause percentages, and inspect structured step-by-step remediation plans.")

    add_callout(
        doc,
        "Industrial equipment data is difficult to interpret and preserve when only raw sensor readings are available. The proposed assistant converts continuous multi-sensor telemetry into organized, visual, searchable and actionable intelligence.",
        title="Primary Problem Addressed"
    )

    # =========================================================================
    # SECTION 5: INTRODUCTION AND PROBLEM STATEMENT
    # =========================================================================
    style_heading_1(doc, "5. Introduction and Problem Statement")
    style_heading_2(doc, "5.1 Background")
    add_body_p(doc, "Modern manufacturing plants, refineries, and power stations rely on rotating machinery. Unplanned downtime costs industrial facilities thousands of dollars per hour. Predictive maintenance (PdM) and condition monitoring systems (CMS) have emerged to detect degradations before catastrophic breakdowns happen. However, interpreting complex vibration spectra, thermal gradients, and cavitation signatures requires specialized reliability engineers who are rarely available 24/7 on the shop floor.")

    style_heading_2(doc, "5.2 Problem Statement")
    add_bullet(doc, "Existing SCADA systems provide basic threshold alarms without explaining whether the fault is unbalance, bearing raceway spalling, or fluid cavitation.", bold_prefix="Lack of Automated Root-Cause Explanation: ")
    add_bullet(doc, "Heavy equipment manuals, ISO standards, and OEM troubleshooting guidelines reside in paper binders or static PDFs, entirely disconnected from live telemetry feeds.", bold_prefix="Disconnected Knowledge Repositories: ")
    add_bullet(doc, "When anomalies occur during night shifts or in unmanned pump houses, diagnostic delays lead to irreversible mechanical seizures.", bold_prefix="Delayed Human Intervention: ")
    add_bullet(doc, "Proprietary monitoring hardware is costly, rigid, and inaccessible outside the corporate intranet without complex VPN configurations.", bold_prefix="Hardware and Vendor Lock-in: ")
    add_bullet(doc, "Plant supervisors cannot inspect fleet health from their mobile devices over cellular 4G/5G networks without specialized proprietary software.", bold_prefix="Absence of 24/7 Universal Access: ")

    style_heading_2(doc, "5.3 Proposed Solution")
    add_body_p(doc, "Project P_311 delivers a lightweight, scalable, and modular software platform. By unifying MQTT pub/sub messaging, a curated RAG knowledge engine, and generative LLM reasoning, the system transforms real-time sensor metrics into human-readable, technically rigorous diagnostic assessments. A responsive Streamlit Cloud Web Cockpit backed by a FastAPI dual REST/WebSocket hub enables plant operators to access machine telemetry, execute automated AI diagnoses, and test fault scenarios 24/7 from any device worldwide.")

    add_callout(
        doc,
        "Separate data acquisition, validation, storage, visualization, vector RAG retrieval, and LLM reasoning into modular services so that each part can be tested and extended independently.",
        title="Design Principle"
    )

    doc.add_page_break()

    # =========================================================================
    # SECTION 6: PROJECT OBJECTIVES
    # =========================================================================
    style_heading_1(doc, "6. Project Objectives")
    style_heading_2(doc, "6.1 Primary Objectives")
    obj_data = [
        ["O1", "Acquire multi-sensor industrial telemetry (vibration RMS, peak acceleration, temperature, current, pressure, RPM) via MQTT pub/sub protocol."],
        ["O2", "Automatically evaluate machine health against the international ISO 10816-3 Mechanical Vibration Standard (Zones A, B, C, D)."],
        ["O3", "Compute a real-time Equipment Health Index (EHI, 0-100%) factoring vibration velocity, high-frequency acceleration, and thermal rise."],
        ["O4", "Build an in-memory and SQLite-backed RAG Hybrid Vector Store indexing industrial equipment catalogs, FMEA trees, and OSHA safety rules."],
        ["O5", "Integrate a multi-provider LLM Diagnostic Engine (Google Gemini, OpenAI GPT, and offline Expert Knowledge Synthesizer) to generate root-cause analyses."],
        ["O6", "Generate structured corrective remediation steps specifying step order, urgency level, and designated technician trade."],
        ["O7", "Provide an interactive AI Copilot Chat allowing maintenance engineers to query machinery health and standards in natural language."],
        ["O8", "Provide an interactive Fault Injection Lab simulating real industrial failure modes (Bearing Wear, Motor Overheat, Cavitation, Rotor Unbalance, Phase Imbalance)."],
        ["O9", "Deploy the complete platform to Streamlit Community Cloud for 24/7 zero-cost public access from any device worldwide."],
        ["O10", "Provide dual-engine deployment capability supporting both Streamlit interactive dashboards and FastAPI WebSocket SCADA interfaces."]
    ]
    add_styled_table(doc, ["ID", "Objective"], obj_data, col_widths=[0.8, 6.0])

    style_heading_2(doc, "6.2 Secondary Objectives")
    add_bullet(doc, "Ground all diagnostic prescriptions in verified technical citations, eliminating human guesswork.")
    add_bullet(doc, "Enforce OSHA 29 CFR 1910.147 Lockout/Tagout (LOTO) safety protocols in every generated diagnostic output.")
    add_bullet(doc, "Support dynamic runtime document ingestion (.md and .txt) into vector memory without requiring server restarts.")
    add_bullet(doc, "Ensure 100% offline functionality through fallback heuristic rule synthesis when external cloud LLM APIs are unreachable.")

    style_heading_2(doc, "6.3 Success Indicators")
    succ_data = [
        ["MQTT Ingestion Latency", "Ingest, parse, and evaluate telemetry frame within < 50 ms."],
        ["RAG Semantic Search", "Retrieve top-4 relevant manual chunks within < 15 ms."],
        ["LLM Diagnostic Generation", "Complete structured root-cause report in < 2.5 s (API) or < 10 ms (Expert Engine)."],
        ["Test Suite Verification", "100% pass rate across all 15 unit and integration tests (tests/test_*.py)."],
        ["24/7 Availability", "Zero downtime on Streamlit Community Cloud with mobile-responsive rendering."]
    ]
    add_styled_table(doc, ["Indicator", "Target"], succ_data, col_widths=[2.4, 4.4])

    # =========================================================================
    # SECTION 7: SCOPE AND SYSTEM BOUNDARIES
    # =========================================================================
    style_heading_1(doc, "7. Scope and System Boundaries")
    style_heading_2(doc, "7.1 In Scope")
    add_bullet(doc, "Multi-sensor industrial telemetry simulation for 4 diverse machines: Induction Motor (MTR-101), Boiler Feed Pump (PUMP-204), Air Compressor (CMP-301), and Kiln Blower (FAN-402).")
    add_bullet(doc, "Real-time MQTT messaging over EMQX Cloud (broker.emqx.io:1883) with QoS-0/1 delivery across iot/p311/telemetry/# and iot/p311/alerts/#.")
    add_bullet(doc, "RAG knowledge base containing ISO 10816 standards, motor fault catalogs, pump cavitation guides, compressor manuals, and OSHA LOTO procedures.")
    add_bullet(doc, "Multi-provider LLM diagnostic engine supporting Google Gemini, OpenAI GPT-4o-mini, and deterministic expert synthesis.")
    add_bullet(doc, "Streamlit Community Cloud 24/7 deployment (https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/).")
    add_bullet(doc, "Automated Cloudflare Quick Tunnel integration generating public HTTPS endpoints on startup.")
    add_bullet(doc, "Complete test suite (15 unit and integration tests passing 100%).")

    style_heading_2(doc, "7.2 Out of Scope for the Core Prototype")
    add_bullet(doc, "High-voltage 440V physical factory switchgear (digital twin actuator control is implemented).")
    add_bullet(doc, "Direct physical transducer manufacturing or silicon sensor PCB fabrication.")
    add_bullet(doc, "Multi-tenant enterprise Active Directory / LDAP user credential provisioning.")

    style_heading_2(doc, "7.3 System Boundary")
    bound_data = [
        ["Telemetry Ingestion", "Schema validation, ISO classification, DB storage", "Physical transducers and microcontrollers"],
        ["Transport", "Paho-MQTT v2 client, WebSocket hub", "Public Internet, cellular 4G/5G, local Wi-Fi"],
        ["Knowledge Engine", "Markdown chunking, TF-IDF vectorizer, SQLite storage", "External document repositories or OEM web portals"],
        ["Diagnostic Reasoning", "Prompt assembly, Gemini API client, Expert Synthesizer", "Cloud LLM endpoints (Google Generative AI, OpenAI)"],
        ["Presentation", "Streamlit reactive cockpit, Chart.js HTML5 UI", "Client web browser on phone, tablet or PC"]
    ]
    add_styled_table(doc, ["Boundary Element", "Inside System", "Outside / External"], bound_data, col_widths=[1.8, 2.6, 2.4])

    doc.add_page_break()

    # =========================================================================
    # SECTION 8: STAKEHOLDERS, USERS AND ASSUMPTIONS
    # =========================================================================
    style_heading_1(doc, "8. Stakeholders, Users and Assumptions")
    style_heading_2(doc, "8.1 Stakeholders")
    stk_data = [
        ["Project Candidate (Deveshi Krishna)", "Implement system architecture, MQTT client, RAG vector pipeline, LLM integration, Streamlit UI, documentation."],
        ["Project Supervisor (Ashish Kumar)", "Review architecture, requirements, ISO standards compliance, viva presentation, and results."],
        ["Plant Reliability Specialist", "Monitor fleet health, execute RAG diagnoses, review prescribed remediation steps."],
        ["Shop Floor Operator", "Monitor ISO severity badges, observe threshold alarms, trigger fault simulations."],
        ["Academic Evaluators", "Verify functional requirements, test coverage, code quality, and cloud accessibility."]
    ]
    add_styled_table(doc, ["Stakeholder", "Interest / Responsibility"], stk_data, col_widths=[2.4, 4.4])

    style_heading_2(doc, "8.2 User Roles")
    add_bullet(doc, "Views live fleet telemetry, inspects real-time charts, observes ISO zone changes, and reviews alert banners.", bold_prefix="Operator Role: ")
    add_bullet(doc, "Executes RAG-powered diagnoses, inputs observed mechanical symptoms, reviews root-cause analysis, and assigns corrective work orders.", bold_prefix="Reliability Specialist Role: ")
    add_bullet(doc, "Utilizes Demo Mode and fault injection controls to verify anomaly detection and diagnosis responses.", bold_prefix="Developer / Test Role: ")

    style_heading_2(doc, "8.3 Assumptions & Constraints")
    add_bullet(doc, "Host system or cloud container runs Python 3.11+ with required packages (streamlit, fastapi, paho-mqtt, scikit-learn).")
    add_bullet(doc, "Internet connectivity is available for public MQTT broker access and Google Gemini API communication.")
    add_bullet(doc, "If external LLM API keys are absent, the application automatically engages the built-in Expert Knowledge Synthesizer without failing.")
    add_bullet(doc, "Sensors are subject to electrical noise, thermal drift, and physical vibration artifacts.")

    # =========================================================================
    # SECTION 9: OVERALL SYSTEM DESCRIPTION
    # =========================================================================
    style_heading_1(doc, "9. Overall System Description")
    style_heading_2(doc, "9.1 Product Perspective")
    add_body_p(doc, "Project P_311 is a knowledge-driven, cyber-physical artificial intelligence platform. Simulated or physical edge machines collect multi-sensor data, a communication layer transfers payloads via MQTT/REST, the Python backend performs validation, ISO standard classification, and RAG semantic retrieval, while Streamlit and FastAPI deliver reactive visualization, governance, and reporting.")

    style_heading_2(doc, "9.2 Major Modules")
    mod_data = [
        ["Sensor Edge Layer", "Acquires physical measurements or simulated machine physics", "Temp, Vib, Peak Accel, Current, Pressure, RPM"],
        ["MQTT Transport", "Publishes and subscribes to telemetry & alert topics", "QoS-0/1 validated JSON messages"],
        ["RAG Vector Store", "Indexes equipment manuals and performs hybrid semantic search", "Top-K relevant manual excerpts + similarity scores"],
        ["LLM Diagnostic Engine", "Multi-provider generative reasoning & expert synthesis", "Failure mode, root cause, RUL, prescribed actions"],
        ["Database Layer", "Persists telemetry logs, active alerts, and knowledge chunks", "Queryable SQLite database (iot_diagnostics.db)"],
        ["Streamlit Web Cockpit", "Renders live gauges, charts, AI chat, and fault injection lab", "Interactive 24/7 web application"],
        ["FastAPI & Tunnels", "Serves REST endpoints, WebSockets, and public HTTPS links", "JSON API responses and Cloudflare tunnels"]
    ]
    add_styled_table(doc, ["Module", "Purpose", "Key Outputs"], mod_data, col_widths=[1.8, 2.8, 2.2])

    add_bullet(doc, "https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/", bold_prefix="Live Web Application URL: ")
    add_bullet(doc, "https://github.com/deveshikrishna424-coder/iot-fault-diagnosis-p311", bold_prefix="GitHub Code Repository: ")

    doc.add_page_break()

    # =========================================================================
    # SECTION 10: SYSTEM ARCHITECTURE
    # =========================================================================
    style_heading_1(doc, "10. System Architecture")
    style_heading_2(doc, "10.1 Logical Architecture")
    arch_data = [
        ["1. Device Layer", "ESP32 / Microcontrollers / Fleet Simulator", "Measure signals, generate realistic physics, format JSON payloads."],
        ["2. Transport Layer", "EMQX Cloud / Mosquitto MQTT", "Publish/subscribe message transport with TLS encryption across iot/p311/#."],
        ["3. Processing Layer", "ISO 10816 Classifier + TF-IDF Vectorizer", "Validate data, scale features, evaluate ISO severity zones, index manuals."],
        ["4. Reasoning Layer", "Google Gemini / OpenAI / Expert Synthesizer", "Formulate contextual prompts, synthesize root causes, output LOTO actions."],
        ["5. Presentation Layer", "Streamlit Cockpit + FastAPI SCADA", "Render live digital twin cards, time-series charts, controls, and reports."]
    ]
    add_styled_table(doc, ["Layer", "Component", "Responsibilities"], arch_data, col_widths=[1.5, 2.5, 2.8])

    style_heading_2(doc, "10.2 Architecture Decision")
    add_callout(
        doc,
        "Use modular interfaces and services so that future versions can swap SQLite for MongoDB Atlas, replace local simulation with physical ESP32 fleets, or route alarms to cloud webhooks without redesigning the UI.",
        title="Architecture Decision"
    )

    # =========================================================================
    # SECTION 11: FUNCTIONAL REQUIREMENTS
    # =========================================================================
    style_heading_1(doc, "11. Functional Requirements")
    add_body_p(doc, "The following requirements define the behavior that the completed prototype shall provide:")
    
    fr_data = [
        ["FR-01", "System shall accept telemetry payloads containing device_id, vibration_rms, vibration_peak, temperature, current_draw, rpm, pressure, and flow_rate."],
        ["FR-02", "System shall identify each incoming record by unique asset device ID."],
        ["FR-03", "System shall assign or validate an ISO-8601 UTC timestamp for each reading."],
        ["FR-04", "System shall reject malformed, missing, or physically out-of-range values."],
        ["FR-05", "System shall store valid readings in SQLite tables (telemetry_logs)."],
        ["FR-06", "System shall display the most recent valid readings on the dashboard metrics cards."],
        ["FR-07", "System shall classify vibration velocity against ISO 10816-3 severity zones (Zone A, B, C, D)."],
        ["FR-08", "System shall plot telemetry parameters as interactive real-time time-series charts."],
        ["FR-09", "System shall calculate an Equipment Health Index (0-100%) factoring vibration, peak accel, and heat."],
        ["FR-10", "System shall generate an alert when telemetry breaches Zone C/D limits or temperature exceeds 80°C."],
        ["FR-11", "System shall record alert timestamp, value, threshold, severity, and resolution status."],
        ["FR-12", "System shall chunk and index technical markdown manuals into a hybrid TF-IDF vector database."],
        ["FR-13", "System shall perform semantic retrieval returning top-K knowledge citations for active faults."],
        ["FR-14", "System shall invoke Google Gemini, OpenAI, or Expert Synthesizer to generate structured root-cause reports."],
        ["FR-15", "System shall output prioritized remediation steps with urgency and designated technician roles."],
        ["FR-16", "System shall enforce OSHA Lockout/Tagout (LOTO) 29 CFR 1910.147 safety rules in every diagnosis."],
        ["FR-17", "System shall provide an interactive AI Copilot Chat grounded in indexed technical manuals."],
        ["FR-18", "System shall provide an interactive Fault Injection Lab simulating industrial failure modes."],
        ["FR-19", "System shall support dynamic runtime upload and indexing of new .md and .txt technical manuals."],
        ["FR-20", "System shall run 24/7 on Streamlit Community Cloud with automatic reconnection."]
    ]
    add_styled_table(doc, ["ID", "Requirement Specification"], fr_data, col_widths=[1.0, 5.8])

    doc.add_page_break()

    # =========================================================================
    # SECTION 12: DASHBOARD AND USER INTERFACE REQUIREMENTS
    # =========================================================================
    style_heading_1(doc, "12. Dashboard and User Interface Requirements")
    style_heading_2(doc, "12.1 Main Dashboard Components")
    ui_data = [
        ["Header & Status Bar", "Platform title, P_311 badge, RAG badge, MQTT connection status, indexed chunks count."],
        ["Health & Status Cards", "Current vibration RMS, peak accel, temperature, current, pressure, health score, ISO zone."],
        ["Trend Charts", "Real-time interactive time-series plots with ISO Zone A/B/C/D threshold reference lines."],
        ["Diagnosis Result Panel", "Severity banner, fault identified, ISO compliance, root cause, action cards, citations."],
        ["AI Copilot Chat", "Conversational chat interface (st.chat_message) grounded by RAG technical manuals."],
        ["Fault Injection Lab", "Interactive buttons to simulate Bearing Wear, Cavitation, Overheat, Unbalance, Phase Imbalance."],
        ["RAG Knowledge Explorer", "Search input to query indexed technical manuals and in-app file uploader to ingest new docs."]
    ]
    add_styled_table(doc, ["UI Area", "Required Information"], ui_data, col_widths=[2.4, 4.4])

    style_heading_2(doc, "12.2 Navigation Structure")
    add_bullet(doc, "Fleet Telemetry Dashboard: live metrics, health scores, and time-series trend charts.")
    add_bullet(doc, "Knowledge-Driven Diagnosis: machine selector, symptom notes input, and LLM diagnostic cards.")
    add_bullet(doc, "AI Copilot Chat: natural language troubleshooting assistant with technical document grounding.")
    add_bullet(doc, "Fault Injection Lab: controlled physical fault simulator with one-click restore to normal.")
    add_bullet(doc, "RAG Knowledge Base: semantic document search and runtime file uploader.")
    add_bullet(doc, "24/7 Cloud Deployment: GitHub repository synchronization and Streamlit Cloud guide.")

    style_heading_2(doc, "12.3 User Experience & Accessibility")
    add_body_p(doc, "The interface does not rely solely on color to communicate equipment status. Every operational condition is accompanied by explicit text labels (NORMAL, WARNING, CRITICAL, ISO Zone A/B/C/D). A dark-mode industrial CSS palette (#0b0f17) provides high visual contrast and minimizes operator eye strain.")

    # =========================================================================
    # SECTION 13: SENSOR DATA ACQUISITION AND PROCESSING
    # =========================================================================
    style_heading_1(doc, "13. Sensor Data Acquisition and Processing")
    style_heading_2(doc, "13.1 Input Payload Schema (JSON)")
    json_snippet = (
        '{\n'
        '  "device_id": "MTR-101",\n'
        '  "device_type": "Induction Motor",\n'
        '  "timestamp": "2026-11-01T07:15:30.124Z",\n'
        '  "vibration_rms": 5.42,\n'
        '  "vibration_peak": 3.15,\n'
        '  "temperature": 86.4,\n'
        '  "current_draw": 24.8,\n'
        '  "rpm": 1480.0,\n'
        '  "pressure": null,\n'
        '  "flow_rate": null,\n'
        '  "fault_code": "E101_BEARING_DEGRADATION"\n'
        '}'
    )
    add_body_p(doc, json_snippet, bold_prefix="Payload Example: ")

    style_heading_2(doc, "13.2 Validation Rules")
    val_data = [
        ["Vibration Velocity RMS", "Numeric float; physically bounded between 0.0 and 50.0 mm/s."],
        ["Peak Acceleration", "Numeric float; physically bounded between 0.0 and 20.0 g."],
        ["Temperature", "Numeric float; physically bounded between -20.0°C and 200.0°C."],
        ["Current Draw", "Numeric float; physically bounded between 0.0 and 250.0 A."],
        ["Timestamp", "Valid ISO-8601 UTC parseable date/time string."]
    ]
    add_styled_table(doc, ["Parameter", "Validation Rule"], val_data, col_widths=[2.4, 4.4])

    doc.add_page_break()

    # =========================================================================
    # SECTION 14: ALERT AND THRESHOLD MANAGEMENT
    # =========================================================================
    style_heading_1(doc, "14. Alert and Threshold Management (ISO 10816-3 Standards)")
    style_heading_2(doc, "14.1 International Standards Reference Table")
    iso_data = [
        ["Medium Machines (Group 2, Rigid)", "< 1.4 mm/s", "1.4 - 2.8 mm/s", "2.8 - 4.5 mm/s", "> 4.5 mm/s"],
        ["Medium Machines (Group 2, Flexible)", "< 2.3 mm/s", "2.3 - 4.5 mm/s", "4.5 - 7.1 mm/s", "> 7.1 mm/s"],
        ["Large Machines (Group 1, Rigid)", "< 2.3 mm/s", "2.3 - 4.5 mm/s", "4.5 - 7.1 mm/s", "> 7.1 mm/s"],
        ["Large Machines (Group 1, Flexible)", "< 3.5 mm/s", "3.5 - 7.1 mm/s", "7.1 - 11.0 mm/s", "> 11.0 mm/s"]
    ]
    add_styled_table(doc, ["Machine Class", "Zone A (Good)", "Zone B (Acceptable)", "Zone C (Unsatisfactory)", "Zone D (Danger)"], iso_data)

    style_heading_2(doc, "14.2 High-Frequency Peak Acceleration Limits (Bearings)")
    add_bullet(doc, "< 0.8 g (normal operation)", bold_prefix="Normal baseline: ")
    add_bullet(doc, "0.8 - 1.8 g (ultrasonic stress waves detectable)", bold_prefix="Early micro-spalling: ")
    add_bullet(doc, "1.8 - 3.5 g (BPFO/BPFI defect frequencies)", bold_prefix="Advanced raceway pitting: ")
    add_bullet(doc, "> 3.5 g with bearing casing temperature > 80°C", bold_prefix="Imminent bearing seizure: ")

    style_heading_2(doc, "14.3 Alert Record Schema")
    alert_schema = [
        ["id", "Integer", "Auto-increment primary key."],
        ["device_id", "String", "Machine identifier (e.g. MTR-101)."],
        ["severity", "String", "Priority: CRITICAL or WARNING."],
        ["fault_code", "String", "Active failure code (e.g. E101_BEARING_DEGRADATION)."],
        ["message", "String", "Descriptive violation (e.g. ISO Zone D violation: Vib 5.4 mm/s, Temp 86.4°C)."],
        ["timestamp", "ISO UTC", "Exact detection timestamp."],
        ["resolved", "Boolean", "Incident lifecycle tracking indicator."]
    ]
    add_styled_table(doc, ["Field", "Type", "Description"], alert_schema, col_widths=[1.5, 1.2, 4.1])

    # =========================================================================
    # SECTION 15: DATABASE AND DATA MANAGEMENT
    # =========================================================================
    style_heading_1(doc, "15. Database and Data Management")
    style_heading_2(doc, "15.1 Database Technology")
    add_body_p(doc, "The platform uses SQLite 3 (app/data/iot_diagnostics.db) for lightweight, embedded, zero-configuration persistence that travels seamlessly across local machines, Docker containers, and Streamlit Community Cloud instances.")

    style_heading_2(doc, "15.2 Core Collections / Tables")
    db_tables = [
        ["telemetry_logs", "id, device_id, timestamp, vibration_rms, vibration_peak, temperature, current_draw, pressure, health_index, iso_zone, is_anomaly", "Stores raw sensor measurements with time-series indexing."],
        ["fault_alerts", "id, device_id, severity, fault_code, message, timestamp, resolved", "Incident lifecycle and alert tracking collection."],
        ["knowledge_chunks", "id, doc_id, title, category, section, content, created_at", "RAG indexed document excerpts with section headings."]
    ]
    add_styled_table(doc, ["Table / Collection", "Important Fields", "Purpose"], db_tables, col_widths=[1.8, 2.6, 2.4])

    doc.add_page_break()

    # =========================================================================
    # SECTION 16: REPORTING, RAG KNOWLEDGE BASE AND DOCUMENT UPLOAD
    # =========================================================================
    style_heading_1(doc, "16. Reporting, RAG Knowledge Base and Document Upload")
    style_heading_2(doc, "16.1 Curated Industrial Documents")
    add_bullet(doc, "Machine classifications, velocity limits, severity zones, and bearing peak acceleration criteria.", bold_prefix="iso_10816_vibration_standards.md: ")
    add_bullet(doc, "Bearing raceway spalling (BPFO, BPFI), stator thermal overload, rotor unbalance, coupling misalignment, and phase imbalance.", bold_prefix="induction_motor_fault_catalog.md: ")
    add_bullet(doc, "Hydrodynamic cavitation, NPSH starvation, mechanical seal dry run, and impeller clearance wear.", bold_prefix="centrifugal_pump_fault_catalog.md: ")
    add_bullet(doc, "Discharge overtemperature, oil separator blockage, and rotor scuffing.", bold_prefix="screw_compressor_fault_catalog.md: ")
    add_bullet(doc, "OSHA Lockout/Tagout (LOTO), pressurized fluid safety, and diagnostic decision matrices.", bold_prefix="standard_fmea_procedures.md: ")

    style_heading_2(doc, "16.2 In-App Dynamic Document Uploader")
    add_body_p(doc, "Plant engineers can upload new technical manuals (.md or .txt) directly via Tab 5 of the Streamlit dashboard. The backend chunks the document, updates SQLite, and recalculates the TF-IDF vector matrix in under 500 ms without interrupting live telemetry monitoring.")

    # =========================================================================
    # SECTION 17: NON-FUNCTIONAL REQUIREMENTS
    # =========================================================================
    style_heading_1(doc, "17. Non-Functional Requirements")
    nfr_data = [
        ["NFR-01", "Usability", "Primary telemetry cards and health scores understandable at a glance with clear labels."],
        ["NFR-02", "Performance", "Dashboard page interactions and chart updates respond within < 100 milliseconds; RAG retrieval in < 15 ms."],
        ["NFR-03", "Reliability", "Stored telemetry and knowledge chunks persist reliably across application restarts."],
        ["NFR-04", "Maintainability", "Modular Python code separating models, MQTT, RAG vector store, LLM engine, and UI."],
        ["NFR-05", "Scalability", "Architecture supports up to 100 concurrent edge microcontrollers publishing at 1 Hz."],
        ["NFR-06", "Portability", "Runs seamlessly on Windows, Linux, macOS, and Streamlit Community Cloud with Python 3.11+."],
        ["NFR-07", "Data Integrity", "Corrupted or out-of-order payloads are rejected without damaging database records."],
        ["NFR-08", "Availability", "Clear connection indicators reflect broker status; stale data is never shown as live."],
        ["NFR-09", "Accessibility", "Dark-mode palette (#0b0f17) provides high visual contrast with text-based state labels."],
        ["NFR-10", "Testability", "Demo Mode with fault-injection lab enables comprehensive testing without physical sensors."]
    ]
    add_styled_table(doc, ["ID", "Quality Area", "Requirement Specification"], nfr_data, col_widths=[1.0, 1.8, 4.0])

    # =========================================================================
    # SECTION 18: EXTERNAL INTERFACES AND COMMUNICATION
    # =========================================================================
    style_heading_1(doc, "18. External Interfaces and Communication")
    ext_data = [
        ["MQTT Broker", "MQTT v3.1.1 / v5.0", "TCP 1883 / TLS 8883", "Edge telemetry ingestion and alert publishing (broker.emqx.io)."],
        ["Streamlit Cockpit", "HTTPS / WSS", "Port 8501 (Cloud: 443)", "Primary reactive user dashboard (https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/)."],
        ["FastAPI REST API", "HTTP / JSON", "Port 8000", "Programmatic REST endpoints (/api/devices, /api/diagnose)."],
        ["WebSocket Hub", "WS / WSS", "/ws/live", "Duplex streaming of real-time telemetry frames and threshold alerts."],
        ["Cloudflare Tunnel", "HTTPS / QUIC", "Port 443", "Automated zero-config public tunnel (https://*.trycloudflare.com)."],
        ["Google Gemini API", "HTTPS REST", "Port 443", "Generative LLM fault diagnosis and Copilot chat synthesis."]
    ]
    add_styled_table(doc, ["Interface", "Protocol", "Port / Endpoint", "Role"], ext_data, col_widths=[1.6, 1.5, 1.5, 2.2])

    doc.add_page_break()

    # =========================================================================
    # SECTION 19: SECURITY, VALIDATION AND RELIABILITY
    # =========================================================================
    style_heading_1(doc, "19. Security, Validation and Reliability")
    style_heading_2(doc, "19.1 Input Validation & Error Handling")
    add_bullet(doc, "Pydantic models validate all incoming telemetry fields, discarding malformed JSON, NaN values, or non-numerical readings.")
    add_bullet(doc, "File uploads are restricted to .md and .txt extensions with a 10 MB ceiling to prevent memory exhaustion.")
    add_bullet(doc, "Dynamic try-catch wrappers around MQTT connection loops guarantee automatic reconnection during transient network drops.")

    style_heading_2(doc, "19.2 Credential Protection & Failover")
    add_bullet(doc, "API keys (Gemini, OpenAI) are managed via Streamlit Secrets (.streamlit/secrets.toml), .env files, or encrypted environment variables.")
    add_bullet(doc, "Git remote URLs and repositories are sanitized; no plaintext access tokens are stored in source code.")
    add_bullet(doc, "If the Google Gemini or OpenAI API experiences downtime or rate-limiting, the diagnostic engine automatically engages the internal Knowledge-Driven Expert Synthesizer, ensuring zero user-facing outages.")

    # =========================================================================
    # SECTION 20: TESTING AND ACCEPTANCE CRITERIA
    # =========================================================================
    style_heading_1(doc, "20. Testing and Acceptance Criteria")
    style_heading_2(doc, "20.1 Test Levels & Suite Summary")
    add_body_p(doc, "The test suite consists of 15 automated unit and integration tests located in tests/ running under Python unittest. All 15 tests pass with a 100% success rate in 0.076 seconds.")

    tc_data = [
        ["TC-01", "test_rag.py", "Validates chunk indexing from markdown documents.", "PASS"],
        ["TC-02", "test_rag.py", "Bearing raceway defect query returns relevant motor manual chunks.", "PASS"],
        ["TC-03", "test_rag.py", "Centrifugal pump cavitation search retrieves NPSH guidelines.", "PASS"],
        ["TC-04", "test_rag.py", "ISO 10816 query returns vibration velocity severity tables.", "PASS"],
        ["TC-05", "test_diagnosis.py", "ISO 10816 zone classification math (Zones A, B, C, D).", "PASS"],
        ["TC-06", "test_diagnosis.py", "Expert RAG diagnostic synthesis for bearing faults.", "PASS"],
        ["TC-07", "test_diagnosis.py", "AI Copilot chat inquiry generates technically valid replies.", "PASS"],
        ["TC-08", "test_mqtt.py", "Pydantic telemetry model validation and field defaults.", "PASS"],
        ["TC-09", "test_mqtt.py", "Multi-asset fleet telemetry generator output integrity.", "PASS"],
        ["TC-10", "test_mqtt.py", "Controlled fault injection alters machine vibration physics.", "PASS"],
        ["TC-11", "test_api.py", "GET /api/info returns Project Name and Project ID (P_311).", "PASS"],
        ["TC-12", "test_api.py", "GET /api/devices returns state of all 4 fleet machines.", "PASS"],
        ["TC-13", "test_api.py", "GET / serves responsive HTML5 SCADA web dashboard.", "PASS"],
        ["TC-14", "test_api.py", "POST /api/diagnose performs full end-to-end RAG diagnosis.", "PASS"],
        ["TC-15", "test_api.py", "POST /api/chat returns grounded AI Copilot response.", "PASS"]
    ]
    add_styled_table(doc, ["ID", "Scope", "Verification Focus", "Status"], tc_data, col_widths=[0.8, 1.6, 3.6, 0.8])

    doc.add_page_break()

    # =========================================================================
    # SECTION 21: DEPLOYMENT, MAINTENANCE AND FUTURE ENHANCEMENTS
    # =========================================================================
    style_heading_1(doc, "21. Deployment, Maintenance and Future Enhancements")
    style_heading_2(doc, "21.1 Deployment Steps")
    add_bullet(doc, "Install Python 3.11+ on local workstation or cloud container.")
    add_bullet(doc, "Clone Git repository: https://github.com/deveshikrishna424-coder/iot-fault-diagnosis-p311.git")
    add_bullet(doc, "Install dependencies via pip: pip install -r requirements.txt")
    add_bullet(doc, "Launch application locally: streamlit run streamlit_app.py (opens at localhost:8501).")
    add_bullet(doc, "24/7 Live Cloud Production: https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/")
    add_bullet(doc, "Configure EMQX Cloud broker credentials and Gemini API key in settings or Streamlit Secrets.")

    style_heading_2(doc, "21.2 Future Enhancements")
    enh_data = [
        ["TinyML on Edge Microcontrollers", "Execute quantized neural inference directly on ESP32-S3 for offline safety."],
        ["FFT Frequency Spectrum Graphs", "Render real-time Fast Fourier Transform (FFT) harmonic peak spectra (1X, 2X, BPFO, BPFI)."],
        ["OPC-UA / Modbus TCP Bridges", "Direct industrial fieldbus connectivity for Siemens S7 and Allen-Bradley PLCs."],
        ["Mobile Push Notifications", "Instant alerts via Firebase Cloud Messaging and Telegram bot."]
    ]
    add_styled_table(doc, ["Enhancement", "Expected Benefit"], enh_data, col_widths=[2.4, 4.4])

    # =========================================================================
    # SECTION 22: SOURCE CODE IMPLEMENTATION
    # =========================================================================
    doc.add_page_break()
    style_heading_1(doc, "22. Source Code Implementation")
    add_body_p(doc, "This section documents the core production source modules implemented in Python 3.11+ for Project P_311, covering MQTT telemetry ingestion, RAG hybrid vector retrieval, ISO 10816-3 classification, multi-provider LLM diagnostics, live Streamlit UI fragments, and 24/7 cloud keep-alive automation.")

    style_heading_2(doc, "22.1 Project Repository Directory Structure")
    add_code_block(
        doc,
        """P_311_IoT_Fault_Diagnosis_Assistant/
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
└── streamlit_app.py              # Main 24/7 Streamlit Cloud Web Cockpit entrypoint""",
        title="Repository Structure (deveshikrishna424-coder/iot-fault-diagnosis-p311)"
    )

    style_heading_2(doc, "22.2 MQTT Telemetry Ingestion & ISO 10816-3 Classifier (app/mqtt/client.py)")
    add_code_block(
        doc,
        """def _handle_telemetry(self, data: dict):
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
            self.publish_alert(alert_payload)""",
        title="Excerpt: app/mqtt/client.py — Telemetry Processing, ISO Zoning & Alert Dispatch"
    )

    style_heading_2(doc, "22.3 RAG Hybrid Vector Store & Semantic Retrieval (app/rag/store.py)")
    add_code_block(
        doc,
        """def load_and_index(self):
    \"\"\"Load all documents from knowledge directory and build hybrid vector index.\"\"\"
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
    \"\"\"Perform semantic similarity search against knowledge chunks.\"\"\"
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
    return results""",
        title="Excerpt: app/rag/store.py — TF-IDF N-Gram Vectorization & Cosine Search"
    )

    style_heading_2(doc, "22.4 LLM & Expert Diagnostic Engine (app/llm/diagnosis_engine.py)")
    add_code_block(
        doc,
        """async def diagnose(self, request: DiagnosisRequest, latest_telemetry: Optional[TelemetryData] = None) -> DiagnosisResponse:
    \"\"\"Run full RAG + LLM diagnosis on IoT machine.\"\"\"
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
    return diagnosis_response""",
        title="Excerpt: app/llm/diagnosis_engine.py — RAG + Multi-Provider LLM Pipeline"
    )

    style_heading_2(doc, "22.5 24/7 Streamlit Live Monitoring & Fragment Auto-Refresh (streamlit_app.py)")
    add_code_block(
        doc,
        """@st.cache_resource
def init_backend_services():
    \"\"\"Start MQTT manager, Simulator, and index RAG vector base.\"\"\"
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
        _render_fleet_dashboard_body()""",
        title="Excerpt: streamlit_app.py — Cached Backend Services & Non-Blocking Fragment Refresh"
    )

    style_heading_2(doc, "22.6 24/7 Cloud Keep-Alive Monitor & GitHub Workflow")
    add_code_block(
        doc,
        """# keep_alive_monitor.py — Headless Playwright Wake-Up & Uptime Check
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
        return "IoT Fault Diagnosis" in title or "Streamlit" in title""",
        title="Excerpt: keep_alive_monitor.py — Automated Cloud Wake-Up"
    )
    add_code_block(
        doc,
        """name: Keep Streamlit App Awake 24/7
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
        run: python keep_alive_monitor.py --playwright""",
        title="Excerpt: .github/workflows/keep_alive.yml — GitHub Actions 24/7 Scheduler"
    )

    doc.add_page_break()

    # =========================================================================
    # SECTION 23: CONCLUSION AND REFERENCES
    # =========================================================================
    style_heading_1(doc, "23. Conclusion and References")
    style_heading_2(doc, "23.1 Conclusion")
    add_body_p(doc, "This Software Requirements Specification defines an intelligent, full-stack cyber-physical platform for the Knowledge Driven IoT Fault Diagnosis Assistant (Project ID: P_311). The system bridges multi-sensor edge acquisition with an automated ISO 10816-3 vibration standard classifier, a hybrid vector RAG retrieval store, and a generative LLM diagnostic engine capable of synthesizing root-cause analyses and prioritized remediation actions in under 3 seconds. By hosting the application 24/7 on Streamlit Community Cloud (https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/) and GitHub with automated Playwright keep-alive scheduling, the platform proves that enterprise-grade predictive maintenance can be delivered at zero ongoing operational cost.")

    style_heading_2(doc, "23.2 Key Deliverables")
    add_bullet(doc, "https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/", bold_prefix="Streamlit Web Cockpit: ")
    add_bullet(doc, "https://github.com/deveshikrishna424-coder/iot-fault-diagnosis-p311", bold_prefix="GitHub Code Repository: ")
    add_bullet(doc, "streamlit_app.py with custom dark SCADA theme.", bold_prefix="Streamlit Application: ")
    add_bullet(doc, "app/api/app.py with REST endpoints, WebSockets, and Cloudflare Tunnel.", bold_prefix="FastAPI Backend: ")
    add_bullet(doc, "Curated technical manuals in app/data/knowledge_docs/ indexed via TF-IDF.", bold_prefix="RAG Knowledge Base: ")
    add_bullet(doc, "Gemini, OpenAI, and deterministic Expert Knowledge Synthesizer in app/llm/diagnosis_engine.py.", bold_prefix="LLM Engine: ")
    add_bullet(doc, "15 unit and integration tests passing 100% of test cases.", bold_prefix="Verified Test Suite: ")

    style_heading_2(doc, "23.3 References / Technical Documentation")
    ref_data = [
        ["ISO 10816-3:2009", "Mechanical vibration evaluation of industrial machines (Zones A, B, C, D)."],
        ["OSHA 29 CFR 1910.147", "Mandatory Lockout / Tagout (LOTO) protocols for electrical and mechanical isolation."],
        ["Paho MQTT v2 & OASIS MQTT 5.0", "Lightweight pub/sub protocol and TLS 8883 client connection."],
        ["Scikit-Learn Documentation", "TfidfVectorizer and Cosine Similarity hybrid semantic search implementation."],
        ["Streamlit Community Cloud", "Reactive dashboard framework, session state, and 24/7 cloud hosting."],
        ["Google Generative AI SDK", "Gemini 1.5/2.0 Flash REST diagnostic reasoning and prompt engineering templates."],
        ["SQLite Documentation", "Relational time-series telemetry persistence and local vector chunk storage."]
    ]
    add_styled_table(doc, ["Reference", "Use in Project"], ref_data, col_widths=[2.4, 4.4])

    # Save updated document (v1.1) and update base filename if not locked by Word
    updated_path = Path("SRS_Report_P311_Deveshi_Krishna_v1.1.docx")
    doc.save(updated_path)
    print(f"Successfully generated {updated_path.resolve()}")

    out_path = Path("SRS_Report_P311_Deveshi_Krishna.docx")
    try:
        doc.save(out_path)
        print(f"Successfully updated {out_path.resolve()}")
    except PermissionError:
        print(f"Note: {out_path.name} is currently open in another app; use {updated_path.name}.")

if __name__ == "__main__":
    build_srs_docx()


