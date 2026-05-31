#!/usr/bin/env python3
"""
memory.py — Memory System
Stores and retrieves user memories
"""

import json
import os
from datetime import datetime
from persona_ai.utils.logger import logger
from persona_ai.utils.errors import MemoryError

class Memory:
    """Handles storing and retrieving memories"""
    
    def __init__(self, memory_file="data/memory.json"):
        """Initialize memory system"""
        self.memory_file = memory_file
        os.makedirs(os.path.dirname(memory_file), exist_ok=True)
        
        if not os.path.exists(memory_file):
            self.memories = []
            self.save()
            logger.info("New memory file created")
        else:
            self.load()
            logger.info(f"Loaded {len(self.memories)} memories")
    
    def add_memory(self, memory_text, category="general"):
        """Add a new memory"""
        try:
            memory_entry = {
                "id": len(self.memories) + 1,
                "text": memory_text,
                "category": category,
                "timestamp": datetime.now().isoformat()
            }
            
            self.memories.append(memory_entry)
            self.save()
            
            logger.info(f"Memory added: {memory_text}")
            return memory_entry
            
        except Exception as e:
            logger.error(f"Memory add error: {e}")
            raise MemoryError(f"Failed to add memory: {e}")
    
    def get_all_memories(self):
        """Get all memories as text for AI context"""
        if not self.memories:
            return "No memories stored yet."
        
        memories_text = "Here are things to remember about the user:\n"
        for mem in self.memories:
            memories_text += f"- {mem['text']}\n"
        
        return memories_text
    
    def search_memory(self, keyword):
        """Search for memories containing a keyword"""
        results = []
        keyword_lower = keyword.lower()
        
        for mem in self.memories:
            if keyword_lower in mem['text'].lower():
                results.append(mem)
        
        logger.info(f"Memory search: '{keyword}' found {len(results)} results")
        return results
    
    def delete_memory(self, memory_id):
        """Delete a memory by ID"""
        try:
            self.memories = [m for m in self.memories if m['id'] != memory_id]
            self.save()
            logger.info(f"Memory deleted: {memory_id}")
        except Exception as e:
            logger.error(f"Memory delete error: {e}")
            raise MemoryError(f"Failed to delete memory: {e}")
    
    def save(self):
        """Save memories to file"""
        with open(self.memory_file, "w") as f:
            json.dump(self.memories, f, indent=2)
    
    def load(self):
        """Load memories from file"""
        with open(self.memory_file, "r") as f:
            self.memories = json.load(f)
    
    def clear_all(self):
        """Clear all memories"""
        self.memories = []
        self.save()
        logger.warning("All memories cleared!")
