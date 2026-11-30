\# OT Sentinel

\### Industrial Network Intelligence \& Threat Detection Platform



\*\*See the traffic. Understand the risk. Protect the operation.\*\*



OT Sentinel is a Python-based Operational Technology (OT) cybersecurity project designed to provide visibility into industrial network environments, analyse network communications, identify suspicious behaviour and support cybersecurity risk assessment.



The project simulates an industrial network environment using synthetic devices and generated traffic. It is being developed as a modular platform combining industrial asset visibility, network traffic analysis, protocol intelligence, threat detection and incident management.



> \*\*Development status:\*\* Phase 1 — Foundation and Industrial Data Simulation. This project is under active development. Features listed in the roadmap represent planned functionality unless explicitly marked as implemented.



\---



\## 1. Project Vision



Industrial environments increasingly depend on interconnected devices, controllers, engineering workstations and network infrastructure. Understanding communication between these systems is important for identifying unusual activity and improving cybersecurity visibility.



OT Sentinel aims to provide a central platform to:



\- Maintain an inventory of industrial network assets.

\- Record and analyse network communication events.

\- Identify industrial communication protocols.

\- Detect potentially suspicious network behaviour.

\- Assess and prioritise cybersecurity risks.

\- Generate security alerts and manage incidents.

\- Present network security information through a dashboard.

\- Support controlled data exports and cloud integration.



\## 2. Core Objectives



1\. \*\*Industrial Asset Visibility\*\* — Maintain an inventory of simulated industrial devices, including IP addresses, MAC addresses, device types and network zones.

2\. \*\*Network Traffic Intelligence\*\* — Import and inspect authorised packet captures and analyse Ethernet, IP, TCP and UDP communication.

3\. \*\*Industrial Protocol Awareness\*\* — Develop protocol classification and inspection capabilities for relevant industrial communication protocols.

4\. \*\*Threat Detection\*\* — Identify suspicious communication patterns and potentially abnormal network behaviour.

5\. \*\*Risk Assessment\*\* — Assign explainable risk levels using detection rules and supporting evidence.

6\. \*\*Incident Management\*\* — Record, investigate and track security incidents.

7\. \*\*Security Visualisation\*\* — Present asset, traffic, alert and risk information through a dashboard.



\## 3. Planned Technology Stack



| Component | Technology |

|---|---|

| Programming language | Python 3.12 |

| Backend API | FastAPI |

| Database | PostgreSQL 16 |

| ORM | SQLAlchemy |

| Database migrations | Alembic |

| Database driver | Psycopg |

| Data simulation | Faker |

| Network packet analysis | Scapy |

| Data analysis | Pandas |

| Machine learning | Scikit-learn |

| Dashboard | Streamlit |

| Containerisation | Docker and Docker Compose |

| Cloud integration | AWS S3 / Boto3 |

| Version control | Git and GitHub |



\## 4. Architecture Overview



The planned architecture separates the platform into logical components:



```text

&#x20;      Synthetic Industrial Environment

&#x20;                     |

&#x20;                     v

&#x20;            Network Data Sources

&#x20;                     |

&#x20;                     v

&#x20;             Traffic Analysis

&#x20;                     |

&#x20;         +-----------+-----------+

&#x20;         |                       |

&#x20;         v                       v

&#x20;   Asset Inventory         Protocol Analysis

&#x20;         |                       |

&#x20;         +-----------+-----------+

&#x20;                     |

&#x20;                     v

&#x20;             Threat Detection

&#x20;                     |

&#x20;                     v

&#x20;              Risk Assessment

&#x20;                     |

&#x20;                     v

&#x20;             Alert Management

&#x20;                     |

&#x20;                     v

&#x20;             Incident Management

&#x20;                     |

&#x20;            +--------+--------+

&#x20;            |                 |

&#x20;            v                 v

&#x20;       REST API          Security Dashboard

&#x20;            |

&#x20;            v

&#x20;      PostgreSQL Database

&#x20;            |

&#x20;            v

&#x20;       AWS S3 Exports

```



\## 5. Development Roadmap



| Phase | Description | Status |

|---|---|---|

| 1 | Foundation and Industrial Data Simulation | In progress |

| 2 | Network Traffic Analysis | Planned |

| 3 | Threat Detection and Risk Assessment | Planned |

| 4 | Backend API and Incident Management | Planned |

| 5 | Security Dashboard and AWS Integration | Planned |

