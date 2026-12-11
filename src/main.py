from architecture.infrastructure.fakes import FakeModel, FakeRetriever
from architecture.orchestration.service import ArchitectureService


def main() -> None:
    service = ArchitectureService(
        model=FakeModel(),
        retriever=FakeRetriever(),
    )

    question = "What is LangChain Expression Language (LCEL)?"

    result = service.process_question(question)

    print("\n=== LangChain Architecture Assessment ===")
    print(f"Status: {result['status']}")
    print(f"Question: {result['data']['question']}")
    print(f"Answer: {result['data']['answer']}")

    print("\nRetrieved Context:")
    for index, document in enumerate(result["data"]["context"], start=1):
        print(f"{index}. {document}")


if __name__ == "__main__":
    main()