import os
from dotenv import load_dotenv

load_dotenv()

class AppSettings:
    PROJECT_NAME: str = "NexusTech Enterprise RAG Core"
    VERSION: str = "1.0.0"
    
    # Capture Groq key cleanly
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    
    # Path settings
    BASE_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    CHROMA_PERSIST_DIR: str = os.path.join(BASE_DIR, "chroma_storage")
    DEFAULT_DATA_SOURCE: str = os.path.join(os.path.dirname(BASE_DIR), "nexustech_office_directory.txt")
    
    # Vector Tuning Hyperparameters
    CHROMA_COLLECTION_NAME: str = "nexustech_local_vectors"
    VECTOR_DISTANCE_METRIC: str = "cosine"
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50

settings = AppSettings()
