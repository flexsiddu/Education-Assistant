from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("meta-llama/Meta-Llama-3-70B")
def count_tokens(text):
    return len(tokenizer.tokenize(text))

total_input_tokens = 0
total_output_tokens = 0
web_search_result = ""

def count_tokens(text):
    return len(tokenizer.encode(text))

def get_urls(response):
    content_list = []
    for step in response["intermediate_steps"]:
        for sub_step in step:
            for item in sub_step:
                content_list.append(item)
    filtered_content = [item for item in content_list if isinstance(item, dict) and 'url' in item and 'content' in item]
    for i in filtered_content:
        web_search_result = i['content']
    return web_search_result
                
def count_total_tokens(question, system_prompt, response):
    global total_input_tokens, total_output_tokens, web_search_token
    web_search_token = count_tokens(web_search_result)
    input_tokens = count_tokens(question) + count_tokens(system_prompt) + web_search_token
    #input_tokens = count_tokens(question) + count_tokens(system_prompt)
    output_tokens = count_tokens(response["output"])
    total_input_tokens += input_tokens  
    total_output_tokens += output_tokens  
    total_tokens = input_tokens + output_tokens
    return input_tokens, output_tokens, total_input_tokens, total_output_tokens, total_tokens