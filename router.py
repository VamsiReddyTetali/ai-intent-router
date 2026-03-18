import os
import json
from google import genai
from prompts import EXPERTS, CLASSIFIER_SYSTEM_PROMPT

client = genai.Client()

def log_interaction(entry):
    with open("route_log.jsonl", "a") as f:
        f.write(json.dumps(entry) + "\n")

def classify_intent(user_message):
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=f"{CLASSIFIER_SYSTEM_PROMPT}\nUser message: {user_message}"
        )
        
        clean_json = response.text.replace('```json', '').replace('```', '').strip()
        data = json.loads(clean_json)
        
        if data.get("intent") not in EXPERTS and data.get("intent") != "unclear":
            data["intent"] = "unclear"
        return data
    except Exception as e:
        print(f"\n[!] API Error: {str(e)}") 
        return {"intent": "unclear", "confidence": 0.0}

def process_request(user_message):
    # Manual Override Detection
    if user_message.startswith("@"):
        parts = user_message.split(" ", 1)
        tag = parts[0][1:].lower() 
        if tag in EXPERTS:
            intent_data = {"intent": tag, "confidence": 1.0, "override": True}
            clean_message = parts[1] if len(parts) > 1 else ""
            return intent_data, get_expert_response(clean_message, intent_data)

    # Standard Classification
    intent_data = classify_intent(user_message)
    intent_data["override"] = False
    return intent_data, get_expert_response(user_message, intent_data)

def get_expert_response(user_message, intent_data):
    intent = intent_data["intent"]
    confidence = intent_data["confidence"]

    if intent == "unclear" or confidence < 0.7:
        final_answer = "I'm not sure how to categorize this. Are you asking about Code, Pega, Data, SQL, Security, Hardware, Writing, or Careers?"
    else:
        system_prompt = EXPERTS[intent]
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=f"System: {system_prompt}\nUser: {user_message}"
        )
        final_answer = response.text

    log_interaction({
        "intent": intent,
        "confidence": confidence,
        "override": intent_data.get("override", False),
        "user_message": user_message,
        "final_response": final_answer
    })
    
    return final_answer