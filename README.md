# 👋 Welcome to the AI-Powered SOC Automation: Wazuh, n8n, TheHive & MISP Labs!

This is the companion code for the Udemy course **[AI-Powered SOC Automation: Wazuh, n8n, TheHive & MISP](https://www.udemy.com/course/ai-powered-soc-automation-wazuh-n8n-thehive-misp-/)** by Bayt Al Hikmah. Over 100 hands-on labs you'll build a complete security operations platform for a pension fund, from the first alert to the closed case, one small step at a time. 🛠️

Every lab has its own snapshot, so if you ever get stuck or just want to peek ahead, the finished code for that lab is one click away. 🙂

Created by **[Abdul Rehman](https://github.com/abdul4rehman215)**, course architect, co-founder and CTO.

## 🧰 What you'll use

Docker Compose, Wazuh 4.14, n8n 3.6, TheHive 6, Cortex 4.2, MISP 3.0, a local AI model with Ollama, Python 3.14 with uv, Sigma, MITRE ATT&CK, Open Policy Agent, Caddy, Prometheus and Uptime Kuma. Everything runs on your own computer: Windows (WSL 2), macOS or Linux.

## 🚀 How to use the snapshots

- **Just want to look?** Click any lab below. It opens the code as it is at the end of that lab.
- **Want to start a lab from the previous one?** Clone the repository and jump to that lab's snapshot (the tags run from `lab-01` to `lab-100`). For example, to start Lab 13 from the end of Lab 12:

```bash
git clone https://github.com/baytalhikmah2026/ai-soc-automation-labs.git
cd ai-soc-automation-labs
git checkout lab-12
```

## 🗂️ What's in the folders

| Folder | What lives there |
|---|---|
| `ai/` | The AI's policy, prompts, samples and exam |
| `compose/` | How each service starts |
| `cortex/` | The instruments that look things up, and the ones that act |
| `cti/` | What we share with partners, and with whom |
| `data/` | Made-up alerts to practise with |
| `detections/` | The rules that notice something |
| `dlq/` | Alerts that got stuck (dead letters) |
| `docs/` | Decisions, runbooks and policies |
| `endpoint/` | The computer that is being watched |
| `evidence/` | Fingerprints of our reports |
| `offline/` | What we need without the internet: the list. The archives stay on this computer |
| `playbooks/` | What we do when something happens, step by step |
| `policies/` | Who may do what, and what nobody may do alone |
| `reports/` | Incident reports and the scoreboard |
| `schemas/` | The forms our data must fit |
| `tests/` | What has to stay true |
| `thehive/` | The forms and templates of our cases |
| `tools/` | Small helper programs |
| `workflows/` | The paths an alert takes through n8n |

## 📄 Cheat sheets, one per module

**[Your journey map](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/index.html)**: all modules on one page, and the question each one answers. 🗺️

One picture you can walk around in 3D, with every command, the key words, common errors and interview questions. Open the interactive page, or print the PDF and pin it above your desk. 📌

| Module | Interactive page | PDF |
|---|---|---|
| Module 1: Foundations, Local Environment, and Initial Success | [Open](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-01.html) | [PDF](cheatsheets/Module%201%20Cheat%20Sheet.pdf) |
| Module 2: Wazuh Telemetry and Detection Engineering | [Open](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-02.html) | [PDF](cheatsheets/Module%202%20Cheat%20Sheet.pdf) |
| Module 3: n8n SOAR-Style Orchestration and Alert Contracts | [Open](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-03.html) | [PDF](cheatsheets/Module%203%20Cheat%20Sheet.pdf) |
| Module 4: TheHive Case Management and Analyst Workflow | [Open](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-04.html) | [PDF](cheatsheets/Module%204%20Cheat%20Sheet.pdf) |
| Module 5: Cortex Enrichment and Safe Response Design | [Open](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-05.html) | [PDF](cheatsheets/Module%205%20Cheat%20Sheet.pdf) |
| Module 6: MISP Threat Intelligence and CTI Governance | [Open](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-06.html) | [PDF](cheatsheets/Module%206%20Cheat%20Sheet.pdf) |
| Module 7: AI-Assisted SOC Triage with Guardrails | [Open](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-07.html) | [PDF](cheatsheets/Module%207%20Cheat%20Sheet.pdf) |
| Module 8: Detection-as-Code, Playbook-as-Code, and Secure Engineering | [Open](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-08.html) | [PDF](cheatsheets/Module%208%20Cheat%20Sheet.pdf) |
| Module 9: Security Hardening, Governance, Reliability, and Observability | [Open](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-09.html) | [PDF](cheatsheets/Module%209%20Cheat%20Sheet.pdf) |
| Module 10: Sovereign Deployment, Decentralized Research, Review Board & Capstone | [Open](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-10.html) | [PDF](cheatsheets/Module%2010%20Cheat%20Sheet.pdf) |

## Module 1: Foundations, Local Environment, and Initial Success

- [Lab 1: Build the SOC Automation Workspace Baseline](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-01)
- [Lab 2: Install the Core SOC CLI Toolkit](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-02)
- [Lab 3: Install Docker Engine and Compose](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-03)
- [Lab 4: Create the Shared SOC Docker Network](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-04)
- [Lab 5: Create the Configuration and Secrets Skeleton](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-05)
- [Lab 6: Create Architecture Decision Records](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-06)
- [Lab 7: Define the SOC Alert Data Contract](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-07)
- [Lab 8: Build a Synthetic Alert Generator](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-08)
- [Lab 9: Validate Alerts Before Automation](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-09)
- [Lab 10: Initial Success Milestone: Synthetic Alert to Case Stub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-10)

## Module 2: Wazuh Telemetry and Detection Engineering

- [Lab 11: Deploy the Wazuh Single-Node Lab Stack](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-11)
- [Lab 12: Enroll a Linux Wazuh Agent](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-12)
- [Lab 13: Generate and Investigate a Failed Login Alert](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-13)
- [Lab 14: Enable File Integrity Monitoring](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-14)
- [Lab 15: Add Linux Audit and Privileged Command Telemetry](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-15)
- [Lab 16: Create a Custom Wazuh Rule](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-16)
- [Lab 17: Test Rules with Wazuh Logtest](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-17)
- [Lab 18: Map Wazuh Detections to MITRE ATT&CK](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-18)
- [Lab 19: Convert a Sigma Rule into Wazuh Logic](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-19)
- [Lab 20: Wazuh Detection Quality Milestone](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-20)

## Module 3: n8n SOAR-Style Orchestration and Alert Contracts

- [Lab 21: Deploy n8n with Persistent Storage](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-21)
- [Lab 22: Build the First Manual Workflow](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-22)
- [Lab 23: Create the Wazuh Alert Webhook Receiver](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-23)
- [Lab 24: Normalize Alert Payloads](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-24)
- [Lab 25: Add JSON Schema Validation in n8n](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-25)
- [Lab 26: Add Severity Routing and Analyst Notification Drafts](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-26)
- [Lab 27: Implement Deduplication Keys](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-27)
- [Lab 28: Add Retry and Backoff for Downstream Calls](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-28)
- [Lab 29: Create a Dead-Letter Queue Pattern](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-29)
- [Lab 30: n8n Orchestration Milestone](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-30)

## Module 4: TheHive Case Management and Analyst Workflow

- [Lab 31: Deploy TheHive Lab Service](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-31)
- [Lab 32: Create Organization, Roles, and Analyst Accounts](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-32)
- [Lab 33: Create a Professional Case Template](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-33)
- [Lab 34: Add Custom Fields for Governance](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-34)
- [Lab 35: Create a Manual Case from Wazuh Evidence](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-35)
- [Lab 36: Create TheHive API Credentials for Automation](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-36)
- [Lab 37: Create a Case from n8n via API](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-37)
- [Lab 38: Add Observables and Tasks Automatically](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-38)
- [Lab 39: Update Existing Cases Using Deduplication](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-39)
- [Lab 40: TheHive Analyst Workflow Milestone](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-40)

## Module 5: Cortex Enrichment and Safe Response Design

- [Lab 41: Deploy Cortex Lab Service](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-41)
- [Lab 42: Connect TheHive to Cortex](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-42)
- [Lab 43: Run a Safe IP Reputation Analyzer](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-43)
- [Lab 44: Run a Hash or Domain Analyzer](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-44)
- [Lab 45: Build a Custom Cortex Analyzer Skeleton](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-45)
- [Lab 46: Add Analyzer Scoring and Confidence Notes](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-46)
- [Lab 47: Attach Cortex Results to TheHive Case Decisions](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-47)
- [Lab 48: Design a Safe Responder](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-48)
- [Lab 49: Implement Lab-Only Blocklist Responder Simulation](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-49)
- [Lab 50: Cortex Enrichment and Response Milestone](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-50)

## Module 6: MISP Threat Intelligence and CTI Governance

- [Lab 51: Deploy a Local MISP Instance](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-51)
- [Lab 52: Create MISP Organization and Sharing Group](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-52)
- [Lab 53: Create a Malware IOC Event](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-53)
- [Lab 54: Apply TLP, PAP, and Taxonomies](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-54)
- [Lab 55: Add Galaxy Context](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-55)
- [Lab 56: Configure Indicator Confidence and Decay Policy](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-56)
- [Lab 57: Query MISP from n8n](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-57)
- [Lab 58: Promote TheHive Observables to MISP Candidates](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-58)
- [Lab 59: Generate a Wazuh Watchlist from Approved MISP IOCs](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-59)
- [Lab 60: MISP CTI Operations Milestone](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-60)

## Module 7: AI-Assisted SOC Triage with Guardrails

- [Lab 61: Define the AI Boundary Policy](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-61)
- [Lab 62: Stand Up a Local or Controlled AI Endpoint](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-62)
- [Lab 63: Build Prompt Redaction](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-63)
- [Lab 64: Create a Structured Triage Prompt Template](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-64)
- [Lab 65: Require Structured JSON AI Output](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-65)
- [Lab 66: Add Prompt-Injection Filtering](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-66)
- [Lab 67: Retrieve Approved Runbook Context](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-67)
- [Lab 68: Add Human Review Gate for AI Drafts](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-68)
- [Lab 69: Log AI Use for Audit](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-69)
- [Lab 70: AI Guardrails Milestone](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-70)

## Module 8: Detection-as-Code, Playbook-as-Code, and Secure Engineering

- [Lab 71: Organize the Engineering Repository](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-71)
- [Lab 72: Add Pre-Commit Checks](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-72)
- [Lab 73: Add Schema Test Cases](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-73)
- [Lab 74: Add Detection Test Data](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-74)
- [Lab 75: Create a Detection Review Checklist](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-75)
- [Lab 76: Export and Version n8n Workflows](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-76)
- [Lab 77: Write a CACAO-Style Playbook](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-77)
- [Lab 78: Document Internal API Contracts with OpenAPI](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-78)
- [Lab 79: Generate a Software Bill of Materials and Secret Scan Report](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-79)
- [Lab 80: Secure Engineering Milestone](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-80)

## Module 9: Security Hardening, Governance, Reliability, and Observability

- [Lab 81: Create an RBAC Matrix](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-81)
- [Lab 82: Build a Secrets Inventory and Rotation Plan](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-82)
- [Lab 83: Add TLS Reverse Proxy Design](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-83)
- [Lab 84: Implement Local TLS for One Service](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-84)
- [Lab 85: Add OPA/Rego Policy Gate for Risky Actions](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-85)
- [Lab 86: Create Workflow Health Checks](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-86)
- [Lab 87: Add Workflow Metrics](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-87)
- [Lab 88: Build Logs and Evidence Retention Policy](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-88)
- [Lab 89: Test Backup and Restore](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-89)
- [Lab 90: Operations and Governance Milestone](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-90)

## Module 10: Sovereign Deployment, Decentralized Research, Review Board & Capstone

- [Lab 91: Create the Licensing and Version Matrix](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-91)
- [Lab 92: Design a Sovereign Data Flow](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-92)
- [Lab 93: Build an Offline Deployment Manifest](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-93)
- [Lab 94: Create Restricted Egress Policy](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-94)
- [Lab 95: Build Decentralized Research Intake](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-95)
- [Lab 96: Create Privacy-Preserving CTI Sharing Procedure](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-96)
- [Lab 97: Assemble the Compliance Evidence Pack](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-97)
- [Lab 98: Full Incident Simulation](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-98)
- [Lab 99: Architecture Review Board](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-99)
- [Lab 100: Final Capstone: Sovereign AI-Powered SOC Automation Platform](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-100)

## 🎓 The full course

The videos and the full step-by-step guide for every lab are in the Udemy course [AI-Powered SOC Automation: Wazuh, n8n, TheHive & MISP](https://www.udemy.com/course/ai-powered-soc-automation-wazuh-n8n-thehive-misp-/) by Bayt Al Hikmah.

---

Stuck on a lab? Ask in the course Q&A, we read every question. 💬 Enjoy the build! 🎉
