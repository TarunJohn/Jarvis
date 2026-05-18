<div align="center">

```
      ██╗ █████╗ ██████╗ ██╗   ██╗██╗███████╗
      ██║██╔══██╗██╔══██╗██║   ██║██║██╔════╝
      ██║███████║██████╔╝██║   ██║██║███████╗
 ██   ██║██╔══██║██╔══██╗╚██╗ ██╔╝██║╚════██║
 ╚█████╔╝██║  ██║██║  ██║ ╚████╔╝ ██║███████║
  ╚════╝ ╚═╝  ╚═╝╚═╝  ╚═╝  ╚═══╝  ╚═╝╚══════╝
```

### **A locally hosted AI interface to a personal finance microservice toolset.**

*Privacy first. Your financial data stays home.*

<br/>

![Status](https://img.shields.io/badge/status-active-success?style=flat-square)
![Lab Type](https://img.shields.io/badge/lab-personal_finance-8b5cf6?style=flat-square)
![AI](https://img.shields.io/badge/AI-Ollama-ef4444?style=flat-square)
![Stack](https://img.shields.io/badge/Stack-N8N_•_Postgres-1f2937?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)

<br/>

**[▶ README Preview](./jarvis-readme-preview.html)** • **[📘 Architecture](#architecture--security)** • **[🧩 Workflows](#workflows-overview)** • **[🚀 Quickstart](#quickstart)**

</div>

---

## Jarvis Personal Finance System

Jarvis is a locally hosted AI interface to a personal finance microservice toolset. The goal of this lab was to explore the capabilities of a local AI model in regards to privacy by leveraging my own personal financial data to have the model interface with. Generally, cloud-based AI models have been criticized due to privacy concerns specifically regarding data that is fed into the model in sensitive contexts. In pursuit of implementing AI capabilities into my own arsenal of cybersecurity tools, I wanted to see what was possible on my own hardware, with my own data, and with open-source AI models.


## Architecture & Security

**Security First (Local-First Design)**
The core principle behind this project is absolute data privacy. All components, including the N8N instance, PostgreSQL database, and lightweight AI models (via Ollama), are hosted entirely locally. 
This architecture ensures that sensitive financial data and API keys (such as those used for Plaid) never leave your personal network, eliminating the risks associated with third-party cloud processing.

## Bot Integration
Jarvis is built to be accessible on the go. Through its webhook-driven N8N workflows, it easily interfaces with messaging platforms:
- **Telegram**: Interact with your finance AI via a dedicated private bot.
- **iMessage**: Run commands through iMessage via an intermediate automation running on a local iMac.

## Workflows Overview

### Core Workflows
These are the foundational workflows that manage database interactions, sync with financial institutions (Plaid), and compute primary financial metrics:
- **Core_Get_Net_Worth**: Calculates your total net worth by intelligently grouping assets vs. liabilities from the local database.
- **Core_Get_Account_State**: Retrieves the current balances and statuses of all synced accounts.
- **Core_Get_Active_Subsriptions**: Scans recurring transactions to list all active subscriptions.
- **Core_Income_Average**: Computes the rolling average of your income over recent months.
- **Core_Interest_Accrual_Estimator**: Estimates the interest accruing on your debt and investments over time.
- **Core_Upcoming_Bills_Predictor**: Analyzes past transaction patterns to predict impending bills.
- **Core_Credit_Utilization**: Calculates the ratio of your credit card balances to your total limits.

### Agent Workflows
These are the AI-driven conversational workflows designed to respond to specific user queries and provide actionable financial advice:
- **Agent_Affordability_Checker**: Assesses whether you can afford a specific purchase without compromising your financial goals.
- **Agent_Debt_Accelerator**: Provides a strategy to pay down existing debt faster using your current financial state.
- **Agent_Safe_To_Spend**: Calculates a "safe to spend" amount for the remainder of the month or week.
- **Agent_Vibe_Check**: A conversational check-in on your overall financial health and spending patterns.

## Screenshots

### Main N8N Workflow
![Main Workflow](images/main-workflow.png)
This is an image of the main microservice architecture. The main driver is the AI Agent node within n8n which is able to present the microservices as tools for the local LLM to use as needed. The AI Agent node is equipped with a system message which details the tools available to it as well as the expected input and output of each tool. The goal was to keep the needed logic for each microservice to be simple to interface with and to return a simple and standardized response.

### Core Microservice Example
![Core Microservice](images/sub-workflow-example.png)
This is an example of the a core sub-workflow structure. It is noticabley very simple in logic and is intentionally designed to compensate for most small model inconsistencies and hallucinations when it comes to generating queries and then processing the raw data returned. Additionally, every microservice is intended to be simple as a means to allow modularity and reusability of the service even within other services. The outputted data is meant to provide both simplified raw data as well as AI parsable data for the main LLM to work with. Sometimes these can both be true at the same time.

### Agent Microservice Example
![Agent Microservice](images/agent-level-sub-workflow.png)
This is an example of the agent microservice structure. These are generally simple examples of an Agent level microservice but, the idea of this level of subworkflow, which we can see in the image is to utilize the logic of the core microservices to offer more complex services to the AI Agent. For example, we can see the Agent is able to utilize the core microservice for getting the user's current accounts, interest accrual estimates, and upcoming bills to determine whether or not the user is able to afford a specific purchase.

### Financial Data Population
![Financial Data Population](images/financial-database-population.png)
This is an image of the financial data population microservice structure. It is a simple example of a core microservice that is used to populate the database with financial data from Plaid. It notably operates on a fixed schedule which can be changed by modifying the cron expression in the workflow. The service is also triggered by certain microservices in case the service needs strictly up to date information from Plaid.

## Quickstart

### Prerequisites
- Docker & Docker Compose
- Plaid Developer Account (for API keys)
- Node.js (for the quickstart frontend, if testing)

### Setup

1. **Clone the repository.**
2. **Configure Environment Variables:**
   Rename `.env-example` to `.env` in the root directory and fill in your secure credentials:
   ```bash
   cp .env-example .env
   # Edit .env with your Plaid keys and Postgres credentials
   ```
3. **Start the Microservices:**
   Use Docker Compose to spin up the PostgreSQL database and N8N workflow engine.
   ```bash
   docker-compose up -d
   ```
4. **Import Workflows:**
   Navigate to the N8N instance at `http://localhost:5678` and import the JSON files from `n8n-workflows/Jarvis_Workflows/`.
5. **Tiny Quickstart (Optional):**
   If you wish to test Plaid Link easily, navigate to `tiny-quickstart/`, set up the `.env` file there, and run the React frontend.
   ```bash
   cd tiny-quickstart
   cp .env-example .env
   npm install
   npm run start
   ```

## Model Performance
This final version of the project works incredibly well even with extremely limited open-source models. The models I tested and used were:
- `qwen2.5:14b`
- `mistral-nemo:latest`
- `mistral-small3.1:24b`
- `qwen3.6:27b-q4_K_M`
- `gemma2:27b`
- `llama3.1:latest`
- `gemma3n:e2b`

The only restriction in speed which I ran into was my configuration for Ollama to hibernate after inactivity which caused a delay on the first interaction. This can be disabled.


## Conclusions

This exploration into local LLMs has taught me a lot about the capabilities of lightweight models. There was a time during the beginning of this project where I thought that the lightweight models would not be able to provide the necessary capabilities to run the project but, through rigorous testing and experimentation with context windows, I noticed that what I needed the models to do didn't necessarily require the weight of the computations to rest on the models themselves. With smaller context windows, it became clear to me that instead of treating the LLM as a monolithic hyperfast query engine, I should be treating it as an incredibly efficient button presser and simple data aggregator/analyzer. Additionally, I cannot understate how beneficial an architecture like this is for privacy. As cloud-based AI has become more widely used, there is a concern about the ever-growing list of unknown vulnerabilities and new attacks that target unequipped AI users. While many cloud-based AI providers have taken significant steps in ensuring the privacy of their users, I find it comforting knowing that with some work, local models can also provide a great benefit in smaller use cases.

## Disclaimer
This project is intended for personal use and educational purposes. Always verify AI-generated financial advice against your actual financial records.
