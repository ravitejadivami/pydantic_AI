# Pydantic AI Projects

This repository contains two AI-powered applications built with Pydantic AI and Gemini models:

1. **E-commerce Assistant** - Web-based shopping cart management
2. **Research Agent** - Command-line research assistant with web search capabilities

## 🛍️ E-commerce Assistant

A web-based e-commerce application with an AI-powered shopping assistant that helps users manage their shopping cart through natural language conversations.

### Features

- **Interactive Web Interface**: Clean, responsive UI built with FastHTML
- **AI Shopping Assistant**: Natural language cart management using Gemini 2.5 Flash
- **Cart Management**: Add, remove, and modify products with quantities and colors
- **Real-time Chat**: Dynamic conversation interface with the AI assistant
- **Product Validation**: Smart product recognition and cart operations
- **Session Management**: Persistent cart state during user session

### Technology Stack

- **Backend**: FastHTML, Pydantic AI
- **AI Model**: Google Gemini 2.5 Flash
- **Monitoring**: Logfire integration
- **Environment**: Python with asyncio support

### Key Components

- `app.py`: FastHTML web application with routes and UI
- `agent.py`: Pydantic AI agent for cart management and product operations

### Usage

```bash
# Navigate to E-commerce directory
cd E-commerce

# Run the web application
python app.py
```

Access the application at the provided local URL to interact with the shopping assistant.

## 🔍 Research Agent

A command-line research assistant that can search the web and provide comprehensive answers to research questions.

### Features

- **Multi-source Search**: Wikipedia API and DuckDuckGo search integration
- **Real-time Information**: Current date/time awareness
- **Conversational Interface**: Command-line chat with conversation history
- **Comprehensive Results**: Aggregated search results with summaries
- **Error Handling**: Robust error management for network operations

### Technology Stack

- **Backend**: Pydantic AI, asyncio
- **AI Model**: Google Gemini 2.0 Flash
- **Search APIs**: Wikipedia API, DuckDuckGo (via ddgs)
- **HTTP Client**: httpx for async requests
- **Monitoring**: Logfire integration

### Key Components

- `app.py`: Main application with conversation loop
- `tools.py`: Search tools (web_search, duck_search, get_date_time)

### Available Tools

1. **web_search**: Wikipedia-based search for encyclopedic information
2. **duck_search**: DuckDuckGo search for current web content
3. **get_date_time**: Current date and time information

### Usage

```bash
# Navigate to Research-AI directory
cd Research-AI

# Run the research assistant
python app.py
```

Type your research questions and the agent will search multiple sources to provide comprehensive answers.

## 🚀 Setup & Installation

### Prerequisites

- Python 3.8+
- Google API Key (Gemini)

### Dependencies

Install the required packages:

```bash
pip install pydantic-ai fasthtml httpx python-dotenv logfire duckduckgo-search
```

### Environment Configuration

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

### Google API Key Setup

1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Create a new API key
3. Copy the key (should start with "AIza")
4. Add it to your `.env` file

## 📁 Project Structure

```
pydantic_AI/
├── README.md
├── E-commerce/
│   ├── app.py          # FastHTML web application
│   ├── agent.py        # Shopping cart AI agent
│   └── __pycache__/
├── Research-AI/
│   ├── app.py          # Research assistant main app
│   ├── tools.py        # Search and utility tools
│   └── __pycache__/
└── .env                # Environment variables (create this)
```

## 🔧 Configuration

### E-commerce Agent Configuration

- **Model**: Gemini 2.5 Flash
- **System Prompt**: Specialized for e-commerce cart management
- **Features**: Product addition/removal, cart queries, availability checks
- **Restrictions**: Focused on shopping-related topics only

### Research Agent Configuration

- **Model**: Gemini 2.0 Flash
- **Tools**: Web search, DuckDuckGo search, date/time
- **Search Limits**: 3 results per query for optimal response time
- **Timeout**: 10 seconds for web requests

## 🌟 Features Comparison

| Feature   | E-commerce Assistant     | Research Agent       |
| --------- | ------------------------ | -------------------- |
| Interface | Web (FastHTML)           | Command Line         |
| AI Model  | Gemini 2.5 Flash         | Gemini 2.0 Flash     |
| Purpose   | Shopping cart management | Web research         |
| Tools     | Cart operations          | Web/Wikipedia search |
| Session   | Web session              | Conversation history |
| Output    | HTML interface           | Text responses       |

## 🐛 Troubleshooting

### Common Issues

1. **API Key Errors**: Ensure your Google API key starts with "AIza" and is properly set in `.env`
2. **Import Errors**: Install all dependencies using pip
3. **Network Issues**: Check internet connection for search functionality
4. **Port Conflicts**: E-commerce app may need different port if 8000 is occupied

### Error Messages

- "GOOGLE_API_KEY not found": Create `.env` file with valid API key
- "Invalid Google API key format": Ensure key starts with "AIza"
- "No results found": Network issue or search term too specific

## 📝 Usage Examples

### E-commerce Assistant

```
User: "Add 2 red t-shirts to my cart"
AI: "I've added 2 red t-shirts to your cart!"

User: "What's in my cart?"
AI: "Your cart contains: 2 red t-shirts"

User: "Remove 1 t-shirt"
AI: "I've removed 1 t-shirt. You now have 1 red t-shirt in your cart."
```

### Research Agent

```
You: What's the latest news about AI?
AI: Based on current sources, here are recent AI developments...

You: When was Python created?
AI: According to Wikipedia, Python was created by Guido van Rossum and first released in 1991...
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test both applications
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🔗 Resources

- [Pydantic AI Documentation](https://ai.pydantic.dev/)
- [FastHTML Documentation](https://fasthtml.dev/)
- [Google Gemini API](https://ai.google.dev/)
- [Logfire Monitoring](https://logfire.pydantic.dev/)
