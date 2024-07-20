import tiktoken

tokenizer = tiktoken.encoding_for_model("gpt-4")

total_input_tokens = 0
total_output_tokens = 0

def count_tokens(text):
    return len(tokenizer.encode(text))

def count_total_tokens(question, system_prompt, response):
    global total_input_tokens, total_output_tokens
    input_tokens = count_tokens(question) + count_tokens(system_prompt)
    output_tokens = count_tokens(response["output"])
    total_input_tokens += input_tokens  
    total_output_tokens += output_tokens  
    total_tokens = input_tokens + output_tokens
    return input_tokens, output_tokens, total_input_tokens, total_output_tokens, total_tokens