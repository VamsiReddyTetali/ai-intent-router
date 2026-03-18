import json
import os
import time
from router import process_request

test_messages = [
    "how do i sort a list of objects in python?",
    "explain this sql query for me",
    "This paragraph sounds awkward, can you help me fix it?",
    "I'm preparing for a job interview, any tips?",
    "what's the average of these numbers: 12, 45, 23, 67, 34",
    "Help me make this better.",
    "I need to write a function that takes a user id and returns their profile, but also i need help with my resume.",
    "hey",
    "Can you write me a poem about clouds?",
    "Rewrite this sentence to be more professional.",
    "I'm not sure what to do with my career.",
    "what is a pivot table",
    "fxi thsi bug pls: for i in range(10) print(i)",
    "How do I structure a cover letter?",
    "My boss says my writing is too verbose."
]

def run_tests_and_summarize():
    open("route_log.jsonl", "w").close()

    print("Running tests (with a 12-second delay to bypass Google's 429 quota block)...")
    for i, msg in enumerate(test_messages):
        print(f"Processing message {i+1}/15... -> '{msg}'")
        try:
            process_request(msg)
        except Exception as e:
            print(f"  [!] Skipped due to error: {e}")
        
        time.sleep(12)  

    print("\nGenerating Summary Report...")
    intent_counts = {}
    total_confidence = 0
    total_requests = 0

    with open("route_log.jsonl", "r") as f:
        for line in f:
            if not line.strip():
                continue
            data = json.loads(line)
            intent = data["intent"]
            intent_counts[intent] = intent_counts.get(intent, 0) + 1
            total_confidence += data["confidence"]
            total_requests += 1

    if total_requests > 0:
        print(f"\nTotal Messages Processed: {total_requests}")
        print(f"Average Confidence Score: {total_confidence / total_requests:.2f}")
        print("Intent Distribution:")
        for intent, count in intent_counts.items():
            print(f"- {intent}: {count}")

if __name__ == "__main__":
    run_tests_and_summarize()