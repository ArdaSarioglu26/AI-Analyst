import streamlit as st
import os
import time
import langchain
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.agent_toolkits.sql.base import create_sql_agent

# Compatibility fix: langchain-core looks for langchain.verbose but newer
# versions of langchain removed it. We set it manually to avoid AttributeError.
if not hasattr(langchain, "verbose"):
    langchain.verbose = False
if not hasattr(langchain, "debug"):
    langchain.debug = False

# Load environment variables from .env file
load_dotenv()


def ensure_database_exists():
    """If the database file doesn't exist, create it automatically."""
    if not os.path.exists("restaurant.db"):
        st.info("Database not found. Creating it now...")
        from data_setup import fetch_and_save_data
        fetch_and_save_data()


@st.cache_resource
def initialize_agent():
    """Initialize the SQL agent once and cache it for the session."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        st.error("GOOGLE_API_KEY not found. Please check your .env file.")
        st.stop()

    db = SQLDatabase.from_uri("sqlite:///restaurant.db")

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0,
        google_api_key=api_key
    )

    agent = create_sql_agent(
        llm,
        db=db,
        agent_type="zero-shot-react-description",
        verbose=True
    )
    return agent


def run_analysis(agent, question):
    """Run the agent with retry logic and display the result."""
    with st.spinner("Analyzing database..."):
        for attempt in range(3):
            try:
                result = agent.invoke({"input": question})
                st.success("Analysis Complete")
                st.write(result["output"])

                if "history" not in st.session_state:
                    st.session_state.history = []
                st.session_state.history.append({
                    "question": question,
                    "answer": result["output"]
                })
                return
            except Exception as error:
                if "429" in str(error) and attempt < 2:
                    wait = 10 * (attempt + 1)
                    st.warning(f"Rate limit hit. Retrying in {wait} seconds... (attempt {attempt + 1}/3)")
                    time.sleep(wait)
                else:
                    st.error(f"An error occurred during execution: {error}")
                    return


def main():
    st.set_page_config(page_title="AI Data Analyst", layout="wide")
    st.title("🤖 AI Data Analyst")
    st.subheader("Natural Language to SQL Query Engine")

    ensure_database_exists()
    sql_agent = initialize_agent()

    # Sidebar: example questions that run directly on click
    with st.sidebar:
        st.header("💡 Example Questions")
        examples = [
            "What is the average tip per day?",
            "Who tips more, males or females?",
            "Show me the top 5 highest bills.",
            "How many smokers are in the dataset?",
            "What day had the most total sales?",
        ]
        for example in examples:
            if st.button(example, use_container_width=True):
                st.session_state.auto_run = example

    # Main input area
    user_input = st.text_input("Enter your question about the data:")
    run_button = st.button("Execute Analysis", type="primary")

    # Manual query
    if run_button:
        if user_input:
            run_analysis(sql_agent, user_input)
        else:
            st.warning("Please provide a query before execution.")

    # Auto-run from sidebar button click
    if st.session_state.get("auto_run"):
        question = st.session_state.pop("auto_run")
        st.markdown(f"**Running:** _{question}_")
        run_analysis(sql_agent, question)

    # Query history section
    if st.session_state.get("history"):
        st.divider()
        st.subheader("📋 Query History")
        for i, item in enumerate(reversed(st.session_state.history), 1):
            with st.expander(f"Q{i}: {item['question']}"):
                st.write(item["answer"])


if __name__ == "__main__":
    main()
