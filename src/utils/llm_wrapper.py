"""LLM wrapper for Ollama integration with LangChain."""

from langchain_ollama import OllamaLLM
from langchain.schema import BaseMessage, HumanMessage, AIMessage
from typing import List, Dict, Any, Optional
import requests
import json
from src.utils.config import OLLAMA_BASE_URL, DEFAULT_MODEL, AGENT_CONFIG


class OllamaWrapper:
    """Wrapper class for Ollama LLM with enhanced functionality."""
    
    def __init__(self, model_name: str = DEFAULT_MODEL):
        self.model_name = model_name
        self.llm = OllamaLLM(
            base_url=OLLAMA_BASE_URL,
            model=model_name,
            temperature=AGENT_CONFIG["temperature"],
        )
    
    def check_model_availability(self) -> bool:
        """Check if the specified model is available in Ollama."""
        try:
            response = requests.get(f"{OLLAMA_BASE_URL}/api/tags")
            if response.status_code == 200:
                models = response.json().get("models", [])
                return any(model["name"].startswith(self.model_name) for model in models)
            return False
        except Exception as e:
            print(f"Error checking model availability: {e}")
            return False
    
    def generate_response(self, prompt: str, system_prompt: str = None) -> str:
        """Generate a response using the Ollama model."""
        try:
            if system_prompt:
                full_prompt = f"System: {system_prompt}\n\nHuman: {prompt}\n\nAssistant:"
            else:
                full_prompt = prompt
            
            response = self.llm.invoke(full_prompt)
            return response
        except Exception as e:
            print(f"Error generating response: {e}")
            return f"Error: Unable to generate response - {str(e)}"
    
    def generate_structured_response(self, prompt: str, format_instructions: str) -> str:
        """Generate a structured response with specific formatting instructions."""
        enhanced_prompt = f"""
{prompt}

Please format your response according to these instructions:
{format_instructions}

Ensure your response is well-structured and follows the specified format exactly.
"""
        return self.generate_response(enhanced_prompt)


def get_available_models() -> List[str]:
    """Get list of available models from Ollama."""
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags")
        if response.status_code == 200:
            models = response.json().get("models", [])
            return [model["name"] for model in models]
        return []
    except Exception:
        return []


def create_llm(model_name: str = DEFAULT_MODEL) -> OllamaWrapper:
    """Create and return an OllamaWrapper instance."""
    return OllamaWrapper(model_name)
