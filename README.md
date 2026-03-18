# AI Intent Router `

Welcome to my intent-based prompt routing service! Instead of relying on one massive, mediocre system prompt to handle everything, this app acts as a smart dispatcher. It figures out exactly what the user wants and routes the request to a highly specialized AI expert (like a Senior Coder, Database Architect, or Career Coach).

## How It Works (The Design)

This system uses a practical `Classify, then Respond` workflow:

## The Dispatcher (Classification): ## A lightweight LLM call analyzes the user's message and outputs a strict JSON object containing an `intent` label and a `confidence` score.

## The Experts (Routing): ## Based on that intent, the app maps the request to a specialized persona prompt and makes a second LLM call to generate a highly accurate, domain-specific response.

## Safety First (Failsafes): ## If the classification confidence is low (` 0.7) or the intent is `unclear`, the app won't guess or hallucinate. Instead, it politely asks the user for clarification.

## Manual Override: ## Know exactly who you want to talk to? Just type `@pega` or `@sql` at the start of your message to bypass the classifier entirely.

## Prerequisites

` Docker | Docker Compose
` A Google Gemini API Key

## Getting Started

1. Set up your environment
Copy the example environment file and add your real API key. (Never commit your real `.env` file!)

```bash
cp .env.example .env
```

2. Start the app
Make sure the log file exists so Docker mounts it correctly as a file, then spin up the container:

```bash
# On Windows: type nul > route_log.jsonl
# On Mac/Linux: touch route_log.jsonl

docker-compose up -d --build
```

You can now interact with the router via the web UI at: http://localhost:8000

3. Run the automated tests
To see the router handle various edge cases, run the built-in test script inside the container.
(Note: The script includes a 15-second delay between requests to safely navigate Google's Free Tier rate limits!)

```bash
docker exec -it intent-router-app python test_runner.py
```

## Logging

Every decision the router makes—including intents, confidence scores, original messages, and final responses—is logged as a valid JSON object in `route_log.jsonl`. You can view it in your code editor or download it directly from the web UI.