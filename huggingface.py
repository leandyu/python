from transformers import pipeline
text_generator=pipeline("text-generation")
result = text_generator("As far as I am concerned, I will",
max_length=50,
do_sample=False)

print("=== 生成成功 1 ===")
print(result[0]['generated_text'])
print("================")

from transformers import pipeline

text_generator = pipeline(
    "text-generation",
    model="openai-community/gpt2",
    device=0,
    truncation=True
)

try:
    result = text_generator(
        "As far as I am concerned, I will",
        max_length=100,
        num_return_sequences=1,
        do_sample=True,
        temperature=0.8,
        repetition_penalty=1.1
    )

    print("=== 生成成功 2 ===")
    print(result[0]['generated_text'])
    print("================")

except Exception as e:
    print(f"错误：{e}")