from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# --- 1. Initialize the Model ---
# We use 'gemma3:4b' running locally via Ollama.
# temperature=0 makes the output more deterministic and focused.
llm = ChatOllama(model="gemma3:4b", temperature=0)

# --- 2. Define a Prompt Template ---
# This template separates the instructions from the user input.
# {topic} is a placeholder variable we will fill later.
prompt = ChatPromptTemplate.from_template(
    "You are a helpful technical assistant. Explain the concept of {topic} in one short sentence."
)

# --- 3. Define an Output Parser ---
# The LLM returns a complex Message object. This parser extracts just the text string.
parser = StrOutputParser()

# --- 4. Build the Chain using LCEL ---
# The pipe operator '|' connects the components:
# Input -> Prompt -> LLM -> Parser -> Output
chain = prompt | llm | parser

# --- 5. Run the Chain ---
print("--- Running Basic Chain ---")
topic = "quantum entanglement"
print(f"Topic: {topic}")
response = chain.invoke({"topic": topic})
print(f"Response: {response}")