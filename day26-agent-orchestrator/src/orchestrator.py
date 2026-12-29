
from src.tools import (
    analyze_requirement,
    generate_test_scenarios,
    validate_architecture
)


class IntegrationOrchestrator:

    def __init__(self, max_iterations=5):

        self.max_iterations = max_iterations
        self.iteration_count = 0

        # Tool registry
        self.tools = {
            "requirement_analysis": analyze_requirement,
            "test_generation": generate_test_scenarios,
            "architecture_validation": validate_architecture
        }

    def execute_tool(self, tool_name, *args):

        if tool_name not in self.tools:
            raise ValueError(f"Unknown tool: {tool_name}")

        return self.tools[tool_name](*args)

    def run(self, requirement):

        results = {
            "requirement": requirement,
            "analysis": None,
            "tests": None,
            "validation": None,
            "execution_log": []
        }

        while self.iteration_count < self.max_iterations:

            self.iteration_count += 1

            print(f"\nIteration {self.iteration_count}")

            # Stop if all required stages are completed
            if results["validation"] and results["validation"]["valid"]:
                print("Stop condition reached.")
                break

            # Stage 1: Requirement analysis
            if results["analysis"] is None:

                results["analysis"] = self.execute_tool(
                    "requirement_analysis",
                    requirement
                )

                results["execution_log"].append(
                    "Requirement analysis completed"
                )

                continue

            # Stage 2: Test generation
            if results["tests"] is None:

                results["tests"] = self.execute_tool(
                    "test_generation",
                    results["analysis"]
                )

                results["execution_log"].append(
                    "Test scenario generation completed"
                )

                continue

            # Stage 3: Validation
            if results["validation"] is None:

                results["validation"] = self.execute_tool(
                    "architecture_validation",
                    results["analysis"],
                    results["tests"]
                )

                results["execution_log"].append(
                    "Architecture validation completed"
                )

                continue

        # Execution safety
        if results["validation"] is None:
            results["status"] = "INCOMPLETE"

        elif results["validation"]["valid"]:
            results["status"] = "SUCCESS"

        else:
            results["status"] = "FAILED"

        results["iterations_used"] = self.iteration_count

        return results
