import argparse
import json

from architecture.infrastructure.fakes import FakeModel, FakeRetriever
from architecture.orchestration.service import ArchitectureService


def run_cli() -> None:
    parser = argparse.ArgumentParser(
        description="LangChain Architecture Assessment"
    )
    parser.add_argument(
        "--question",
        type=str,
        required=True,
        help="Question to process",
    )

    args = parser.parse_args()

    service = ArchitectureService(
        model=FakeModel(),
        retriever=FakeRetriever(),
    )

    result = service.process_question(args.question)

    print(json.dumps(result, indent=4))


if __name__ == "__main__":
    run_cli()