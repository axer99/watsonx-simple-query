# Watsonx Simple Query

A minimal CLI script that sends a user-provided query to an IBM watsonx.ai
foundation model (Llama, Mistral, or Granite) via LangChain and prints the
generated response.

## Requirements

```
pip install -r requirements.txt
```

## Setup

You'll need:
- An IBM Cloud API key with access to watsonx.ai
- A watsonx.ai project ID

Set your credentials as environment variables before running:

```bash
export WATSONX_APIKEY="your_api_key_here"
```

Then update `project_id` in `simple_llm.py` with your own project ID.

## Usage

```bash
python simple_llm.py
```

You'll be prompted to enter a query, and the model's response will be
printed to the console.

## Switching models

Uncomment the `model_id` line for the model you want to use in
`simple_llm.py` (Llama, Mistral, or Granite are supported out of the box).
