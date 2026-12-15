def split_prompt(system):
    
    index = system.find('\n\n')
    if index== -1:
        return system, ""

    return system[:index+2], system[index+2:]
