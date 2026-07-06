from groq import Groq
from app.config.setting import settings
from typing import List

class LLMGenerationService:
    def __init__(self):
        self._client = None

    @property
    def client(self):
        if self._client is None:
            # Connects directly to the Groq SDK engine
            self._client = Groq(api_key=settings.GROQ_API_KEY)
        return self._client

    def synthesize_response(self, query: str, contexts: List[str]) -> str:
        if not settings.GROQ_API_KEY:
            return "Configuration Error: The Groq API Key is missing on the server runtime."

        context_payload = "\n\n---\n\n".join(contexts)
        
        system_prompt = (
            "You are an elite corporate operations data sync assistant. Your sole responsibility is to answer the user "
            "request using the provided corporate reference contexts below. Follow these execution guidelines strictly:\n"
            "1. Rely only on details explicitly stated within the context documentation parameters.\n"
            "2. If the context values do not provide enough data to clear the prompt fully, reply with: "
            "'Requested data context is currently unavailable in corporate server indexes.'\n"
            "3. Maintain a precise, objective tone without inventing operational records.\n\n"
            f"--- VERIFIED REFERENCE CONTEXTS ---\n{context_payload}\n--- END REFERENCE CONTEXTS ---"
        )

        # Using a fast open-weight model on Groq hardware infrastructure
        completion = self.client.chat.completions.create(
            model="llama-3.1-8b-instant", 
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": query}
            ],
            temperature=0.1
        )
        return completion.choices[0].message.content

llm_service = LLMGenerationService()
