from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    # Since we are now serving the HTML file at the root, we check for HTML content
    assert "text/html" in response.headers["content-type"]
    assert "24/7 AI Sales Department" in response.text

def test_get_agents():
    response = client.get("/api/agents")
    assert response.status_code == 200
    data = response.json()
    assert "agents" in data
    assert len(data["agents"]) == 8  # Ensure all 8 agents are returned

    # Check if a specific agent role exists
    roles = [agent["role"] for agent in data["agents"]]
    assert "AI Sales Director" in roles
    assert "AI Customer Success Manager (CSM)" in roles

def test_get_dashboard_stats():
    response = client.get("/api/dashboard/stats")
    assert response.status_code == 200
    data = response.json()
    assert "qualified_leads" in data
    assert "revenue" in data
    assert data["qualified_leads"] == 124

def test_ai_chat_leads():
    response = client.post("/api/chat", json={"message": "how many leads?"})
    assert response.status_code == 200
    assert "124 qualified leads" in response.json()["reply"]

def test_ai_chat_revenue():
    response = client.post("/api/chat", json={"message": "what is our revenue?"})
    assert response.status_code == 200
    assert "$150,000" in response.json()["reply"]

def test_ai_chat_general():
    response = client.post("/api/chat", json={"message": "Hello world"})
    assert response.status_code == 200
    assert "Hello world" in response.json()["reply"]
