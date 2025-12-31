"""Groq LLM client wrapper."""
import httpx
import asyncio
import logging
from typing import Optional
from app.config import get_settings

logger = logging.getLogger(__name__)


class GroqClient:
    """Client for interacting with Groq API."""
    
    def __init__(self):
        self.settings = get_settings()
        self.api_key = self.settings.groq_api_key
        self.api_base = self.settings.groq_api_base
        self.model = self.settings.groq_model
        self.max_retries = 5
        self.base_delay = 2.0  # seconds
        
    async def chat(
        self,
        system_prompt: str,
        user_message: str,
        temperature: float = 0.3,
        max_tokens: int = 4096
    ) -> str:
        """
        Send a chat completion request to Groq API.
        
        Args:
            system_prompt: System message defining agent behavior
            user_message: User input to process
            temperature: Sampling temperature (0-1)
            max_tokens: Maximum tokens in response
            
        Returns:
            Generated text response
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        
        last_error = None
        
        for attempt in range(self.max_retries):
            try:
                async with httpx.AsyncClient(timeout=120.0) as client:
                    response = await client.post(
                        f"{self.api_base}/chat/completions",
                        headers=headers,
                        json=payload
                    )
                    
                    if response.status_code == 429:
                        # Rate limited - extract retry-after or use exponential backoff
                        retry_after = response.headers.get("retry-after")
                        if retry_after:
                            delay = float(retry_after)
                        else:
                            delay = self.base_delay * (2 ** attempt)
                        
                        logger.warning(f"Rate limited. Retrying in {delay:.1f}s (attempt {attempt + 1}/{self.max_retries})")
                        await asyncio.sleep(delay)
                        continue
                    
                    response.raise_for_status()
                    data = response.json()
                    return data["choices"][0]["message"]["content"]
                    
            except httpx.HTTPStatusError as e:
                if e.response.status_code == 429:
                    delay = self.base_delay * (2 ** attempt)
                    logger.warning(f"Rate limited. Retrying in {delay:.1f}s (attempt {attempt + 1}/{self.max_retries})")
                    await asyncio.sleep(delay)
                    last_error = e
                    continue
                raise
            except Exception as e:
                last_error = e
                if attempt < self.max_retries - 1:
                    delay = self.base_delay * (2 ** attempt)
                    logger.warning(f"Request failed: {e}. Retrying in {delay:.1f}s")
                    await asyncio.sleep(delay)
                    continue
                raise
        
        raise last_error or Exception("Max retries exceeded")
    
    async def chat_json(
        self,
        system_prompt: str,
        user_message: str,
        temperature: float = 0.2,
        max_tokens: int = 4096
    ) -> str:
        """
        Send a chat request expecting JSON response.
        Adds JSON formatting instructions to system prompt.
        """
        json_system = f"""{system_prompt}

CRITICAL: You MUST respond with valid JSON only. No markdown, no explanations, no code blocks.
Start your response with {{ and end with }}."""
        
        return await self.chat(json_system, user_message, temperature, max_tokens)


# Singleton instance
_client: Optional[GroqClient] = None


def get_groq_client() -> GroqClient:
    """Get or create Groq client singleton."""
    global _client
    if _client is None:
        _client = GroqClient()
    return _client

