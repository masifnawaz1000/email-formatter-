import os
import requests
import json

def enhance_email(informal_text):
    """
    Transform informal text into a professional email draft using Ollama's llama2 model.
    """
    try:
        # Ollama API endpoint
        url = "http://localhost:11434/api/generate"

        # Construct the prompt
        prompt = f"""
        You are acting as a AI agent in Insurance industry you have to send approval or rejection emails to client. and company name is MyAlfred. 
        **Note**:
        1.You have to transform the informal text into a professional email according to draft.
        2.Make it well-structured, polite, and business-appropriate. 
        3.You are not allowed to put any extra information.
        4.Donot put any extra information which is not requested in informal text. Just tell if the claim is approved or not
        5.You can follow the following draft. dont put extra words just claim approval information.
        **DRAFT**:
        Subject:  Notification From MyAlfred
        Dear [Client Name],
        I hope this message finds you well.
        [For approval: We are pleased to inform you that your  application [Application details provided by user] has been approved. You will receive further details regarding the policy soon.]
        [For rejection: Unfortunately, after careful consideration, we are unable to approve your application [Application details provided by user] at this time[reason of rejaction]. If you have any questions or need clarification, please do not hesitate to reach out.]
        Thank you for choosing [Company Name], and we look forward to assisting you with any future needs.\n
        Best regards:\n
        Instant Alfred AI Team

        Informal text: {informal_text}
        """

        # Request parameters
        data = {
            "model": "llama3.2:latest",
            "prompt": prompt,
            "stream": False,
            "options":{"temperature":0.6}
        }

        # Make request to Ollama
        response = requests.post(url, json=data)
        #response.raise_for_status()

        # Parse response
        result = response.json()["response"]
        return result

    except Exception as e:
        return f"""
        I apologize, but I encountered an error while processing your request.
        Please ensure Ollama is running and try again with a different message.

        Error details: {str(e)}
        """
