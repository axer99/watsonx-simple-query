"""
Simple CLI tool to query an IBM watsonx.ai foundation model via LangChain.

Takes a user query from stdin and returns the model's generated response.
"""

from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
from langchain_ibm import WatsonxLLM

# Choose your model by uncommenting one of the lines below
model_id = "meta-llama/llama-4-maverick-17b-128e-instruct-fp8"
# model_id = "mistralai/mistral-small-3-1-24b-instruct-2503"
# model_id = "ibm/granite-4-h-small"

parameters = {
    GenParams.MAX_NEW_TOKENS: 256,  # Max tokens to generate
    GenParams.TEMPERATURE: 0.5,     # Controls randomness/creativity
}

project_id = "your_project_id_here"

watsonx_llm = WatsonxLLM(
    model_id=model_id,
    url="https://us-south.ml.cloud.ibm.com",
    project_id=project_id,
    params=parameters,
)


def main():
    query = input("Please enter your query: ").strip()

    if not query:
        print("No query entered. Please try again.")
        return

    response = watsonx_llm.invoke(query)
    print(response)


if __name__ == "__main__":
    main()
