# Voice AI Assistant

A modular voice-powered AI assistant built with LangChain, Chroma vector store, and local LLM inference using Ollama.

## Features

- 🎙️ **Voice Interaction**: Speech-to-text input and text-to-speech output
- 🧠 **RAG (Retrieval-Augmented Generation)**: Context-aware responses using vector similarity search
- 💾 **Persistent Memory**: Chroma vector database for storing and retrieving knowledge
- 🔧 **Modular Architecture**: Clean separation of concerns for easy maintenance and extension
- 🚀 **Local LLM**: Uses Ollama with TinyLlama for privacy-focused inference

## Project Structure

```
voice_ai_assistant/
│
├── app.py                      # Main entry point
├── core/
│   ├── __init__.py
│   ├── config.py               # Configuration constants
│   ├── speech.py               # Speech recognition & TTS
│   ├── llm_chain.py            # LangChain & Chroma setup
│   └── memory.py               # Document management
├── knowledge/
│   └── intro.txt               # Seed knowledge base
├── requirements.txt
├── .env
└── README.md
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd voice_ai_assistant
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirement.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the root directory:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

5. **Install and run Ollama**:
   - Download Ollama from [ollama.ai](https://ollama.ai)
   - Install the TinyLlama model:
     ```bash
     ollama pull tinyllama
     ```

## Usage

1. **Run the assistant**:
   ```bash
   python app.py
   ```

2. **Voice Commands**:
   - Speak naturally to ask questions
   - Say "add doc" or "add note" followed by text to store new information
   - Say "exit", "quit", "bye", or "goodbye" to end the session

3. **Text Input**:
   - If microphone is not available, you can type queries instead

## Architecture

### Core Modules

- **`config.py`**: Centralized configuration management
- **`speech.py`**: Handles speech recognition and text-to-speech
- **`llm_chain.py`**: Manages LangChain components and vector store
- **`memory.py`**: Document management and vector store operations

### Key Components

- **SpeechHandler**: Manages voice input/output
- **LLMChainManager**: Orchestrates LangChain components
- **MemoryManager**: Handles document storage and retrieval
- **VoiceAIAssistant**: Main application class

## Configuration

Edit `core/config.py` to customize:

- Vector store settings (persist directory, collection name)
- Model parameters (temperature, top-k retrieval)
- Speech recognition settings (timeout, phrase limits)
- Text processing (chunk size, overlap)

## Adding Knowledge

1. **Via Voice**: Say "add doc" followed by your text
2. **Via File**: Place text files in the `knowledge/` directory
3. **Programmatically**: Use the `MemoryManager.add_text_to_vectorstore()` method

## Dependencies

- **LangChain**: LLM orchestration and RAG
- **Chroma**: Vector database for similarity search
- **Ollama**: Local LLM inference
- **SpeechRecognition**: Voice input processing
- **pyttsx3**: Text-to-speech output
- **HuggingFace**: Embeddings for text vectorization

## Troubleshooting

### Microphone Issues
- Ensure PyAudio is properly installed
- Check microphone permissions
- The app will fallback to text input if microphone is unavailable

### Ollama Issues
- Ensure Ollama is running: `ollama serve`
- Verify TinyLlama is installed: `ollama list`
- Check if the model is accessible: `ollama run tinyllama`

### Vector Store Issues
- The database will be created automatically on first run
- Check file permissions for the `chroma_db` directory
- Delete `chroma_db` to reset the knowledge base

## License

This project is for educational and personal use.

## Contributing

Feel free to submit issues and enhancement requests!
