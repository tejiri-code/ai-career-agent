"""Base agent class for all specialized agents."""
import json
import re
from abc import ABC, abstractmethod
from typing import Any, Dict, TypeVar, Generic
from pydantic import BaseModel
from app.llm import get_groq_client, GroqClient


T = TypeVar('T', bound=BaseModel)


class BaseAgent(ABC, Generic[T]):
    """
    Abstract base class for all career evaluation agents.
    
    Each agent has a single responsibility and produces structured output.
    """
    
    name: str = "BaseAgent"
    description: str = "Base agent class"
    
    def __init__(self, llm_client: GroqClient | None = None):
        """Initialize agent with optional LLM client."""
        self.llm = llm_client or get_groq_client()
    
    @property
    @abstractmethod
    def system_prompt(self) -> str:
        """Return the system prompt for this agent."""
        pass
    
    @abstractmethod
    async def run(self, **inputs) -> T:
        """
        Execute the agent's task.
        
        Args:
            **inputs: Agent-specific inputs
            
        Returns:
            Structured output of type T
        """
        pass
    
    async def _call_llm(self, user_message: str, expect_json: bool = True) -> str:
        """
        Make an LLM call with the agent's system prompt.
        
        Args:
            user_message: The user message to send
            expect_json: Whether to expect JSON response
            
        Returns:
            LLM response string
        """
        if expect_json:
            return await self.llm.chat_json(self.system_prompt, user_message)
        return await self.llm.chat(self.system_prompt, user_message)
    
    def _parse_json_response(self, response: str, model_class: type[T]) -> T:
        """
        Parse LLM JSON response into a Pydantic model.
        
        Args:
            response: Raw LLM response
            model_class: Pydantic model class to parse into
            
        Returns:
            Parsed model instance
        """
        # Clean the response - remove markdown code blocks if present
        cleaned = response.strip()
        if cleaned.startswith("```"):
            # Remove markdown code block
            cleaned = re.sub(r'^```(?:json)?\n?', '', cleaned)
            cleaned = re.sub(r'\n?```$', '', cleaned)
        
        # Find JSON object boundaries
        start = cleaned.find('{')
        end = cleaned.rfind('}') + 1
        if start != -1 and end > start:
            cleaned = cleaned[start:end]
        
        try:
            data = json.loads(cleaned)
            return model_class.model_validate(data)
        except json.JSONDecodeError as e:
            raise ValueError(f"Failed to parse JSON response: {e}\nResponse: {response[:500]}")
        except Exception as e:
            raise ValueError(f"Failed to validate response: {e}\nResponse: {response[:500]}")
    
    def _format_input(self, **kwargs) -> str:
        """Format inputs into a structured message for the LLM."""
        parts = []
        for key, value in kwargs.items():
            if value is not None:
                if isinstance(value, (dict, list)):
                    parts.append(f"## {key.replace('_', ' ').title()}\n{json.dumps(value, indent=2)}")
                elif isinstance(value, BaseModel):
                    parts.append(f"## {key.replace('_', ' ').title()}\n{value.model_dump_json(indent=2)}")
                else:
                    parts.append(f"## {key.replace('_', ' ').title()}\n{value}")
        return "\n\n".join(parts)
