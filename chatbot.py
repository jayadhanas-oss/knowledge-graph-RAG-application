import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.graphs import Neo4jGraph
from langchain_community.chains.graph_qa.cypher import GraphCypherQAChain

# Load environment variables (OpenAI API Key)
load_dotenv()

# 1. Connect to your Neo4j Aura Database using your exact credentials
print("Connecting to Neo4j AuraDB...")
graph = Neo4jGraph(
    url="neo4j+s://3462f42a.databases.neo4j.io",
    username="3462f42a",
    password="w_xkpY7gqbfuQol4Fs3RtVLl6fnHArNwUI0-ymaTJrw",
    database="3462f42a"
)

# 2. Initialize the LLM for the Chatbot
llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")

# 3. Create the Graph Cypher QA Chain (Translates questions -> Cypher query -> Graph -> Answer)
chain = GraphCypherQAChain.from_llm(
    llm=llm,
    graph=graph,
    verbose=True, # Shows you the background database query in the terminal
    allow_dangerous_requests=True
)

print("\n--- Agri GraphRAG Chatbot is Ready! ---")

# 4. Interactive loop to test questions
while True:
    query = input("\nAsk a question about agriculture schemes (or type 'exit' to quit): ")
    if query.lower() == 'exit':
        break
    
    try:
        response = chain.invoke({"query": query})
        print("\nAnswer:", response.get("result"))
    except Exception as e:
        print(f"An error occurred: {e}")