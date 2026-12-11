
import sys
from pathlib import Path

# Add the project's src directory to Python's module search path.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"

if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

import streamlit as st

from architecture.infrastructure.fakes import FakeModel, FakeRetriever
from architecture.orchestration.service import ArchitectureService


st.set_page_config(
    page_title="LangChain Architecture Assessment",
    page_icon="🧠",
    layout="wide",
)

st.title("🧠 LangChain Architecture Assessment")
st.caption("Layered architecture | Retrieval | Model generation | Orchestration")

st.info(
    "Demo mode: this dashboard currently uses FakeModel and FakeRetriever. "
    "It does not call a live LLM or an external vector database."
)

# Initialize the application service.
@st.cache_resource
def get_service():
    return ArchitectureService(
        model=FakeModel(),
        retriever=FakeRetriever(),
    )


service = get_service()

# Sidebar
with st.sidebar:
    st.header("Architecture")
    st.markdown(
        """
        **Interface**
        - Streamlit dashboard

        **Orchestration**
        - ArchitectureService

        **Capabilities**
        - AnswerCapability

        **Infrastructure**
        - FakeModel
        - FakeRetriever
        """
    )

    st.divider()
    st.subheader("Example questions")

    examples = [
        "What is LangChain?",
        "Explain LCEL",
        "What is the Runnable interface?",
    ]

    selected_example = st.selectbox(
        "Choose an example",
        examples,
    )

# Main question input
st.subheader("Ask a question")

question = st.text_area(
    "Enter your question",
    value=selected_example,
    height=100,
    placeholder="Type your question here...",
)

if st.button("Generate Answer", type="primary", use_container_width=True):
    if not question.strip():
        st.error("Please enter a question.")
    else:
        try:
            with st.spinner("Processing your question..."):
                result = service.process_question(question.strip())

            data = result["data"]

            st.success("Question processed successfully.")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Execution Status", result["status"])

            with col2:
                st.metric("Retrieved Documents", len(data["context"]))

            st.subheader("Generated Answer")
            st.write(data["answer"])

            st.subheader("Retrieved Context")

            if data["context"]:
                for index, document in enumerate(data["context"], start=1):
                    with st.expander(f"Document {index}"):
                        st.write(document)
            else:
                st.warning("No relevant documents were retrieved.")

            with st.expander("Execution Details"):
                st.json(result)

        except Exception as error:
            st.error(f"An error occurred: {error}")

st.divider()

st.subheader("Architecture execution flow")

st.code(
    """
User Question
     |
     v
Streamlit Interface
     |
     v
ArchitectureService
     |
     v
AnswerCapability
     |
     +------> FakeRetriever
     |             |
     |             v
     |        Retrieved Context
     |
     +------> FakeModel
                   |
                   v
             Generated Answer
                   |
                   v
              Final Result
    """,
    language="text",
)

st.caption("LangChain Architecture Assessment | Local demonstration")
