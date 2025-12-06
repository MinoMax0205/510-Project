#The program will prompt 'Enter the steps to follow ('End' to stop program): ' automatically after running it
#Enter the sequence of steps as space-separated strings that match the NFA symbols, liike below (Case Sensitive)
#Ex: Choose Wash Organize Cut Sand Paint Combine LEDs Stickers Panel_Line Done
#The order above represents the correct order as order matters, repeats of certain symbols are allowed and when there are lambda transitions that are appropiate, type 'lambda'

# NFA data structure
A = {
    'states': {'q0', 'q_prep', 'q_build', 'q_finish', 'q_accept'},
    'symbols': {'Choose', 'Wash', 'Organize', 'Cut', 'Sand', 'Paint', 'Combine',
                'LEDs', 'Stickers', 'Panel_Line', 'Done'},
    'start_state': 'q0',
    'accept_states': {'q_accept'},
    'transitions': {
        'q0': {'Choose': ['q_prep']},

        'q_prep': {
            'Wash': ['q_prep'],
            'Organize': ['q_prep'],
            'lambda': ['q_build']      # optional skip
        },

        'q_build': {
            'Cut': ['q_build'],
            'Sand': ['q_build'],
            'Paint': ['q_build'],
            'Combine': ['q_finish']
        },

        'q_finish': {
            'LEDs': ['q_finish'],
            'Stickers': ['q_finish'],
            'Panel_Line': ['q_finish'],
            'Done': ['q_accept']
        }
    }
}

# Accept function
def accept(A, w):
    w = w.split()

    def dfs(state, remaining, path):
        # λ-transitions
        for next_state in A['transitions'].get(state, {}).get('lambda', []):
            r = dfs(next_state, remaining, path + [(state, 'λ', next_state)])
            if r is not None:
                return r

        # If no input remaining
        if not remaining:
            if state in A['accept_states']:
                return path
            else:
                return None

        token = remaining[0]

        # Normal transitions
        if token in A['transitions'].get(state, {}):
            for next_state in A['transitions'][state][token]:
                r = dfs(next_state, remaining[1:], path + [(state, token, next_state)])
                if r is not None:
                    return r

        return None

    # Run DFS starting at the start state
    result = dfs(A['start_state'], w, [])

    if result is None:
        print("reject")
    else:
        print("accept")
        for (s, t, ns) in result:
            print(f"{s} --{t}--> {ns}")

def main():
    while True:
        U_input = input("Enter the steps to follow ('End' to stop program): ")
        if U_input == 'End':
            break
        else:
            accept(A, U_input)
            print()
main()