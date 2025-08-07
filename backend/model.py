import os
from dotenv import load_dotenv; load_dotenv()
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables")

CHROMA_PATH = os.getenv("CHROMA_PATH", "db")

try:
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)
    retriever = vectorstore.as_retriever()

    llm = ChatGroq(
        model="deepseek-r1-distill-llama-70b",
        temperature=0,
        api_key=api_key
    )
    
    # Create a prompt template for the QA chain
    prompt = ChatPromptTemplate.from_template("""
    Based on the context provided, give a direct and concise answer to the question. 
    Do not include explanations, thinking process, or extra information.
    Keep your response brief and to the point.
    
    Context: {context}
    
    Question: {input}
    
    Answer:
    """)
    
    chain = create_stuff_documents_chain(llm, prompt)
    print("Model initialized successfully")
except Exception as e:
    print(f"Error initializing model: {str(e)}")
    raise

def get_response(query):
    try:
        docs = retriever.invoke(query)
        if not docs:
            return "I don't have any relevant information to answer your question."
        response = chain.invoke({"context": docs, "input": query})
        return response
    except Exception as e:
        print(f"Error in get_response: {str(e)}")
        return "I'm sorry, I encountered an error while processing your question. Please try again."




