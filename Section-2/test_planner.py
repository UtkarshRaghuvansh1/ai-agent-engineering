from planner import choose_tool


prompt = ['What time is it?', 'Generate a Password', 'What is AI?']

print(' Test Planner Agent')
for prompt in prompt:
    print(f" PROMPT : {prompt} \n TOOL : {choose_tool(prompt)}")
    print("="*20)

# OUTPUT 
# ---------------------
#  PROMPT : What time is it? TOOL : get_current_time
# ====================
#  PROMPT : Generate a Password TOOL : generate_password
# ====================
#  PROMPT : What is AI? TOOL : None (No tool required)
# ====================