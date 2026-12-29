from state import *

# This file helps to see all function are working in state.py 
# Simulate the state.py 

# 1. Create a initial state
state = create_state('Generate a password and tell me current time.')
print("Initial State")
print(state)

# 2. add a action 
add_action(state, 'generate_password')

# 3. Record Observations
record_observation(state, 'generate_password', '$27474@#')

# 4. Move step counter after 1 iteration 
next_step(state)

print('\n State after 1st Iteration')
print(state)

# 5.  2nd action - current_time 
add_action(state, 'current_time')

# 6. Record observation 
record_observation(state, 'current_time', '10:20pm')

# 7. Move step counter 
next_step(state)

print('\n State after 2nd iteration')
print(state)

# 8. Finish the execution 
finish(state, 'Password is : $27474@# and Current time is : 10:20pm')

# 9. Print final state
print('Final State')
print(state)