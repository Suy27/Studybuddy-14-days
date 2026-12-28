from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

llm = get_llm()
parser = StrOutputParser()

# --- Day 4 chains ---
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

# --- Day 5 structured output helpers ---
def make_flashcards(topic: str, count: int = 5) -> FlashcardSet:
    """Generate a validated FlashcardSet for the given topic."""
    structured_llm = get_llm().with_structured_output(FlashcardSet)
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are StudyBuddy. Create accurate, beginner-friendly flashcards for the requested topic.",
        ),
        ("human", "Make {count} flashcards about {topic}."),
    ])
    chain = prompt | structured_llm
    return chain.invoke({"topic": topic, "count": count})


def make_quiz(topic: str, count: int = 3) -> QuizSet:
    """Generate a validated QuizSet of 4-option multiple-choice questions."""
    structured_llm = get_llm().with_structured_output(QuizSet, method="json_mode")
    prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        (
            "You are a quiz generator. Return your response strictly as valid JSON "
            "matching this structure:\n"
            '{{\n'
            '  "topic": "<topic>",\n'
            '  "questions": [\n'
            '    {{\n'
            '      "question": "<question text>",\n'
            '      "options": ["<opt 0>", "<opt 1>", "<opt 2>", "<opt 3>"],\n'
            '      "correct_index": 0\n'
            '    }}\n'
            '  ]\n'
            '}}\n'
            "Rules: provide exactly 4 options per question, and correct_index must be an integer from 0 to 3."
        ),
    ),
    ("human", "Create {count} multiple-choice quiz questions on: {topic}"),
])
    chain = prompt | structured_llm
    return chain.invoke({"topic": topic, "count": count})

    # --- Day 8 summarisation ---
summarise_prompt = ChatPromptTemplate.from_template(
    "Summarise the following content for a beginner in 5 clear bullet points:\n\n{text}"
)
summarise_chain = summarise_prompt | llm | parser


def summarise_stuff(text: str, max_chars: int = 8000) -> str:
    """Stuff method: put the text into one prompt (best for short documents)."""
    return summarise_chain.invoke({"text": text[:max_chars]})


def summarise_map_reduce(docs: list, max_chars_per_doc: int = 4000) -> str:
    """Map-reduce method: summarise each Document/page, then summarise the summaries."""
    if not docs:
        return "No documents found to summarise."

    page_summaries = summarise_chain.batch(
        [{"text": doc.page_content[:max_chars_per_doc]} for doc in docs if doc.page_content.strip()]
    )
    combined = "\n\n".join(page_summaries)
    return summarise_chain.invoke({"text": combined})
