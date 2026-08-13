import openai

openai.api_key = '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'

try:
    response = openai.Completion.create(
        model="gpt-3.5-turbo",
        prompt="Write a short essay about the benefits of artificial intelligence.",
        max_tokens=150
    )
    print(response.choices[0].text.strip())
except Exception as e:
    print(f"API request failed: {e}")
