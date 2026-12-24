from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

llm = get_llm()
parser = StrOutputParser()

# Step 1: Explain a topic at a chosen level
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are StudyBuddy, a clear tutor who explains topics to a {level} learner in under 120 words.",
    ),
    ("human", "Explain {topic}."),
])
explain_chain = explain_prompt | llm | parser

# Step 2: Turn the explanation into 3 revision bullet points
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into 3 short, high-retention revision bullet points:\n\n{text}"
)
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | parser
)
