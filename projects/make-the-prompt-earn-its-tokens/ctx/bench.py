def code_of(text):
    
    index = text.rfind('Q-')
    if index== -1:
        return None
    return text[index:index+4]
