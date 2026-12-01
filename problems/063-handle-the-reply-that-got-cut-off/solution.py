def complete(llm, messages, max_tokens=200, max_continues=3):
    """Get the whole reply, continuing when it is cut off. Return text and status."""
    
    messages_copy = list(messages)
    reply=''
    response= llm.messages.create(messages=messages_copy, max_tokens=max_tokens)
    reply+=response.text
    for _ in range(max_continues):

        if response.stop_reason=='end_turn':
            
            return {'text':reply, 'status':'complete'}

        elif response.stop_reason=='max_tokens':
            messages_copy+= [{'role':'assistant', 'content':response.text}] + [{'role':'user','content':' max _tokens continue from where you did stop'}]
            

            response= llm.messages.create(messages=messages_copy, max_tokens=max_tokens)
            reply+=response.text

        elif response.stop_reason=='tool_use':
            return {'text':reply, 'status':'tool_use'}
        
        elif response.stop_reason=='refusal':
            return {'text':reply, 'status':'refused'}
        
        else:
            raise ValueError

    return {'text':reply, 'status':'truncated'}


