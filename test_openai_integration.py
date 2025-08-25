#!/usr/bin/env python3
"""
Test langchain-hreflang tools with OpenAI LangChain agents.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_tools_structure():
    """Test that the tools are properly structured for LangChain."""
    try:
        from langchain_hreflang import hreflang_tools
        
        print("🔍 Testing tool structure...")
        print(f"✅ Found {len(hreflang_tools)} hreflang tools")
        
        for tool in hreflang_tools:
            print(f"  - {tool.name}: {tool.description[:50]}...")
            
        return True
        
    except Exception as e:
        print(f"❌ Tool structure test failed: {e}")
        return False

def test_openai_agent_setup():
    """Test setting up an OpenAI agent with hreflang tools."""
    try:
        from langchain_openai import ChatOpenAI
        from langchain.agents import initialize_agent, AgentType  
        from langchain_hreflang import hreflang_tools
        
        print("\n🤖 Testing OpenAI agent setup...")
        
        # Check API key
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key or api_key == "your_openai_api_key_here":
            print("❌ No valid OpenAI API key found")
            return False
            
        # Initialize OpenAI LLM
        llm = ChatOpenAI(temperature=0, model="gpt-3.5-turbo")
        
        # Create agent with hreflang tools
        agent = initialize_agent(
            hreflang_tools,
            llm,
            agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            verbose=False  # Set to True to see agent reasoning
        )
        
        print("✅ OpenAI agent created successfully!")
        print(f"   LLM Model: {llm.model_name}")
        print(f"   Available tools: {len(hreflang_tools)}")
        
        return agent
        
    except ImportError:
        print("❌ langchain-openai not installed. Install with: uv add langchain-openai")
        return False
    except Exception as e:
        print(f"❌ OpenAI agent setup failed: {e}")
        return False

def test_agent_conversation(agent):
    """Test having a conversation with the agent."""
    try:
        print("\n💬 Testing agent conversation...")
        
        # Simple conversation without actually calling the API
        response = agent.run("""
        Hello! Can you tell me what hreflang analysis tools you have available?
        Please just describe your capabilities, don't run any tests yet.
        """)
        
        print("✅ Agent conversation successful!")
        print(f"Agent response: {response}")
        return True
        
    except Exception as e:
        print(f"❌ Agent conversation failed: {e}")
        return False

def main():
    """Run OpenAI integration tests."""
    print("🚀 Testing langchain-hreflang with OpenAI")
    print("=" * 50)
    
    tests_passed = 0
    total_tests = 3
    
    # Test 1: Tool structure
    if test_tools_structure():
        tests_passed += 1
    
    # Test 2: Agent setup
    agent = test_openai_agent_setup()
    if agent:
        tests_passed += 1
        
        # Test 3: Agent conversation
        if test_agent_conversation(agent):
            tests_passed += 1
    
    # Summary
    print("\n" + "=" * 50)
    print(f"🏆 Tests completed: {tests_passed}/{total_tests} passed")
    
    if tests_passed == total_tests:
        print("🎉 Your hreflang tools work perfectly with OpenAI!")
        print("\nNext steps:")
        print("1. Verify your hreflang API key at https://app.hreflang.org/")
        print("2. Try running real hreflang analysis with the agent")
        print("3. Publish your package to PyPI!")
    else:
        print("⚠️  Some tests failed. Check the error messages above.")

if __name__ == "__main__":
    main()