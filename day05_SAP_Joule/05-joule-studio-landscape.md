# H05 – Joule Studio Landscape

## Agent
Inventory Risk Agent

## Objective
Identify materials at risk of stockout within 7 days.

## Lifecycle
1. Intent
2. Requirements
3. Solution Design
4. Build
5. Test
6. Deploy
7. Monitor

## Capabilities
- get_stock
- get_demand
- get_supplier_lead_time

## Guardrails
- Read-only
- Authorization validation
- No stock modifications
- No purchase order creation
- Missing data handling

## Test Scenarios
- Normal stock
- Low stock
- Zero stock
- Missing data
- Unauthorized plant

## Deployment
Development -> Testing -> Publication -> Monitoring

## Key Learning
Agent = reasoning and orchestration
Skill/capability = reusable functionality
Workflow = defined sequence of activities