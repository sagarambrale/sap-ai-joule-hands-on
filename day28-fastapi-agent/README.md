Today's deliverables ---------------------
- Health-check endpoint
- Agent execution endpoint
- Request and response models
- Input validation
- API testing through Swagger UI
------------------------------------------
Python executes your code. FastAPI defines your API. Uvicorn serves that API over HTTP.
FastAPI acts as an API interface and a wrapper around your AI agent's functionality.
FastAPI acts as the communication boundary between your AI application and enterprise systems. FastAPI is a Python framework used to build APIs.

SAP-style API request → FastAPI → Python AI Agent → Agent tools → Structured response

Level 1 – FastAPI validation (Technical validation)
FastAPI checks whether the incoming request is structurally valid.
- Request schema validation
- Mandatory fields
- Data types
- Basic constraints

Level 2 – AI Agent validation (Business validation)
If the request passes FastAPI validation, it reaches the agent.
- Vendor verification
- PO/GR matching
- Duplicate invoice checks
- Risk assessment
- LLM recommendations
- Human approval decision

Concept	        Purpose
Endpoint	    URL through which an application communicates
Pydantic model	Defines request and response data structure
Validation	    Checks whether incoming data is correct

Endpoint	    Method	    Purpose
/health	        GET	        Check whether API is running
/agent/assess	POST	    Send invoice to AI agent
---------------------------------------
Input Invoice
     |
     v
Python Agent
     |
     v
Risk Assessment
     |
     v
Result
-----------------------------------------
       SAP S/4HANA
            | HTTP POST, Invoice JSON
            v
       FastAPI Layer ****
            | Validate Request
            v
       Python AI Agent
            | Risk Assessment
            v
       Business Logic
            |
            v
       JSON Response
            |
            v
       SAP S/4HANA
-----------------------------------------
Run your app. - uvicorn src.main:app --reload
#http://127.0.0.1:8000/agent/status
#http://127.0.0.1:8000/docs?utm_source=chatgpt.com
This command starts your FastAPI application using a web server called Uvicorn

Component	        Meaning
uvicorn	            ASGI web server
src.main	        Python module located at src/main.py
:app	            FastAPI application object inside main.py
--reload	        Automatically restarts the server when source code changes
-----------------------------------------
PowerShell
    |
    v
uvicorn src.main:app --reload
    |
    v
Load src/main.py
    |
    v
Find app = FastAPI()
    |
    v
Start web server
    |
    v
Listen on port 8000
    |
    v
Accept HTTP requests
    |
    +---- GET /health
    |
    +---- POST /agent/assess
----------------------------------------
Command	                        Purpose
python -m src.main	            Execute Python module
uvicorn src.main:app	        Start FastAPI server
uvicorn src.main:app --reload	Start FastAPI server with development auto-reload
----------------------------------------
Responsibility	        FastAPI	                AI Agent
Receive API requests	Yes         	        No
Validate JSON structure	Yes	                    Can perform additional checks
Validate business rules	Basic rules possible	Yes
Call SAP APIs	        Can invoke tools/services	Can orchestrate tools
LLM reasoning	        No, not inherently	    Yes
Return HTTP response	Yes	                    Supplies result
----------------------------------------
