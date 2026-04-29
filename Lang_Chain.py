from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. Model
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

# 2. Prompt (chat style)
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a research assistant."),
        ("user", "Summarize the following text in 10 bullet points:\n\n{text}"),
    ]
)

# 3. Chain (Runnable)
chain = prompt | llm | StrOutputParser()

# 4. Run
input_text = "what are seven wonders of the world.?"
result = chain.invoke({"text": input_text})
print(result)