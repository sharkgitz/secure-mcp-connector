# Secure MCP Enterprise Connector


An enterprise-grade, secure integration bridge utilizing Anthropic's Model Context Protocol (MCP). Designed to allow Agentic AI systems to query internal corporate databases without exposing Personal Identifiable Information (PII) to public LLM training servers.

🎯 Business & Risk Objective

As AI agents become deeply integrated into enterprise workflows, the risk of OWASP LLM02 (Sensitive Information Disclosure) and LLM06 (Excessive Agency) increases. This project demonstrates a programmatic governance layer that:

Ensures compliance with the UAE Personal Data Protection Law (PDPL) by sanitizing and redacting data before it enters the LLM context window.

Enforces strict API boundaries using the FastMCP SDK over local STDIO transport, ensuring proprietary data never traverses unauthorized network boundaries.

⚙️ Architecture

Framework: Python, FastMCP (Model Context Protocol)

Transport Layer: STDIO (Local, air-gapped integration)

Security Controls: Programmatic PII redaction and Role-Based Access limitations.

🚀 How to Run

Clone the repository and install the required dependencies:
pip install uv
uv pip install mcp

Execute the secure server:
python server.py

Connect your Claude Desktop app or LangGraph orchestrator to the local MCP server. The LLM will now be able to query the query_employee_clearance tool, but will be programmatically blocked from reading actual employee names or restricted HR data.
