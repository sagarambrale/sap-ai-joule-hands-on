Purpose: This module owns the external API integration.

Later, you can add separate tools for:
- SAP S/4HANA OData API
- SAP BTP destinations
- Invoice validation
- Inventory checks
- Database operations
The agent should not contain all these integration details.
***********************************************************
# Day 12 - Modular Python Agent

## Objective
Build a modular Python Agent using clean architecture
and separation of concerns.

## Architecture

- agent: Core agent execution logic
- tools: External API integrations
- models: Structured request and response models
- tests: Unit testing
- config: Application configuration

## Technologies

- Python
- REST API
- Pytest
- Dependency Injection

## Execution

Install dependencies:

pip install -r requirements.txt

Run agent:

python -m src.agent.main

Run tests:

python -m pytest -q

## Future Enhancements

- SAP S/4HANA OData integration
- SAP BTP integration
- LLM integration
- Agent memory
- Human approval workflow