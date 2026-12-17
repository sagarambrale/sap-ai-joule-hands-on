from src.models.task import AgentRequest, AgentResponse
from src.tools.jsonplaceholder import fetch_posts


class PythonAgent:

    def __init__(self, post_fetcher=fetch_posts):
        self.post_fetcher = post_fetcher

    def run(self, request: AgentRequest) -> AgentResponse:

        print(f"Agent received task: {request.task}")

        try:
            posts = self.post_fetcher(limit=3)

            return AgentResponse(
                success=True,
                message=f"Successfully retrieved {len(posts)} posts.",
                records_processed=len(posts)
            )

        except Exception as error:

            return AgentResponse(
                success=False,
                message=f"Agent execution failed: {error}",
                records_processed=0
            )