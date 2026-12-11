import pytest

from src.architecture.capabilities.answer import AnswerCapability
from src.architecture.infrastructure.fakes import FakeModel, FakeRetriever


def test_answer_returns_expected_fields():
    capability = AnswerCapability(FakeModel(), FakeRetriever())

    result = capability.answer("What is LCEL?")

    assert result["question"] == "What is LCEL?"
    assert isinstance(result["context"], list)
    assert result["answer"]


def test_answer_uses_retrieved_context():
    documents = ["LCEL composes Runnable components."]
    capability = AnswerCapability(
        FakeModel(),
        FakeRetriever(documents),
    )

    result = capability.answer("Explain LCEL")

    assert result["context"] == documents


def test_empty_question_raises_error():
    capability = AnswerCapability(FakeModel(), FakeRetriever())

    with pytest.raises(ValueError, match="Question cannot be empty"):
        capability.answer("")


def test_whitespace_question_raises_error():
    capability = AnswerCapability(FakeModel(), FakeRetriever())

    with pytest.raises(ValueError, match="Question cannot be empty"):
        capability.answer("   ")