| 6 | Testing, Deployment and Finalisation | Planned |



\### Phase 1 — Foundation and Industrial Data Simulation



The current phase establishes the development environment, database infrastructure and simulated industrial environment.



Work completed:



\- Development environment verified.

\- Project directory and package structure created.

\- Python 3.12 virtual environment configured.

\- Core dependencies installed.

\- Docker Compose configured.

\- Dedicated PostgreSQL 16 container deployed.

\- Database connectivity and container health verified.

\- Initial SQLAlchemy asset and network event models prepared for validation.



Remaining Phase 1 work includes database migrations, synthetic asset records, network simulation, generated events and validation.



\## 6. Project Structure



```text

OT\_Sentinel/

│

├── app/

│   ├── config/

│   ├── database/

│   ├── models/

│   ├── simulator/

│   ├── network/

│   └── utils/

│

├── tests/

├── scripts/

│

├── data/

│   ├── generated/

│   └── samples/

│

├── docs/

├── logs/

├── backups/

│

├── alembic/                 # Database migrations (planned)

├── .env.example

├── .gitignore

├── docker-compose.yml

├── requirements.txt

├── requirements-lock.txt

└── README.md

```



\## 7. Local Development Setup



\### Prerequisites



\- Windows 10/11 or a compatible development environment.

\- Python 3.12.

\- Docker Desktop.

\- Git.

\- Visual Studio Code (recommended).



\### Clone the repository



```cmd

git clone https://github.com/YOUR-GITHUB-USERNAME/ot-sentinel.git

cd ot-sentinel

```



\### Create and activate the virtual environment



```cmd

py -3.12 -m venv .venv

.venv\\Scripts\\activate

```



\### Install dependencies



```cmd

python -m pip install --upgrade pip

python -m pip install -r requirements.txt

```



\### Configure environment variables



Create a local `.env` file using `.env.example` as a template. Configure a strong local development database password.



Never commit `.env` or publish database credentials.



\### Start PostgreSQL



```cmd

docker compose up -d db

```



\### Verify the database container



```cmd

docker compose ps

```



The database should report a healthy status before application database operations are performed.



> Follow the project's phase-specific instructions for migrations and application startup. The full application is not yet complete.



\## 8. Security and Safe Testing Scope



OT Sentinel is developed for controlled, authorised cybersecurity research and demonstration.



\- Uses synthetic industrial devices and generated network traffic.

\- Uses authorised test captures for packet analysis.

\- Does not connect to BMW production systems or operational industrial networks.

\- Does not scan, monitor or interact with unauthorised infrastructure.

\- Does not use real production credentials or confidential operational data.

\- Detection thresholds and risk scores are intended for demonstration and research, not as certified industrial safety controls.



All testing should take place in an isolated development environment.



\## 9. Testing Strategy



The project will use automated and manual validation, including:



\- Database connectivity and schema tests.

\- Asset inventory validation.

\- Synthetic network event generation tests.

\- Packet parsing and protocol classification tests.

\- Threat detection rule tests.

\- Risk scoring validation.

\- API and incident workflow tests.

\- Dashboard and reporting tests.



\## 10. Documentation



The repository includes the project documentation and will progressively include:



\- Database design and data dictionary.

\- System architecture.

\- Network analysis methodology.

\- Detection and risk assessment methodology.

\- API documentation.

\- Installation and deployment instructions.

\- Testing evidence and demonstration guides.



\## 11. Future Enhancements



Potential future improvements include:



\- More detailed industrial protocol inspection.

\- Explainable anomaly detection.

\- Device communication baselines.

\- Network segmentation visibility.

\- Historical threat intelligence.

\- Automated security reporting.

\- AWS-based report and evidence storage.



\## 12. Project Status



OT Sentinel is an evolving engineering portfolio project. Its architecture and functionality are being developed incrementally, with each phase requiring implementation, execution and verification before the next phase begins.



\*\*Current milestone:\*\* Phase 1 — Database schema implementation.



\---



\## Author



\*\*Neo Nkidi\*\*



Software Engineering | Industrial Systems | Cybersecurity | Data Science



GitHub: \[NeoKnkidi7](https://github.com/NeoKnkidi7)



Portfolio: \[neoknidi7.github.io](https://neoknidi7.github.io)



\---



\*OT Sentinel — See the traffic. Understand the risk. Protect the operation.\*

