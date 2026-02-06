from transformers import pipeline
generator=pipeline(
    "text-generation",
    model="gpt2-medium"
)
def generator_notes(topic):
    prompt=f"write simple beginner- friendly in bullet points about{topic}"
    result=generator(
        prompt,
        max_length=180,
        temperature=0.7,
        repetition_penalty=1.5,
        do_sample=True,
        num_return_sequences=1
    )
    return result[0]["generated_text"]
topic=input("enter the topic for notes:")
notes=generator_notes(topic)
print(notes)
