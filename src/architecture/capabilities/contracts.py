
from typing import Protocol, Sequence


class ModelPort(Protocol):
    """Contract for any language model implementation."""

    def generate(self, prompt: str) -> str:
        ...


class RetrieverPort(Protocol):
    """Contract for any document retrieval implementation."""

    def retrieve(self, query: str) -> Sequence[str]:
        ...


class StorePort(Protocol):
    """Contract for any storage implementation."""

    def save(self, key: str, value: str) -> None:
        ...

    def get(self, key: str) -> str | None:
        ...
