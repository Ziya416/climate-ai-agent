# Technical Stack
This project was built using the following technologies:
* *Framework*: Google Agent Development Kit (ADK)
* *LLM*: Gemini 2.5 Flash
* *Interface*: Streamlit (custom frontend for improved observability)
* *Environment*: Google Cloud Shell
* *Orchestration Pattern*: AsyncIO Multi-Agent Pipeline

# Architecture
The system utilizes a central `climate_orchestrator` to manage four specialized sub-agents:
1. *Retriever*: Performs real-time web data aggregation.
2. *Verifier*: Sanitizes data and ensures factual accuracy.
3. *Analyzer*: Conducts environmental impact assessments.
4. *Advisor*: Formulates practical sustainability recommendations.
