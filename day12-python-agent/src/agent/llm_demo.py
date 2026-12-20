from src.agent.model_call import call_model


def main():

    prompt = """
    You are an SAP AI Enterprise Architect.

    Explain how an AI agent can automate
    SAP invoice processing.
    """

    print("Connecting to LLM...")

    response = call_model(prompt)

    print("\nLLM Response:")
    print(response)


if __name__ == "__main__":
    main()