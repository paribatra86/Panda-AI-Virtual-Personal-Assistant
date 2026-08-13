def generate_haiku():
    """Generates a haiku using OpenAI's GPT."""
    try:
        response = openai.Completion.create(
            model="text-davinci-003",  # Or any available model you have access to
            prompt="Write a haiku about AI",
            max_tokens=60
        )
        haiku = response.choices[0].text.strip()
        return haiku
    except Exception as e:
        print(f"Error generating haiku: {e}")
        return "Sorry, I couldn't generate a haiku right now."

def write_essay(topic):
    """Generates an essay on the given topic using OpenAI's GPT."""
    try:
        response = openai.Completion.create(
            model="text-davinci-003",  # Or any available model you have access to
            prompt=f"Write an essay about {topic}",
            max_tokens=1000
        )
        essay = response.choices[0].text.strip()
        return essay
    except Exception as e:
        print(f"Error generating essay: {e}")
        return "Sorry, I couldn't generate an essay right now."

import openai

openai.api_key = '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'

try:
    response = openai.Completion.create(
        model="text-davinci-003",
        prompt="Write a short essay about the benefits of artificial intelligence.",
        max_tokens=150
    )
    print("Generated Essay:", response.choices[0].text.strip())
except Exception as e:
    print(f"API request failed: {e}")
