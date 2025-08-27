"""
Ask-Me API Integration Service
Provides intelligent question answering for the LinkedIn bot using the ask-me API
"""

import httpx
import asyncio
import json
from typing import Optional, Dict, Any
from api.utils.logging import logger

class AskMeService:
    def __init__(self, base_url: str = "http://localhost:8001"):
        self.base_url = base_url
        self.user_id = "linkedin_bot_user"
    
    async def get_answer(self, question: str, job_description: Optional[str] = None, model: str = "deepseek") -> Optional[str]:
        """
        Get an intelligent answer for a job application question using the ask-me API
        
        Args:
            question: The question to answer
            job_description: Optional job description for context
            model: AI model to use ('deepseek' or 'gemini')
            
        Returns:
            The AI-generated answer or None if failed
        """
        try:
            payload = {
                "question": question,
                "user_id": self.user_id,
                "model": model
            }
            
            if job_description:
                payload["job_description"] = job_description
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    f"{self.base_url}/chat",
                    headers={"Content-Type": "application/json"},
                    json=payload
                )
                
                if response.status_code == 200:
                    result = response.json()
                    logger.info(f"Ask-Me API response: {result['answer'][:100]}...")
                    return result["answer"]
                else:
                    logger.error(f"Ask-Me API error: {response.status_code} - {response.text}")
                    return None
                    
        except Exception as e:
            logger.error(f"Error calling Ask-Me API: {e}")
            return None
    
    async def health_check(self) -> bool:
        """Check if the ask-me API is available"""
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                response = await client.get(f"{self.base_url}/")
                return response.status_code == 200
        except Exception as e:
            logger.error(f"Ask-Me API health check failed: {e}")
            return False
    
    async def get_available_models(self) -> Dict[str, Any]:
        """Get available AI models from ask-me API"""
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                response = await client.get(f"{self.base_url}/models")
                if response.status_code == 200:
                    return response.json()
                else:
                    return {"models": {}}
        except Exception as e:
            logger.error(f"Error getting models from Ask-Me API: {e}")
            return {"models": {}}

# Global instance
ask_me_service = AskMeService() 