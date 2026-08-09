# pip install transformers torch --break-system-packages (if on your sandbox/Linux)
# pip install transformers torch (if on your own machine)

from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

# 1. Load a small real LLM (GPT-2, ~500MB, runs on CPU)
tokenizer = AutoTokenizer.from_pretrained("gpt2")
model = AutoModelForCausalLM.from_pretrained("gpt2")

prompt = "The future of AI engineering is"

# 2. Convert text -> token IDs (numbers the model understands)
inputs = tokenizer(prompt, return_tensors="pt")
print("Token IDs:", inputs["input_ids"])

# 3. Forward pass: model predicts probability for EVERY possible next token
with torch.no_grad():
    outputs = model(**inputs)
    logits = outputs.logits  # raw scores, shape: [1, seq_len, vocab_size]

# 4. Take logits for the LAST token position only (that's what predicts "next word")
next_token_logits = logits[0, -1, :]

# 5. Convert scores -> probabilities
probs = torch.softmax(next_token_logits, dim=-1)

# 6. Pick the most likely next token (greedy)
next_token_id = torch.argmax(probs).item()
print("Predicted next word:", tokenizer.decode([next_token_id]))

# 7. Full generation loop (repeats step 2-6, feeding output back as input)
generated = model.generate(inputs["input_ids"], max_new_tokens=15, do_sample=True, temperature=0.1)
print(tokenizer.decode(generated[0]))