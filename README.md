
# LangChain Architecture Assessment

## 1. Project Overview

This project demonstrates a modular architecture for a question-answering application inspired by LangChain engineering principles.

The application separates the interface, orchestration, capabilities, and infrastructure into independent layers. This separation improves maintainability, testability, and extensibility.

The current implementation uses a simulated language model and retriever so that the architecture can be executed and tested locally without API credentials.

## 2. Architecture

The project follows a layered architecture:

- **Interface:** Accepts user questions through a command-line interface and Streamlit dashboard.
- **Orchestration:** Coordinates application execution through `ArchitectureService`.
- **Capabilities:** Implements the answer-generation workflow through `AnswerCapability`.
- **Infrastructure:** Provides model and retriever implementations through `FakeModel` and `FakeRetriever`.

### Execution Flow

User Question → Interface → ArchitectureService → AnswerCapability → Retriever and Model → Final Answer

## 3. Project Structure

```text
Langchain_Architecture/
│
├── src/
│   ├── main.py
│   └── architecture/
│       ├── capabilities/
│       │   ├── contracts.py
│       │   └── answer.py
│       ├── infrastructure/
│       │   └── fakes.py
│       ├── orchestration/
│       │   └── service.py
│       └── interface/
│           └── cli.py
│
├── tests/
│   ├── unit/
│   │   └── test_answer.py
│   └── integration/
│       └── test_architecture_flow.py
│
├── dashboard/
│   └── app.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 4. Technologies Used

- Python 3.13.9
- Streamlit
- Pytest
- Python typing and Protocol
- Modular application architecture

## 5. Setup Instructions

### Create and activate a virtual environment

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### Install dependencies

```cmd
python -m pip install -r requirements.txt
```

### Configure Python module path

From the project root, run:

```cmd
set PYTHONPATH=src
```

This makes the `architecture` package available to Python.

## 6. Run the Application

### Command-Line Interface

```cmd
python src\main.py
```

Run the CLI with a custom question:

```cmd
python -m architecture.interface.cli --question "Explain LCEL"
```

### Streamlit Dashboard

```cmd
python -m streamlit run dashboard\app.py
```

The dashboard allows users to submit questions, view generated answers, inspect retrieved documents, and examine execution details.

## 7. Testing

Run all automated tests:

```cmd
python -m pytest -v
```

### Test Coverage

The project includes:

**Unit tests**
- Answer generation returns the expected fields.
- Retrieved context is preserved.
- Empty questions are rejected.
- Whitespace-only questions are rejected.

**Integration tests**
- Complete architecture execution.
- Custom document retrieval.
- Empty-question validation through the orchestration service.

### Latest Test Results

- Unit tests: 4 passed.
- Integration tests: 3 passed.
- Total: 7 passed.

## 8. Design Principles

### Separation of Concerns
Each layer has a distinct responsibility.

### Dependency Inversion
The answer capability depends on model and retriever contracts rather than specific implementations.

### Protocol-Based Contracts
Python Protocol definitions establish the expected behavior of infrastructure components.

### Testability
Fake implementations allow the application to be tested without external services.

### Extensibility
The fake model and retriever can be replaced with real implementations while preserving the higher-level architecture, provided they satisfy the contracts.

## 9. Current Limitations

- The model is simulated and does not call an actual LLM.
- The retriever returns predefined sample documents.
- No persistent vector database is configured.
- The application does not currently implement production authentication or deployment.
- The Streamlit dashboard is intended for local demonstration.

## 10. Future Enhancements

- Integrate an actual LangChain chat model.
- Implement document ingestion and chunking.
- Add vector-based retrieval.
- Introduce persistent conversation memory.
- Add structured output validation.
- Implement observability and error monitoring.
- Add configurable model and retriever adapters.

## 11. Learning Reflection

This assessment helped demonstrate how a language-model application can be organized into independent architectural layers instead of placing all functionality in one module. I implemented separate contracts for model and retrieval components, developed an answer capability, and connected it through an orchestration service.

I also implemented fake infrastructure components to test the application without requiring external API credentials. This helped me understand dependency inversion and how interfaces can reduce coupling between application logic and infrastructure.

The unit and integration tests validated the answer-generation workflow, retrieved context, orchestration, and input validation. The Streamlit dashboard provided an additional interface for demonstrating the architecture interactively.

One important takeaway was that a modular architecture makes it easier to replace individual components without rewriting the entire application. In a future version, I would integrate a real LangChain model, document retriever, and vector database while retaining the existing separation of responsibilities.

