def clean_and_format_advice(search_results):
    # Extract relevant information and format it as bullet points
    advice_points = []
    
    for result in search_results:
        # Clean and format the text
        text = result.get('snippet', '').strip()
        if text and len(text) > 30:  # Ensure meaningful content
            # Remove any unwanted characters and format
            text = text.replace('...', '').strip()
            if not text.startswith('•'):
                text = '• ' + text
            advice_points.append(text)
    
    # Return unique advice points
    unique_points = list(dict.fromkeys(advice_points))
    return '\n'.join(unique_points[:5])  # Return top 5 unique points

def get_financial_advice(query):
    try:
        # Use web_search tool to get financial advice
        from cursor_tools import web_search
        results = web_search(
            search_term=query,
            explanation="Searching for financial advice and recommendations"
        )
        
        if results and isinstance(results, list):
            return clean_and_format_advice(results)
        else:
            # Fallback advice if web search fails
            return get_fallback_advice(query)
    except Exception as e:
        return get_fallback_advice(query)

def get_fallback_advice(query):
    # Provide relevant fallback advice based on the query type
    if 'online' in query.lower() or 'digital' in query.lower():
        return """• Create and sell digital products like ebooks or courses
• Start a blog with affiliate marketing
• Create a YouTube channel with monetization
• Develop a mobile app or web application
• Consider selling stock photos or digital art"""
    elif 'investment' in query.lower():
        return """• Explore dividend-paying stocks for passive income
• Consider real estate investment trusts (REITs)
• Look into peer-to-peer lending platforms
• Invest in high-yield bonds or ETFs
• Consider automated robo-advisors for hands-off investing"""
    elif 'side hustle' in query.lower():
        return """• Start a dropshipping e-commerce store
• Become an affiliate marketer for products you use
• Create an online course teaching your skills
• Rent out a spare room or property
• Write and self-publish books on Amazon KDP"""
    else:
        return """• Identify your skills and interests for monetization
• Start small with low-investment opportunities
• Automate and scale successful ventures
• Diversify across multiple passive income streams
• Continuously learn and adapt to market trends""" 