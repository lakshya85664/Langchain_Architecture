from src.architecture.infrastructure.fakes import FakeModel, FakeRetriever
from src.architecture.orchestration.service import ArchitectureService


def test_complete_architecture_flow():
    service = ArchitectureService(
        model=FakeModel(),
        retriever=FakeRetriever(),
    )

    result = service.process_question(
        "What is LangChain?"
    )

    assert result["status"] == "success"
    assert result["data"]["question"] == "What is LangChain?"
    assert len(result["data"]["context"]) == 2
    assert result["data"]["answer"]


def test_architecture_flow_with_custom_documents():
    documents = [
        "LCEL uses the Runnable interface.",
        "Runnable components support composition.",
    ]

    service = ArchitectureService(
        model=FakeModel(),
        retriever=FakeRetriever(documents),
    )

    result = service.process_question("Explain LCEL")

    assert result["status"] == "success"
    assert result["data"]["context"] == documents


def test_architecture_rejects_empty_question():
    service = ArchitectureService(
        model=FakeModel(),
        retriever=FakeRetriever(),
    )

    try:
        service.process_question("")
        assert False, "Expected ValueError was not raised"
    except ValueError as error:
        assert "Question cannot be empty" in str(error)