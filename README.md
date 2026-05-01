# Community Health Companion (CHC) – Multi-Agent System

## Overview

The Community Health Companion (CHC) is a multi-agent AI system designed to simulate a structured medical assistance pipeline. It uses collaborative agents to process user symptoms, analyze possible conditions, retrieve medical information, and generate a triage-based recommendation. The system is built for educational and exploratory purposes and demonstrates how multi-agent frameworks can be applied in healthcare-inspired decision support systems.

---

## System Architecture

The system follows a modular multi-agent architecture where each agent has a specialized role:

### 1. Symptom Intake Agent
- Collects and normalizes user-reported symptoms
- Converts natural language input into structured symptom representations

### 2. Condition Matching Agent
- Matches symptoms against known medical condition patterns
- Produces a ranked list of possible conditions

### 3. Medical Information Retrieval Agent
- Retrieves relevant information about predicted conditions
- Provides structured summaries of symptoms, causes, and general advice

### 4. Triage Decision Agent
- Evaluates severity based on symptoms and condition likelihood
- Classifies cases into urgency levels (low, moderate, high)

### 5. Critic/Evaluation Agent
- Evaluates outputs from other agents
- Scores responses based on:
  - Medical relevance
  - Completeness
  - Logical consistency
- Helps improve overall system output quality

### 6. Translation Agent (Urdu Support)
- Translates system outputs into Urdu for accessibility
- Ensures clarity for non-English speakers

---

## Technology Stack

- Python
- AutoGen (multi-agent orchestration framework)
- OpenRouter API
- Mistral 7B Instruct model
- dotenv for environment variable management
- Logging utilities for agent interaction tracking

---

## Model Configuration

The system uses the following LLM setup:

- Model: `mistralai/mistral-7b-instruct`
- Provider: OpenRouter
- Access Method: API-based inference
- Configuration: Managed through AutoGen `llm_config`

---

## Key Features

- Multi-agent collaboration for structured reasoning
- Modular agent-based pipeline design
- Medical symptom interpretation and triage estimation
- Critic-based evaluation for improving response quality
- Urdu translation support for accessibility
- Extensible architecture for adding new agents or tools

