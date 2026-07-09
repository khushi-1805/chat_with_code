from backend.prompts import PromptBuilder

prompt = PromptBuilder.build_prompt(
    question="How does CharacterTextSplitter split text?",
    chunks=[chunk1, chunk2]
)

print(prompt)