import os
from anthropic import Anthropic

from retrieval import ScoredDocument

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

MODEL = "claude-sonnet-4-6"


def build_system_prompt(results: list[ScoredDocument]) -> str:
    if not results:
        return (
            "You are a careful assistant. No relevant passages were found in "
            "the knowledge base for this query. Tell the user you don't have "
            "information on this in the current knowledge base, in one short "
            "sentence."
        )

    context = "\n\n".join(
        f"[{r.doc.id}] {r.doc.title}: {r.doc.text}" for r in results
    )
    return (
        "You are a careful assistant answering strictly from the provided "
        "passages. Only use information in CONTEXT below. If the context "
        "doesn't contain the answer, say so plainly rather than guessing. "
        "Keep answers to 2-4 sentences. Cite passage ids like [vac-01] "
        "inline when you use them.\n\n"
        f"CONTEXT:\n{context}"
    )


def generate_answer(query: str, results: list[ScoredDocument]) -> str:
    system_prompt = build_system_prompt(results)

    response = client.messages.create(
        model=MODEL,
        max_tokens=1000,
        system=system_prompt,
        messages=[{"role": "user", "content": query}],
    )

    return "".join(
        block.text for block in response.content if block.type == "text"
    ).strip()
