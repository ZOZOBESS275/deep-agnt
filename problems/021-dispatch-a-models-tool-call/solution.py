def dispatch(response, registry):
    """Run every tool call in a response and return one result per call."""
    
    tool_request=[]

    for tool_call in response.tool_calls:
        try:
            call_content = registry.call(tool_call.name, tool_call.input)
            print(call_content)
            tool_request.append({
                'tool_use_id':tool_call.id,
                'content':call_content,
                'is_error':False
            })
        except ToolError as e:
            tool_request.append({
                'tool_use_id':tool_call.id,
                'content': e,
                'is_error':True
            })

    return tool_request

