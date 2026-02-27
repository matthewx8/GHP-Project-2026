import ollama

client = ollama.Client() 
model = "llama3:8b" 
def programs(code, input): 
  code = "Here is imported code if there is any:\n" + code
  system_message = "Using the provided code, answer the user's problem. If the user's message is not related to the users code or no code is provided, answer as usual ignore these instructions." 
  messages = [
    {'role':'system', 'content':system_message}, 
    {'role':'user', 'content': input + code} ] 
  response = client.chat(model = model, messages=messages) 
  return response["message"]["content"]

