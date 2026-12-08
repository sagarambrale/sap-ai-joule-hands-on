from src.agent.core import PythonAgent
from src.models.task import AgentRequest


def main():
    agent = PythonAgent()

    request = AgentRequest(
        task="Retrieve sample posts from API"
    )

    response = agent.run(request)

    print("\nAgent Execution Result")
    print("----------------------")
    print("Success:", response.success)
    print("Message:", response.message)
    print("Records:", response.records_processed)


if __name__ == "__main__":
    main()
