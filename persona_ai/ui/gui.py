#!/usr/bin/env python3
"""
gui.py — Main GUI Application (Colorful & Modern)
Beautiful interface for Persona AI with Database
"""

import PySimpleGUI as sg
import json
from persona_ai.core.ai_brain import AIBrain
from persona_ai.core.voice_input import VoiceInput
from persona_ai.core.voice_output import VoiceOutput
from persona_ai.database.db import DatabaseManager
from persona_ai.config.settings import config
from persona_ai.utils.logger import logger

class PersonaAIGUI:
    """Main GUI Application"""
    
    def __init__(self, config_obj):
        """Initialize GUI"""
        self.config = config_obj
        self.logger = logger
        
        sg.theme("DarkGrey13")
        
        # Initialize database
        self.db = DatabaseManager()
        
        self.voice_in = VoiceInput(model_size="base")
        self.voice_out = VoiceOutput()
        self.brain = AIBrain(
            name=self.config.get("ai.name"),
            personality=self.config.get("ai.personality"),
            model=self.config.get("ai.model")
        )
        
        # Get memories from database
        memories_text = self.db.get_memories_text()
        self.brain.set_memories(memories_text)
        
        self.last_response = ""
        
        logger.info("GUI initialized successfully with database")
    
    def create_chat_tab(self):
        """Create chat tab"""
        return [
            [sg.Text("💬 Chat with Persona", font=("Arial", 16, "bold"), text_color="#6366f1")],
            [sg.Text("_" * 120)],
            
            [sg.Text("Status:", font=("Arial", 10, "bold")), 
             sg.Text("Ready", size=(50, 1), key="STATUS", font=("Arial", 10), text_color="#10b981")],
            
            [sg.Text("_" * 120)],
            
            [sg.Multiline(
                size=(120, 16), 
                key="CONVERSATION", 
                disabled=True,
                font=("Courier", 9),
                background_color="#0f172a",
                text_color="#e2e8f0"
            )],
            
            [sg.Text("Your Message:", font=("Arial", 11, "bold"))],
            [sg.InputText(size=(90, 1), key="USER_INPUT", font=("Arial", 10))],
            
            [
                sg.Button("📤 Send", size=(14, 1), font=("Arial", 10), button_color=("#ffffff", "#6366f1")),
                sg.Button("🎤 Record", size=(14, 1), font=("Arial", 10), button_color=("#ffffff", "#8b5cf6")),
                sg.Button("🔊 Speak", size=(14, 1), font=("Arial", 10), button_color=("#ffffff", "#ec4899")),
                sg.Button("🧹 Clear", size=(14, 1), font=("Arial", 10), button_color=("#ffffff", "#6366f1")),
            ],
        ]
    
    def create_memory_tab(self):
        """Create memory tab"""
        return [
            [sg.Text("💾 Memory Management", font=("Arial", 16, "bold"), text_color="#6366f1")],
            [sg.Text("_" * 120)],
            
            [sg.Text("Add a Memory:", font=("Arial", 11, "bold"))],
            [sg.InputText(size=(90, 1), key="MEMORY_INPUT", font=("Arial", 10))],
            [
                sg.Button("➕ Add Memory", size=(15, 1), font=("Arial", 10), button_color=("#ffffff", "#10b981")),
                sg.Button("🔄 Refresh", size=(15, 1), font=("Arial", 10), button_color=("#ffffff", "#6366f1")),
                sg.Button("🗑️ Clear All", size=(15, 1), font=("Arial", 10), button_color=("#ffffff", "#ef4444")),
            ],
            
            [sg.Text("_" * 120)],
            [sg.Text("Your Memories:", font=("Arial", 11, "bold"))],
            [sg.Multiline(
                self.db.get_memories_text(),
                size=(120, 16), 
                key="MEMORIES_DISPLAY", 
                disabled=True,
                font=("Courier", 9),
                background_color="#0f172a",
                text_color="#10b981"
            )],
        ]
    
    def create_settings_tab(self):
        """Create settings tab"""
        return [
            [sg.Text("⚙️ Settings", font=("Arial", 16, "bold"), text_color="#6366f1")],
            [sg.Text("_" * 120)],
            
            [sg.Text("AI Configuration:", font=("Arial", 12, "bold"), text_color="#8b5cf6")],
            [sg.Text("AI Name:", font=("Arial", 10)), 
             sg.InputText(self.config.get("ai.name"), size=(40, 1), key="AI_NAME", font=("Arial", 10))],
            [sg.Text("Personality:", font=("Arial", 10)), 
             sg.InputText(self.config.get("ai.personality"), size=(70, 1), key="AI_PERSONALITY", font=("Arial", 10))],
            
            [sg.Text("_" * 120)],
            [sg.Text("Features:", font=("Arial", 12, "bold"), text_color="#8b5cf6")],
            [sg.Checkbox("Enable Memory", self.config.get("features.memory_enabled"), key="MEMORY_ENABLED")],
            [sg.Checkbox("Enable Reminders (coming soon)", self.config.get("features.reminders_enabled"), key="REMINDERS_ENABLED", disabled=True)],
            [sg.Checkbox("Enable Auto-Start", self.config.get("features.auto_start_enabled"), key="AUTO_START")],
            
            [sg.Text("_" * 120)],
            [
                sg.Button("💾 Save Settings", size=(15, 1), font=("Arial", 10), button_color=("#ffffff", "#10b981")),
                sg.Button("🔄 Reset", size=(15, 1), font=("Arial", 10), button_color=("#ffffff", "#ef4444")),
                sg.Button("💾 Backup DB", size=(15, 1), font=("Arial", 10), button_color=("#ffffff", "#f59e0b")),
            ],
            
            [sg.Text("_" * 120)],
            [sg.Text("Status:", font=("Arial", 10, "bold")), 
             sg.Text("Settings loaded", key="SETTINGS_STATUS", font=("Arial", 10), text_color="#10b981")],
        ]
    
    def run(self):
        """Run the application"""
        layout = [
            [sg.Text("🤖 Persona AI - Personal Assistant", 
                    size=(120, 1), 
                    font=("Arial", 22, "bold"), 
                    text_color="#6366f1",
                    background_color="#0f172a")],
            [sg.Text("_" * 120)],
            
            [sg.TabGroup([
                [sg.Tab("Chat", self.create_chat_tab(), key="CHAT_TAB")],
                [sg.Tab("Memory", self.create_memory_tab(), key="MEMORY_TAB")],
                [sg.Tab("Settings", self.create_settings_tab(), key="SETTINGS_TAB")],
            ], key="TABGROUP")],
            
            [sg.Text("_" * 120)],
            [sg.Button("❌ Exit", size=(14, 1), font=("Arial", 10), button_color=("#ffffff", "#ef4444"))],
        ]
        
        window = sg.Window(
            "Persona AI",
            layout,
            finalize=True,
            size=(1200, 900),
            background_color="#0f172a"
        )
        
        logger.info("GUI window opened")
        
        while True:
            event, values = window.read(timeout=100)
            
            if event == sg.WINDOW_CLOSED or event == "❌ Exit":
                break
            
            if event == "📤 Send":
                user_text = values["USER_INPUT"].strip()
                
                if not user_text:
                    window["STATUS"].update("⚠️ Please enter a message", text_color="#f59e0b")
                    continue
                
                window["STATUS"].update("🤔 Thinking...", text_color="#f59e0b")
                window.refresh()
                
                try:
                    ai_response = self.brain.chat(user_text)
                    self.last_response = ai_response
                    
                    # Save to database
                    self.db.add_conversation(user_text, ai_response)
                    
                    window["CONVERSATION"].print(f"You: {user_text}")
                    window["CONVERSATION"].print(f"Persona: {ai_response}")
                    window["CONVERSATION"].print("-" * 60)
                    
                    window["USER_INPUT"].update("")
                    window["STATUS"].update("✅ Ready", text_color="#10b981")
                    
                except Exception as e:
                    window["STATUS"].update(f"❌ Error: {str(e)[:40]}", text_color="#ef4444")
                    logger.error(f"Chat error: {e}")
            
            elif event == "🎤 Record":
                window["STATUS"].update("🎤 Recording... (speak now)", text_color="#f59e0b")
                window.refresh()
                
                try:
                    user_text = self.voice_in.listen_and_transcribe(duration_seconds=5)
                    window["USER_INPUT"].update(user_text)
                    window["STATUS"].update("✅ Voice recorded", text_color="#10b981")
                    window["CONVERSATION"].print(f"[Voice] You: {user_text}")
                    
                except Exception as e:
                    window["STATUS"].update(f"❌ Recording error", text_color="#ef4444")
                    logger.error(f"Recording error: {e}")
            
            elif event == "🔊 Speak":
                if self.last_response:
                    window["STATUS"].update("🔊 Speaking...", text_color="#f59e0b")
                    window.refresh()
                    
                    try:
                        self.voice_out.speak(self.last_response, output_file="response.mp3")
                        window["STATUS"].update("✅ Finished speaking", text_color="#10b981")
                        
                    except Exception as e:
                        window["STATUS"].update(f"❌ Speech error", text_color="#ef4444")
                        logger.error(f"Speech error: {e}")
                else:
                    window["STATUS"].update("⚠️ No response to speak", text_color="#f59e0b")
            
            elif event == "🧹 Clear":
                window["CONVERSATION"].update("")
                window["STATUS"].update("✅ Cleared", text_color="#10b981")
            
            if event == "➕ Add Memory":
                memory_text = values["MEMORY_INPUT"].strip()
                
                if memory_text:
                    try:
                        self.db.add_memory(memory_text, "general")
                        window["MEMORY_INPUT"].update("")
                        window["MEMORIES_DISPLAY"].update(self.db.get_memories_text())
                        self.brain.set_memories(self.db.get_memories_text())
                        window["STATUS"].update("✅ Memory added", text_color="#10b981")
                    except Exception as e:
                        logger.error(f"Memory error: {e}")
                else:
                    window["STATUS"].update("⚠️ Please enter a memory", text_color="#f59e0b")
            
            elif event == "🔄 Refresh":
                window["MEMORIES_DISPLAY"].update(self.db.get_memories_text())
                window["STATUS"].update("✅ Refreshed", text_color="#10b981")
            
            elif event == "🗑️ Clear All":
                # Get all memories and delete them
                memories = self.db.get_all_memories()
                for mem in memories:
                    self.db.delete_memory(mem.id)
                window["MEMORIES_DISPLAY"].update("No memories stored yet.")
                self.brain.set_memories("")
                window["STATUS"].update("⚠️ All memories cleared", text_color="#f59e0b")
            
            if event == "💾 Save Settings":
                try:
                    self.config.set("ai.name", values["AI_NAME"])
                    self.config.set("ai.personality", values["AI_PERSONALITY"])
                    self.config.set("features.memory_enabled", values["MEMORY_ENABLED"])
                    self.config.set("features.auto_start_enabled", values["AUTO_START"])
                    
                    self.brain.name = values["AI_NAME"]
                    self.brain.personality = values["AI_PERSONALITY"]
                    
                    window["SETTINGS_STATUS"].update("✅ Settings saved!", text_color="#10b981")
                    window["STATUS"].update("✅ Settings updated", text_color="#10b981")
                    logger.info("Settings saved")
                except Exception as e:
                    logger.error(f"Settings error: {e}")
            
            elif event == "🔄 Reset":
                self.config.reset_to_default()
                window["AI_NAME"].update(self.config.get("ai.name"))
                window["AI_PERSONALITY"].update(self.config.get("ai.personality"))
                window["SETTINGS_STATUS"].update("✅ Reset to defaults", text_color="#10b981")
                logger.info("Settings reset")
            
            elif event == "💾 Backup DB":
                try:
                    backup_path = self.db.backup()
                    window["SETTINGS_STATUS"].update(f"✅ Backup saved!", text_color="#10b981")
                    window["STATUS"].update("✅ Database backed up", text_color="#10b981")
                except Exception as e:
                    window["SETTINGS_STATUS"].update(f"❌ Backup failed", text_color="#ef4444")
                    logger.error(f"Backup error: {e}")
        
        # Close database
        self.db.close()
        window.close()
        logger.info("GUI closed")
