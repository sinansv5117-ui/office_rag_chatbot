from fastapi import APIRouter, HTTPException
from app.schema.chat_schema import ChatQueryRequest, ChatQueryResponse
from app.services.vector_services import vector_service
from app.services.LLM_service import llm_service

router = APIRouter(prefix="/api/v1/knowledge-engine", tags=["RAG Production Core"])

@router.post("/chat", response_model=ChatQueryResponse)
async def process_rag_pipeline(payload: ChatQueryRequest):
    try:
        # Step 1: Query local spatial index structures
        matched_contexts = vector_service.query_nearest_neighbors(payload.question)
        
        if not matched_contexts:
            return ChatQueryResponse(
                answer="No relevant documentation vectors found matching this criteria.",
                retrieved_contexts=[],
                telemetry={"status": "zero_matches_found", "model": "llama-3.1-8b-instant"}
            )
        
        # Step 2: Combine context blocks and request LLM synthesis 
        final_answer = llm_service.synthesize_response(payload.question, matched_contexts)
        
        return ChatQueryResponse(
            answer=final_answer,
            retrieved_contexts=matched_contexts,
            telemetry={
                "status": "success",
                "model_cluster": "llama-3.1-8b-instant",
                "nodes_evaluated": len(matched_contexts)
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Pipeline Orchestration Error: {str(e)}")
