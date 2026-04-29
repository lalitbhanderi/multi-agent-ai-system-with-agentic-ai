# Multi-Agent AI System with Agno & Gemini

A sophisticated multi-agent system built using the **Agno** framework and **Google Gemini 2.5 Flash**, designed to automate research and professional content generation for landing pages.

## 📋 Overview

This project leverages the power of agentic AI to perform real-time internet research and high-quality copywriting. By orchestrating multiple specialized agents a **Researcher** and a **Writer** under a **Team Lead**, the system generates comprehensive, structured landing page content based on specific business titles.

## ✨ Features

- **Multi-Agent Orchestration**: Powered by the [Agno](https://github.com/agno-ai/agno) framework for seamless agent teamwork.
- **State-of-the-Art LLM**: Utilizes `gemini-2.5-flash` for intelligent, fast, and cost-effective execution.
- **Real-Time Web Research**: Integrated with [Tavily Search](https://tavily.com/) to gather up-to-date factual information.
- **Structured Content Delivery**: Automatically generates landing page sections (Headline, Solution, Tech Stack, FAQs, etc.) with strict formatting and character limit rules.
- **Robust Execution**: Includes a built-in retry mechanism to handle potential API transient failures.

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- A Google AI Studio API Key ([Get one here](https://aistudio.google.com/))
- A Tavily API Key ([Get one here](https://tavily.com/))

### Installation Steps

#### 1. Clone the Repository
```bash
git clone <repository-url>
cd multi-agent-ai-system-with-agentic-ai
```

#### 2. Create and Activate Virtual Environment
```bash
# Create venv
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
pip install agno==2.5.7 google-genai==1.49.0 tavily-python==0.7.23 python-dotenv
```

#### 4. Configure Environment Variables
Create a `.env` file in the project root:
```bash
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

### 5. Run the Application
```bash
python generate.py
```

## 🔧 How It Works: The Agent Team

The system employs a collaborative workflow between three distinct entities defined in `generate.py`:

1.  **🔍 Researcher Agent**: 
    - **Role**: Searches the internet careully using TavilyTools.
    - **Goal**: Gathers factual info, provides sources, and returns structured research notes.
2.  **✍️ Writer Agent**: 
    - **Role**: Professional copywriter.
    - **Goal**: Transforms research data into engaging articles while strictly avoiding hallucinations.
3.  **🏢 Team Lead**: 
    - **Role**: Orchestrator.
    - **Goal**: Coordinates the researcher and writer, ensuring the final output adheres to the specified landing page sequence and formatting rules.

## 📝 Landing Page Structure

The system generates content for 12 critical sections, including:
1. Main Headline
2. Hero Sub-headline
3. Service Highlights
4. Problems Addressed
5. Solution Overview
6. Services Offered
7. Solutions Built
8. Specific Use Cases
9. Production Approach
10. Why Choose Us
11. Technology Stack
12. FAQs

## 📦 Project Structure

```
.
├── generate.py        # Core logic & agent definitions
├── .env               # Private API keys (not committed)
├── .env.example       # Template for environment variables
├── requirements.txt   # List of dependencies
└── README.md          # Documentation
```

## 🔐 Security Notes
- Never commit your `.env` file containing secrets.
- Ensure `tavily` and `gemini` keys are kept confidential.

## 📚 Resources
- [Agno Documentation](https://docs.agno.com/)
- [Google Gemini API Docs](https://ai.google.dev/docs)
- [Tavily Search API](https://docs.tavily.com/)

---

**Built with Agentic AI Power 🤖⚡**
