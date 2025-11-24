import os
from dotenv import load_dotenv
import google.generativeai as genai
from chatbot import SideHustleSensei
import unittest
import json

def test_chatbot():
    # Initialize the chatbot
    chatbot = SideHustleSensei()
    
    # Test scenarios
    test_cases = [
        {
            "scenario": "Initial Greeting",
            "input": "Hello! I need ideas for passive income."
        },
        {
            "scenario": "Online Opportunities",
            "input": "What are some online passive income opportunities?"
        },
        {
            "scenario": "Digital Products",
            "input": "How can I create digital products that generate passive income?"
        },
        {
            "scenario": "Investment Options",
            "input": "What investment options provide good passive income?"
        },
        {
            "scenario": "Skill Monetization",
            "input": "How can I monetize my skills to create passive income?"
        }
    ]
    
    print("🤖 Starting Chatbot Tests...\n")
    
    for test in test_cases:
        print(f"📝 Testing: {test['scenario']}")
        print(f"User: {test['input']}")
        
        try:
            response = chatbot.process_input(test['input'])
            print(f"Bot: {response}\n")
        except Exception as e:
            print(f"❌ Error: {str(e)}\n")
        
        print("-" * 50 + "\n")

class TestChatbot(unittest.TestCase):
    def setUp(self):
        self.chatbot = SideHustleSensei()

if __name__ == "__main__":
    test_chatbot() 