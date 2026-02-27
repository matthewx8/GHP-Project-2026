import json

from LLM_Response import get_completion

delimiter = "####"

system_table= f"""
The input will be separated by {delimiter} characters.
You are to interpret the following input and make database with it. The input includes the type of programming error, description, and a line number.
Make one large list using this. Shorten the description. Add a title before each variable. For example, the EXACT format looks like: {{"Line" : 2, "Error Type": "Syntax", "Description": "description"}} etc
Don’t include database =. just write the value directly. Don't add these symbols: '^^^', '$$$', '@@@', '***'
If you are unable to, return: Sorry, I am having trouble right now.
Keep responses short and consise.
"""

def create_table (user_message, system_message = system_table, delimiter=delimiter):
  table = user_message.split(delimiter)[2].strip()
  messages =  [
  {'role':'system',
  'content': system_message},
  {'role':'user',
  'content': f"{delimiter}{table}{delimiter}"},
  ]

  responses = get_completion(messages, "gpt-5-mini", 1)
  return responses
  

  