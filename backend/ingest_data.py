import os
from dotenv import load_dotenv; load_dotenv()
from langchain_chroma import Chroma
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables")

groq = ChatGroq(model="deepseek-r1-distill-llama-70b", api_key=api_key)

CHROMA_PATH = os.getenv("CHROMA_PATH", "db")

try:
    loader = TextLoader("data/data.txt")
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    vectorstore = Chroma.from_documents(chunks, embedding=embeddings, persist_directory=CHROMA_PATH)

    print("Data ingested successfully")
except Exception as e:
    print(f"Error during data ingestion: {str(e)}")
    raise

