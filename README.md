# AI-Driven MES for Steel Mills

![License](https://img.shields.io/badge/License-MIT-blue.svg)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)
![Industry 4.0](https://img.shields.io/badge/Domain-Industry_4.0-darkgray.svg)

## 📖 Overview
The **AI-Driven Manufacturing Execution System (MES)** bridges real-world factory floor operations with cutting-edge artificial intelligence. Specifically tailored for heavy manufacturing environments like steel mills, this system ingests MQTT sensor arrays and utilizes Genetic Algorithms for dynamic, highly optimized production scheduling and quality assurance.

## ✨ Key Features
- **Genetic Algorithm Schedulers:** Evolves populations of potential machine schedules to minimize total tardiness, makespan, and machine idle times.
- **MQTT IoT Simulator:** Simulates real-world industrial environments (temperature, RPM, pressure variations) spanning thousands of topics.
- **QA Tolerance Alerts:** Monitors product specifications in real-time and escalates alerts for statistical quality divergence (Cpk degradation).
- **Predictive Maintenance:** Correlates sensor vibrations and heat signatures to halt production machines before catastrophic breakdown.

## 🏗 System Architecture
```mermaid
graph TD
    A[IoT Sensors] -->|MQTT| B[Message Broker Mosquitto]
    B --> C[FastAPI Backend]
    C --> D[Quality Inspector Module]
    C --> E[Genetic Planning Engine]
    D & E --> F[Factory Floor Dashboard]
```

## 📂 Repository Structure
- `ai_engine/`: Python implementations of the Genetic Algorithms, quality alert thresholds, and MQTT simulator scripts.
- `backend/`: FastAPI routers exposing the planning solutions and sensor states.
- `infra/`: Dockerfile and Kubernetes deployment manifests encompassing the Mosquitto dependencies.

## 🚀 Getting Started

### Local Development
1. Clone the repository and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the AI MES orchestrator:
   ```bash
   uvicorn backend.main:app --host 0.0.0.0 --port 8000
   ```
3. Visit `http://localhost:8000/docs` to start the MQTT simulators and trigger the genetic scheduler.

## 🛠 Known Issues
- Improve Genetic Algorithm scheduling to handle real-time disruptions.
- Expand MQTT anomalies simulator with more diverse fault patterns.

## 🤝 Contributing
Contributions addressing performance improvements to the Genetic Algorithm fitness function are encouraged.

## ?? Future Roadmap & Enhancements
- **Supply Chain Weather Ingress**
- **Replace the Genetic Algorithm's static selection mechanism with a specialized Reinforcement Learning agent (PPO)**
