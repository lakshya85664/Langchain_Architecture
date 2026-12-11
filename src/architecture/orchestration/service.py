from architecture.capabilities.answer import AnswerCapability
from architecture.capabilities.contracts import ModelPort, RetrieverPort


class ArchitectureService:
    """Application orchestration service."""

    def __init__(
        self,
        model: ModelPort,
        retriever: RetrieverPort,
    ) -> None:
        self.answer_capability = AnswerCapability(
            model=model,
            retriever=retriever,
        )

    def process_question(self, question: str) -> dict:
        """Process a question and return the answer result."""

        result = self.answer_capability.answer(question)

        return {
            "status": "success",
            "data": result,
        }