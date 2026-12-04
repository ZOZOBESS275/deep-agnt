def code_of(text):
    
    index = text.rfind('Q-')
    if index== -1:
        return None
    return text[index:index+4]


def route(model, system, messages):
    reply = model.chat(messages, system=system)
    content = reply.get('content',[])
    
    if content!=[]:
        for sentence in content:
            return code_of(sentence['text']), reply['usage']['input_tokens']
    return None, None
