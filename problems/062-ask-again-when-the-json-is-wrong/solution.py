def ask_for_json(llm, prompt, schema, max_attempts=3):
    """Ask until the reply validates. Return the object, or None after max_attempts."""
    messages = [{'role':'user','content':prompt}]

    for attempt in range(max_attempts):

        reply = llm.messages.create(messages=messages).text

        obj, error = validate(reply,schema)

        if error==None:
            return obj

        else:
            asssitant_message = {'role':'assistant', 'content':reply}
            user_message = {'role':'user', 'content':'This is the error'+ error + 'give me the correct JSON'}
            messages = messages + [asssitant_message] + [user_message]
    
    return None
