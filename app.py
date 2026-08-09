import os
import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_neo4j import Neo4jGraph, GraphCypherQAChain

# Load environment variables
load_dotenv()

# Streamlit Page Configuration
st.set_page_config(page_title="TN Agri Schemes GraphRAG Chatbot", page_icon="🌾", layout="centered")

st.title("🌾 Tamil Nadu Agriculture Schemes Assistant")
st.write("Ask questions about agricultural schemes, subsidies, and departments, powered by GraphRAG and Neo4j.")

# Initialize Neo4j and LangChain connection (cached so it doesn't reconnect on every click)
@st.cache_resource
def init_graph_chain():
    graph = Neo4jGraph(
        url="neo4j+s://3462f42a.databases.neo4j.io",
        username="3462f42a",
        password="w_xkpY7gqbfuQol4Fs3RtVLl6fnHArNwUI0-ymaTJrw",
        database="3462f42a"
    )
    llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")
    chain = GraphCypherQAChain.from_llm(
        llm=llm,
        graph=graph,
        verbose=True,
        allow_dangerous_requests=True
    )
    return chain

chain = init_graph_chain()

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display prior chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input from the chat box
if prompt := st.chat_input("Ask about an agricultural scheme..."):
    # Add user message to state and display it
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate and display assistant response
    with st.chat_message("assistant"):
        with st.spinner("Searching the Knowledge Graph..."):
            try:
                response = chain.invoke({"query": prompt})
                answer = response.get("result", "I couldn't find an answer to that question.")
            except Exception as e:
                answer = f"An error occurred while querying the graph: {e}"
            
            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})