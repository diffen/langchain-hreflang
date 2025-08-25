# Langchain-Hreflang Examples

This directory contains comprehensive examples showing how to use `langchain-hreflang` tools with different AI agent frameworks.

## 🚀 Quick Start

1. **Install the package:**
   ```bash
   pip install langchain-hreflang
   ```

2. **Set up API keys:**
   ```bash
   # Required: Get free API key from https://app.hreflang.org/
   export HREFLANG_API_KEY="your_hreflang_api_key"
   
   # Required: Get API key for your preferred LLM
   export OPENAI_API_KEY="your_openai_api_key"
   # OR
   export ANTHROPIC_API_KEY="your_anthropic_api_key"
   ```

3. **Run any example:**
   ```bash
   python examples/langchain_example.py
   python examples/langgraph_example.py
   python examples/crewai_example.py
   ```

## 📁 Available Examples

### 1. LangChain Agent (`langchain_example.py`)
**Best for:** Traditional agent workflows and getting started

**Features:**
- ✅ Single website analysis
- ✅ Multi-website comparison
- ✅ Sitemap auditing
- ✅ Interactive SEO consultation

**Installation:**
```bash
pip install langchain-openai  # or your preferred LLM provider
python langchain_example.py
```

**What it demonstrates:**
- Basic agent setup with hreflang tools
- Different analysis workflows
- Interactive agent conversations
- Error handling and best practices

---

### 2. LangGraph Agent (`langgraph_example.py`)
**Best for:** Advanced workflows with state management and complex logic

**Features:**
- ✅ Modern ReAct agents
- ✅ Multi-step workflows with state
- ✅ Streaming analysis
- ✅ Advanced error handling

**Installation:**
```bash
pip install langgraph langchain-openai
python langgraph_example.py
```

**What it demonstrates:**
- LangGraph ReAct agents (simple)
- Custom workflow graphs (advanced)
- Streaming responses for real-time updates
- State management across analysis steps

---

### 3. CrewAI Multi-Agent (`crewai_example.py`)
**Best for:** Complex analyses requiring multiple specialized agents

**Features:**
- ✅ Multi-agent collaboration
- ✅ Specialized SEO roles (Specialist, Auditor, Manager)
- ✅ Competitive analysis
- ✅ Enterprise-level audits

**Installation:**
```bash
pip install crewai
python crewai_example.py
```

**What it demonstrates:**
- Multiple agents working together
- Role-based specialization
- Complex multi-phase analysis workflows
- Enterprise-scale SEO auditing

## 🛠️ Example Use Cases

### Basic SEO Analysis
Perfect for testing a single website:
```python
from langchain_hreflang import test_hreflang_urls
result = test_hreflang_urls.run("https://example.com")
```

### AI-Powered Analysis
Get intelligent insights and recommendations:
```python
# LangChain approach
agent = initialize_agent(hreflang_tools, llm, ...)
result = agent.run("Analyze hreflang for airbnb.com and provide recommendations")

# CrewAI approach  
crew = Crew(agents=[seo_specialist], tasks=[analysis_task])
result = crew.kickoff()
```

### Enterprise Audits
Comprehensive analysis for large websites:
- Multi-phase discovery and analysis
- Technical debt assessment
- Strategic roadmaps and ROI analysis
- Competitive benchmarking

## 🎯 Choosing the Right Framework

| Framework | Best For | Complexity | Learning Curve |
|-----------|----------|------------|----------------|
| **LangChain** | Getting started, simple workflows | Low | Easy |
| **LangGraph** | Advanced workflows, state management | Medium | Moderate |
| **CrewAI** | Team collaboration, role specialization | High | Moderate |

## 🔧 Configuration Options

### Environment Variables
```bash
# Required
HREFLANG_API_KEY="your_hreflang_key"

# Choose one LLM provider
OPENAI_API_KEY="your_openai_key"
ANTHROPIC_API_KEY="your_anthropic_key"  
GOOGLE_API_KEY="your_google_key"
```

### Advanced Configuration
```python
# Custom LLM settings
llm = ChatOpenAI(
    model="gpt-4",           # Use GPT-4 for better analysis
    temperature=0,           # Deterministic responses
    max_tokens=2000         # Longer responses
)

# Agent configuration
agent = initialize_agent(
    tools=hreflang_tools,
    llm=llm,
    verbose=True,            # See agent reasoning
    max_iterations=10,       # More complex analysis
    handle_parsing_errors=True
)
```

## 📊 Sample Analysis Output

```
Hreflang Test Results (Test ID: abc123...)
Total URLs tested: 1

URL: https://airbnb.com/
  Self-declared language: en
  Hreflang links found: 15
    en: https://airbnb.com/
    es: https://es.airbnb.com/
    fr: https://fr.airbnb.com/
    de: https://de.airbnb.com/
    ...

Issues Found:
  ⚠️  Missing return link from DE to EN version
  ❌  https://airbnb.com/it/ returns 404 error

Recommendations:
- Fix broken Italian version link
- Add missing bidirectional hreflang links
- Consider adding more regional variations
```

## 🚨 Common Issues & Solutions

### API Key Issues
```
❌ HREFLANG_API_KEY environment variable is required
```
**Solution:** Get your free API key from [hreflang.org](https://app.hreflang.org/)

### Import Errors
```
❌ No module named 'crewai'
```
**Solution:** Install the required framework: `pip install crewai`

### Rate Limits
```
❌ API rate limit exceeded
```
**Solution:** Check your account limits with the `check_hreflang_account_status` tool

## 📈 Next Steps

1. **Start Simple:** Try the LangChain example first
2. **Scale Up:** Move to CrewAI for complex analyses  
3. **Customize:** Modify examples for your specific needs
4. **Integrate:** Add hreflang analysis to your existing SEO workflows

## 🤝 Contributing

Found an issue or have an improvement? Please open an issue or submit a pull request!

## 📜 License

These examples are part of the langchain-hreflang package and are available under the MIT License.