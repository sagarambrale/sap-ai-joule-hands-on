The Agent LLM-Tool/API workflow:
1. User sends a request.
2. Application provides the LLM with available tool definitions.
3. LLM identifies the appropriate tool.
4. LLM generates a structured tool call with arguments.
5. Application validates the request.
6. Tool executor invokes the Python function.
7. Result is returned to the LLM.
8. LLM generates the final response.

Q1. How does an LLM use tools?

Expected answer: The application provides tool descriptions and schemas to the LLM. The LLM selects a tool and generates structured arguments. The application validates and executes the requested function, then returns its result to the LLM.

Q2. What is the difference between a tool registry and an allowlist?

Expected answer: A registry maintains available tools, whereas an allowlist defines which tools are permitted for exposure or execution.

Q3. What is the difference between tool suggestion and tool execution?

Expected answer: Tool suggestion is an LLM-generated request. Tool execution is the actual invocation of the function by the application.

Q4. How do you handle unknown tools?

Expected answer: Check the requested tool against the permitted registry before execution. Reject unknown or unauthorized tools and return a structured error.

Q5. Why is schema validation important?

Expected answer: It ensures the tool receives the expected arguments and data types, reducing malformed requests and execution failures.

Q6. How would you expose SAP S/4HANA APIs as agent tools?

Expected answer: Define tools with appropriate schemas, expose them through an MCP server or agent integration layer, authenticate requests using OAuth-based security, invoke authorized S/4HANA APIs and return structured results.

