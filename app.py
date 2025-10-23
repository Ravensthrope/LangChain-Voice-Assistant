"""
Voice-powered AI Assistant - Main Entry Point
Modularized version of the original main.py
"""

import os
import sys
from core.config import OPENAI_API_KEY
from core.speech import SpeechHandler
from core.llm_chain import LLMChainManager


class VoiceAIAssistant:
    """Main application class for the Voice AI Assistant"""
    
    def __init__(self):
        """Initialize the assistant components"""
        self.speech_handler = SpeechHandler()
        self.llm_manager = LLMChainManager()
        self.vectordb = None
        self.qa_chain = None
        self.memory_manager = None
    
    def initialize(self):
        """Initialize all components"""
        print("Initializing Voice AI Assistant...")
        self.vectordb, self.qa_chain, self.memory_manager = self.llm_manager.initialize()
        print("Assistant ready!")
    
    def chat_loop(self):
        """Main chat loop for user interaction"""
        print("Assistant ready. Say 'exit' to stop. Say 'add doc' to add a short note to memory.")
        self.speech_handler.speak("Hello, I am your assistant. How can I help you today?")

        while True:
            query = self.speech_handler.listen()
            if not query:
                continue

            qlower = query.strip().lower()
            if qlower in ("exit", "quit", "bye", "goodbye"):
                self.speech_handler.speak("Goodbye. See you later.")
                print("Exiting.")
                break

            if qlower.startswith("add doc") or qlower.startswith("add note"):
                self._handle_add_document(query)
                continue

            # Process the query
            self._process_query(query)
    
    def _handle_add_document(self, query):
        """Handle adding documents to memory"""
        content = query.split(" ", 2)
        if len(content) >= 3:
            note = content[2]
        else:
            note = input("Paste the text you want to add: ")
        
        self.memory_manager.add_text_to_vectorstore(
            note, 
            metadata={"source": "user_note"}
        )
        self.speech_handler.speak("I saved that note.")
    
    def _process_query(self, query):
        """Process user query and generate response"""
        try:
            result = self.qa_chain({"question": query})
            answer = result.get("answer") or result.get("result") or str(result)
            print(f"Generated response: {answer}")
        except Exception as e:
            print("Error calling chain:", e)
            answer = "Sorry, I encountered an error while processing your question."

        print("Assistant:", answer)
        # Speak response asynchronously
        self.speech_handler.speak_async(answer)
    
    def run(self):
        """Run the assistant application"""
        try:
            self.initialize()
            self.chat_loop()
        except KeyboardInterrupt:
            print("Interrupted. Saving DB...")
            if self.vectordb:
                self.vectordb.persist()
            print("Bye.")


def main():
    """Main entry point"""
    if OPENAI_API_KEY is None:
        print("Please set OPENAI_API_KEY environment variable (OpenAI) and rerun.")
        sys.exit(1)

    assistant = VoiceAIAssistant()
    assistant.run()


if __name__ == "__main__":
    main()
