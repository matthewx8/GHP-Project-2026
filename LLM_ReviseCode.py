from LLM_Response import get_completion

delimiter = "####"

system_revise_code_message= f"""
The input will be separated by {delimiter} characters.
You are to interpret the following input and make revisions to anything surrounded by ***, @@@, or &&&. KEEP THOSE SYMBOLS AROUND IT.
Reprint the revised code as is.
Do not print anything else.
If the input is not a code, return: Sorry, I am having trouble right now.
"""

def revise_code (new_code, system_message=system_revise_code_message, delimiter=delimiter):
  messages =  [
  {'role':'system',
  'content': system_message},
  {'role':'user',
  'content': f"{delimiter}{new_code}{delimiter}"},
  ]
  responses = get_completion(messages, "gpt-5-mini", 1)
  return responses