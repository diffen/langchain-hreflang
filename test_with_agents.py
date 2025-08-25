#!/usr/bin/env python3
"""
Test langchain-hreflang tools with actual LangChain agents.

This script demonstrates how to use hreflang tools with different LLM providers.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_with_openai_agent():
    """Test hreflang tools with OpenAI LangChain agent."""
    try:
        from langchain_openai import ChatOpenAI
        from langchain.agents import initialize_agent, AgentType
        from langchain_hreflang import hreflang_tools
        
        print("🤖 Testing with OpenAI LangChain agent...")
        
        # Initialize OpenAI LLM
        llm = ChatOpenAI(temperature=0, model="gpt-3.5-turbo")
        
        # Create agent with hreflang tools
        agent = initialize_agent(
            hreflang_tools,
            llm,
            agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            verbose=True
        )
        
        # Test the agent
        result = agent.run("""
        Check my hreflang account status and limits.
        Then analyze the hreflang implementation for https://airbnb.com/
        and provide a summary of any issues found.
        """)
        
        print("✅ OpenAI Agent test successful!")
        print(f"Result: {result}")
        return True
        
    except ImportError:
        print("⚠️  langchain-openai not installed. Install with: uv add langchain-openai")
        return False
    except Exception as e:
        print(f"❌ OpenAI Agent test failed: {e}")
        return False

def test_with_anthropic_agent():
    """Test hreflang tools with Anthropic LangChain agent."""
    try:
        from langchain_anthropic import ChatAnthropic
        from langchain.agents import initialize_agent, AgentType
        from langchain_hreflang import hreflang_tools
        
        print("\n🤖 Testing with Anthropic LangChain agent...")
        
        # Initialize Anthropic LLM
        llm = ChatAnthropic(temperature=0, model="claude-3-haiku-20240307")
        
        # Create agent with hreflang tools
        agent = initialize_agent(
            hreflang_tools,
            llm,
            agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            verbose=True
        )
        
        # Test the agent
        result = agent.run("""
        Please check my hreflang account status first.
        Then test these URLs for hreflang implementation: 
        https://example.com/en/, https://example.com/es/
        """)
        
        print("✅ Anthropic Agent test successful!")
        print(f"Result: {result}")
        return True
        
    except ImportError:
        print("⚠️  langchain-anthropic not installed. Install with: uv add langchain-anthropic")
        return False
    except Exception as e:
        print(f"❌ Anthropic Agent test failed: {e}")
        return False

def test_with_crewai():
    """Test hreflang tools with CrewAI."""
    try:
        from crewai import Agent, Task, Crew
        from langchain_hreflang import hreflang_tools
        
        print("\n🚀 Testing with CrewAI...")
        
        # Create SEO specialist agent
        seo_agent = Agent(
            role="International SEO Specialist",
            goal="Analyze and optimize hreflang implementation for international websites",
            backstory="You are an expert in international SEO with deep knowledge of hreflang best practices. You help websites ensure proper language and regional targeting.",
            tools=hreflang_tools,
            verbose=True
        )
        
        # Create analysis task
        task = Task(
            description="""
            Perform a comprehensive hreflang analysis:
            1. Check my account status and limits
            2. Test the main language versions of https://airbnb.com/
            3. Identify any implementation issues
            4. Provide specific recommendations for improvement
            """,
            agent=seo_agent,
            expected_output="A detailed analysis report with findings and recommendations"
        )
        
        # Run the analysis
        crew = Crew(agents=[seo_agent], tasks=[task])
        result = crew.kickoff()
        
        print("✅ CrewAI test successful!")
        print(f"Result: {result}")
        return True
        
    except ImportError:
        print("⚠️  crewai not installed. Install with: uv add crewai")
        return False
    except Exception as e:
        print(f"❌ CrewAI test failed: {e}")
        return False

def main():
    """Run agent integration tests."""
    print("🚀 Testing langchain-hreflang with AI Agents")
    print("=" * 50)
    
    # Check for required API keys
    hreflang_key = os.getenv("HREFLANG_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")
    anthropic_key = os.getenv("ANTHROPIC_API_KEY")
    
    if not hreflang_key or hreflang_key == "your_hreflang_api_key_here":
        print("❌ No valid HREFLANG_API_KEY found!")
        print("Get your API key from: https://app.hreflang.org/")
        sys.exit(1)
        
    if not openai_key or openai_key == "your_openai_api_key_here":
        if not anthropic_key or anthropic_key == "your_anthropic_api_key_here":
            print("❌ No valid LLM API key found!")
            print("Add either OPENAI_API_KEY or ANTHROPIC_API_KEY to your .env file")
            sys.exit(1)
    
    print("✅ Required API keys found")
    
    # Run tests
    tests_passed = 0
    total_tests = 0
    
    if openai_key and openai_key != "your_openai_api_key_here":
        total_tests += 1
        if test_with_openai_agent():
            tests_passed += 1
    
    if anthropic_key and anthropic_key != "your_anthropic_api_key_here":
        total_tests += 1 
        if test_with_anthropic_agent():
            tests_passed += 1
            
    total_tests += 1
    if test_with_crewai():
        tests_passed += 1
    
    # Summary
    print("\n" + "=" * 50)
    print(f"🏆 Agent tests completed: {tests_passed}/{total_tests} passed")
    
    if tests_passed > 0:
        print("🎉 Your hreflang tools work great with AI agents!")
    else:
        print("⚠️  Agent tests failed. Check your API keys and dependencies.")

if __name__ == "__main__":
    main()