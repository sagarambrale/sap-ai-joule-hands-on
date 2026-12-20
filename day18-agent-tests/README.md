Our agent must:
1. Understand the request.
2. Select get_invoice_details.
3. Execute the selected tool.
4. Retrieve invoice information.
5. Evaluate the invoice.
6. Return a meaningful response.

Potential failure	                      What should testing verify?
Wrong tool selected	                      Correct tool selection
Correct tool, wrong invoice ID       	  Correct arguments
Tool does not exist	                      Graceful error handling
LLM returns invalid response	          Malformed response handling
API is unavailable	                      Tests should still run
Tool returns unexpected data	          Error handling

Testing concept	// Our implementation
Test fixture	// @pytest.fixture
Mock LLM	    // fake_model()
Dependency replacement	// monkeypatch.setattr()
Test case	    // def test_...()
Assertion	    // assert
Error testing	// Unknown tool / invalid arguments

A particularly important concept: monkeypatch

Our real call_model() function deliberately raises NotImplementedError.

But when pytest executes our tests, monkeypatch temporarily replaces that function with fake_model().

This allows us to control exactly what the LLM returns.

How do we test an AI agent?

We isolate its components, provide deterministic LLM responses, execute controlled tool calls, validate the outputs using assertions, and deliberately test failure scenarios.
