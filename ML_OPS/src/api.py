import anthropic
client = anthropic.Anthropic(api_key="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")
msg = client.messages.create(model="claude-haiku-4-5-20251001", max_tokens=10, messages=[{"role":"user","content":"hi"}])
print(msg.content)