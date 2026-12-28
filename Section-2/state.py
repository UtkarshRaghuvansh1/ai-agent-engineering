# This function create a new execution state whenever new User request arrives
# Params - User request("generate a password and tell me current time"), Max step Agent can perform 
# Returns - dictionary of state object 
def create_state(user_request, max_step = 5):
    return {
        "user_request" : user_request, # Original User Query 
        "current_step" : 0, # Current iteration number 
        "max_step" : max_step, # Maximum iteration allowed
        "actions" : [], # List of action already executed 
        "observations" : [], # Results returned by those actions
        "finished" : False, # Indicates whether execution is completed or not
        "final_answer" : "" # Final response returned to User 
    }

# This function adds actions to the state object
# Every time planner decide to execute the action, we record it here 
# Keeping record of prev action helps Planner to avoid duplicate action 
# Params - State (Current State of the Agent Loop), action['generate_password', 'current_time'] - action returned by Planner 
def add_action(state, action):
    state['actions'].append(action)


# Function to record the observations after an action is performed 
# Example action['generate_passwrd] => observation["#24422%&$"]
# Params(3) :
    # - state => To check at which step iteration is 
    # - action => List of action performed as of now 
    # - observation => List of results of those actions performed 
# This helps Planner with valuable context 
def record_observation(state, action, observation):
    state['observations'].append(
        {
            "step" : state['current_step'],
            'action' : action,
            'observation': observation
        }
    )

# Function to move current step counter 
# At very end of each iteration we inscrease the step counter 
# This helps us to identify which iteration produced which which observation
def next_step(state):
    state['current_step'] +=1

# Function to Determine whether Agent loop should continue 
def can_continue(state):
    return (
        not state['finished']
        and
        state["current_step"] < state['max_step']
    )

# This function store the final response and marks the execution as finished 
# When Planner determines that all required actions have been completed 
def finish(state, answer):
    state["final_answer"] = answer
    state['finished'] = True