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


def measure(model, build, tickets):
    
    reply = []
    true_code=0
    tokens=0
    accuracy=0
    mean_tokens=0

    if len(tickets)==0:
        return {'accuracy': accuracy, 'tokens':mean_tokens}

    for ticket, code in tickets:
    
        system, messages = build(ticket)

        reply = route(model,system, messages)

        if reply[0]==code:
            true_code+=1

        tokens+=reply[1]

    accuracy = true_code/len(tickets)
    mean_tokens = int(tokens/len(tickets))

    return {'accuracy':round(accuracy,3), 'tokens': mean_tokens}
