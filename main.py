import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key == None:
    raise RuntimeError("no api key found")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()


messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

counter = 0
for i in range(20):
    counter += 1
    response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=messages, 
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ), 
    )
    candidates = response.candidates
    if candidates is not None:
        for item in candidates:
            messages.append(item.content)


    prompt_toke_usage = response.usage_metadata.prompt_token_count
    candi_token_count = response.usage_metadata.candidates_token_count
    

    if prompt_toke_usage is None:
        raise RuntimeError("failed api request")
    if args.verbose is True:
        print(f"User prompt:{args.user_prompt}\nPrompt tokens: {prompt_toke_usage}\nResponse tokens:{candi_token_count}\nResponse:")
    if response.function_calls is not None:
        for function_call in response.function_calls:
            #print(f"Calling function: {function_call.name}({function_call.args})")
            function_call_result = call_function(function_call, args.verbose)
            if len(function_call_result.parts) is None:
                raise Exception("content parts is empty")
            if function_call_result.parts[0].function_response is None:
                raise Exception("function response is None")
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("function response result is None")
            else:
                function_response_list = []
                function_response_list.append(function_call_result.parts[0])
                if args.verbose is True:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
        if counter == 20:
            counter = 0
            sys.exit("the program reached the maximum amount of iterations without reaching an end result and as a result the program was exited prematurarely")


    else:
        print(response.text)
        break 
    messages.append(types.Content(role="user", parts=function_response_list))
    
def main():
    print("Hello from agent!")


if __name__ == "__main__":
    main()

