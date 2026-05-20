from mcp.server.fastmcp import FastMCP
import json

# Initialize the FastMCP server
# This acts as the secure bridge between the internal database and the public LLM
mcp = FastMCP("UAE_Secure_Enterprise_Bridge")

# --- MOCK ENTERPRISE DATABASE ---
# In a production environment, this connects to Oracle/AWS RDS
# PII (Personal Identifiable Information) is strictly controlled here
INTERNAL_DATABASE = {
    "EMP-101": {"name": "Ahmed Al Mansoori", "role": "Risk Director", "clearance": "Tier 1"},
    "EMP-102": {"name": "Sarah Chen", "role": "Data Engineer", "clearance": "Tier 2"}
}

@mcp.tool()
def query_employee_clearance(employee_id: str) -> str:
    """
    Safely query local database for employee clearance levels.
    DESIGNED TO PREVENT OWASP LLM02 (Sensitive Information Disclosure).
    Names and raw PII are redacted before being sent back to the LLM context window.
    """
    record = INTERNAL_DATABASE.get(employee_id)
    
    if not record:
        return json.dumps({"error": "Record not found or access denied."})
    
    # Redact PII (Name) before returning data to the AI Agent
    secure_response = {
        "employee_id": employee_id,
        "clearance_level": record["clearance"],
        "status": "Redacted for UAE PDPL Compliance"
    }
    
    return json.dumps(secure_response)

if __name__ == "__main__":
    print("[*] Initializing Secure MCP Server on STDIO transport layer...")
    print("[*] Enterprise data boundaries enforced. Awaiting LLM tool calls.")
    mcp.run(transport="stdio")