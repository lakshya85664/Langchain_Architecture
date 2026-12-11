from .contracts import ModelPort, RetrieverPort


class AnswerCapability:
    """Coordinates retrieval and model generation."""

    def __init__(
        self,
        model: ModelPort,
        retriever: RetrieverPort,
    ) -> None:
        self.model = model
        self.retriever = retriever

    def answer(self, question: str) -> dict:
        """Generate an answer using retrieved context."""

        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        documents = self.retriever.retrieve(question)

        context = "\n".join(documents) if documents else (
            "No relevant documents were found."
        )

        prompt = (
            "Answer the question using the context below.\n\n"
            f"Context:\n{context}\n\n"
            f"Question: {question}\n\n"
            "Answer:"
        )

        response = self.model.generate(prompt)

        return {
            "question": question,
            "context": list(documents),
            "answer": response,
        }