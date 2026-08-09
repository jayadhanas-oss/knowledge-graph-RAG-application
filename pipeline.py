import json
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.graphs import Neo4jGraph
from langchain_core.documents import Document
from langchain_experimental.graph_transformers import LLMGraphTransformer

# Load environment variables from the .env file
load_dotenv()

# 1. Load documents from your local cache file
print("Loading documents from local cache...")
with open("tn_schemes_cache.json", "r", encoding="utf-8") as f:
    cached_data = json.load(f)

docs = [
    Document(page_content=item["content"], metadata={"source": item["source_url"]})
    for item in cached_data
]
print(f"Loaded {len(docs)} document(s).")

# 2. Initialize LLM for Graph Extraction
llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")
graph_transformer = LLMGraphTransformer(llm=llm)

print("Extracting entities and relationships using LLM (this may take a moment)...")
graph_documents = graph_transformer.convert_to_graph_documents(docs)
print(f"Extracted {len(graph_documents[0].nodes)} nodes and {len(graph_documents[0].relationships)} relationships.")

# 3. Connect to Neo4j AuraDB and store the graph
# Replace the placeholder URL, username, and password with your actual Neo4j Aura credentials
NEO4J_URI = "neo4j+s://3462f42a.databases.neo4j.io"
NEO4J_USER = "3462f42a"
NEO4J_PASSWORD = "w_xkpY7gqbfuQol4Fs3RtVLl6fnHArNwUI0-ymaTJrw"
database="3462f42a"

print("Connecting to Neo4j AuraDB...")
graph_neo4j = Neo4jGraph(
    url="neo4j+s://3462f42a.databases.neo4j.io", 
    username="3462f42a", 
    password="w_xkpY7gqbfuQol4Fs3RtVLl6fnHArNwUI0-ymaTJrw",
    database="3462f42a"
)

print("Storing graph documents into Neo4j...")
graph_neo4j.add_graph_documents(graph_documents)
print("Graph successfully stored in Neo4j AuraDB!")