"""
Gemini API utilities for translation and query resolution
"""
import google.generativeai as genai
from django.conf import settings


def configure_gemini():
    """Configure Gemini API with the API key"""
    api_key = settings.GEMINI_API_KEY
    if not api_key:
        error_msg = "GEMINI_API_KEY is not set in environment variables"
        print(f"❌ [GEMINI CONFIG ERROR] {error_msg}")
        print(f"   - Please add your API key to the .env file")
        print(f"   - Get your key from: https://makersuite.google.com/app/apikey")
        raise ValueError(error_msg)
    genai.configure(api_key=api_key)
    print(f"✅ [GEMINI CONFIG] API configured successfully")


def translate_text(text, target_language, source_language='auto'):
    """
    Translate text using Gemini API
    
    Args:
        text (str): Text to translate
        target_language (str): Target language name (e.g., 'Spanish', 'French')
        source_language (str): Source language (default: 'auto')
    
    Returns:
        str: Translated text
    """
    try:
        configure_gemini()
        model = genai.GenerativeModel('gemini-pro')
        
        if source_language == 'auto':
            prompt = f"""Translate the following text to {target_language}. 
Only return the translation, nothing else:

{text}"""
        else:
            prompt = f"""Translate the following text from {source_language} to {target_language}. 
Only return the translation, nothing else:

{text}"""
        
        print(f"   [GEMINI API] Sending translation request...")
        response = model.generate_content(prompt)
        print(f"   [GEMINI API] Response received successfully")
        return response.text.strip()
    
    except Exception as e:
        error_msg = f"Translation error: {str(e)}"
        print(f"❌ [GEMINI API ERROR] {error_msg}")
        print(f"   - Exception type: {type(e).__name__}")
        return error_msg


def resolve_query(query, context=''):
    """
    Resolve student query using Gemini API
    
    Args:
        query (str): Student's question or query
        context (str): Additional context (optional)
    
    Returns:
        str: Response to the query
    """
    try:
        configure_gemini()
        model = genai.GenerativeModel('gemini-pro')
        
        if context:
            prompt = f"""You are a helpful educational assistant. Answer the following student query based on the context provided.

Context: {context}

Query: {query}

Provide a clear, educational response:"""
        else:
            prompt = f"""You are a helpful educational assistant. Answer the following student query.

Query: {query}

Provide a clear, educational response:"""
        
        print(f"   [GEMINI API] Sending query request...")
        response = model.generate_content(prompt)
        print(f"   [GEMINI API] Response received successfully")
        return response.text.strip()
    
    except Exception as e:
        error_msg = f"Error processing query: {str(e)}"
        print(f"❌ [GEMINI API ERROR] {error_msg}")
        print(f"   - Exception type: {type(e).__name__}")
        return error_msg


def translate_with_explanation(text, target_language, source_language='auto'):
    """
    Translate text with additional explanation/context
    
    Args:
        text (str): Text to translate
        target_language (str): Target language name
        source_language (str): Source language (default: 'auto')
    
    Returns:
        dict: {'translation': str, 'explanation': str}
    """
    try:
        configure_gemini()
        model = genai.GenerativeModel('gemini-pro')
        
        prompt = f"""Translate the following text to {target_language} and provide a brief explanation of any cultural or contextual nuances.

Text: {text}

Format your response as:
Translation: [translated text]
Explanation: [brief explanation if needed, or 'No special notes' if straightforward]"""
        
        response = model.generate_content(prompt)
        result_text = response.text.strip()
        
        # Parse response
        translation = ""
        explanation = ""
        
        for line in result_text.split('\n'):
            if line.startswith('Translation:'):
                translation = line.replace('Translation:', '').strip()
            elif line.startswith('Explanation:'):
                explanation = line.replace('Explanation:', '').strip()
        
        return {
            'translation': translation or result_text,
            'explanation': explanation or 'No additional notes'
        }
    
    except Exception as e:
        return {
            'translation': f"Translation error: {str(e)}",
            'explanation': 'An error occurred during translation'
        }
