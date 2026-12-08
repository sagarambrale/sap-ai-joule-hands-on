from src.agent.core import PythonAgent
from src.models.task import AgentRequest


def test_agent_success():

    def mock_fetcher(limit=3):
        return [{"id": 1}, {"id": 2}]

    agent = PythonAgent(post_fetcher=mock_fetcher)
    request = AgentRequest(task="Test agent")

    response = agent.run(request)

    assert response.success is True
    assert response.records_processed == 2


def test_agent_failure():

    def failing_fetcher(limit=3):
        raise Exception("API unavailable")

    agent = PythonAgent(post_fetcher=failing_fetcher)
    request = AgentRequest(task="Test failure")

    response = agent.run(request)

    assert response.success is False
    assert response.records_processed == 0
