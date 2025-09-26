from openai import OpenAI
import os

client = OpenAI(base_url="http://127.0.0.1:1234/v1", api_key="lm-studio")

with open("fallacious_argument_prompt.md", "r") as file:
    prompt = file.read()
    
for file in os.listdir("./samples"):
    with open(f"./samples/{file}", "r") as file:
        sample = file.read()
        completion = client.chat.completions.create(
            model="qwen/qwen3-32b",
            messages=[
                {"role": "developer", "content": prompt},
                {"role": "user", "content": sample}
            ]
        )
        with open(f"./results/{file.name}.json", "w") as file:
            json.dump({
                    "sample": sample,
                    "completion": completion.choices[0].message.content,
                    "prompt": prompt
                }, file)

