from backend.llm import GeminiLLM

llm = GeminiLLM()

response = llm.generate(
    "Explain what a Python decorator is in 3 lines."
)

print(response)