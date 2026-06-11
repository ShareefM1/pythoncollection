def web_browser():
    # Initialize our two stacks
    backward_stack = []
    forward_stack = []
    #initializes the current page variable
    current_page = None
    
    #run a while loop and only break when quit is inputted
    while True:
        try:


            #strip whitespace and split input into parts
            user_input = input().strip().split()
            if not user_input:
                continue
                
            command = user_input[0].upper()
            
            #for if they quit
            if command == "QUIT":
                break
                
            #for if they type visit
            elif command == "VISIT":
                #for if user has missing URL
                if len(user_input) < 2:
                    print("Ignored")
                    continue
                    
                url = user_input[1]
                
                #before navigating pushes current page to the backward stack
                if current_page is not None:
                    backward_stack.append(current_page)
                    
                current_page = url
                forward_stack.clear() #forward stack gets cleared out and emptied on new visit
                print(current_page)
                
            #elif statement to deal with the back command
            elif command == "BACK":
                if not backward_stack:
                    print("Ignored")
                else:
                    if current_page is not None:
                        forward_stack.append(current_page)
                    current_page = backward_stack.pop()
                    print(current_page)
                    
            #deals with the forward command
            elif command == "FORWARD":
                if not forward_stack:
                    print("Ignored")
                else:
                    if current_page is not None:
                        backward_stack.append(current_page)
                    current_page = forward_stack.pop()
                    print(current_page)
                    
            #handles invalid/misspelled commands
            else:
                print("Ignored")
                
# Handle end of file 
        except EOFError:
            break
print("Starting Web Browser Simulation. Type commands (VISIT, BACK, FORWARD, QUIT):")
web_browser()


