#!/usr/bin/env python3
"""
ai_brain.py — AI Brain using Ollama
Handles conversations with memory support
"""

import requests
from persona_ai.utils.logger import logger
from persona_ai.utils.errors import AIConnectionError

class AIBrain:
    """AI conversations using Ollama"""
    
    def __init__(self, name="Persona", personality="helpful, creative, and empathetic", model="mistral"):
        """Initialize AI brain"""
        self.name = name
        self.personality = personality
        self.model = model
        self.conversation_history = []
        self.ollama_url = "http://localhost:11434/api/generate"
        self.memories = ""
        
        logger.info(f"AI Brain initialized: {name}")
    
    def get_system_prompt(self):
        """Create system prompt with memory"""
        base_prompt = f"""You are {self.name}, a {self.personality} AI assistant.
Keep your responses SHORT and CONCISE (1-2 sentences max).
You are speaking, not writing, so be natural and conversational.
Avoid using special characters or complex formatting."""
        
        if self.memories:
            base_prompt += f"\n\n{self.memories}"
        
        return base_prompt
    
    def set_memories(self, memories_text):
        """Set user memories for context"""
        self.memories = memories_text
    
    def chat(self, user_message):
        """Send message to Ollama and get response"""
        try:
            logger.info(f"User message: {user_message}")
            
            self.conversation_history.append({
                "role": "user",
                "content": user_message
            })
            
            messages_text = self.get_system_prompt() + "\n\n"
            for msg in self.conversation_history:
                if msg["role"] == "user":
                    messages_text += f"User: {msg['content']}\n"
                else:
                    messages_text += f"Assistant: {msg['content']}\n"
            
            messages_text += "Assistant: "
            
            response = requests.post(
                self.ollama_url,
                json={
                    "model": self.model,
                    "prompt": messages_text,
                    "stream": False,
                },
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                ai_message = result.get("response", "").strip()
                
                self.conversation_history.append({
                    "role": "assistant",
                    "content": ai_message
                })
                
                logger.info(f"AI response: {ai_message}")
                return ai_message
            else:
                raise AIConnectionError("Ollama not responding")
            
        except requests.exceptions.ConnectionError:
            logger.error("Cannot connect to Ollama")
            raise AIConnectionError("Ollama is not running. Please run 'ollama serve' in another terminal.")
        except Exception as e:
            logger.error(f"AI Error: {e}")
            raise
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
        logger.info("Conversation history cleared")
