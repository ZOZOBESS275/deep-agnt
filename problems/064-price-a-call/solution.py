def call_cost(usage, price):
    """The cost of one call, in micro-dollars, rounded up."""
    input_cost = usage.get('input_tokens',0) * price.get('input',0) 
    output_cost = usage.get('output_tokens',0) * price.get('output',0)   
    cache_read_cost = usage.get('cache_read_tokens',0) * price.get('cache_read',0) 
    cache_write_cost =  usage.get('cache_write_tokens',0) * price.get('cache_write',0)  
    
    total_cost = (input_cost + output_cost + cache_read_cost + cache_write_cost)

    micro_cost = total_cost / 1000000

    if total_cost % 1000000 !=0:
        return int(micro_cost)+1
    
    return round(micro_cost)

def cost_report(calls, prices):
    """Totals by model and overall, and the models that could not be priced."""
    
    unknown_model=set()
    model_list={}

    sum_list = 0 
    for call in calls:
        model = call['model']
        
        if prices.get(model,{})=={}: 
            unknown_model.add(model)
        
        else:
            if model not in model_list:
                model_list[model] = {'input_tokens':0, 'output_tokens':0, 'cache_read_tokens':0,'cache_write_tokens':0}
                
            for usage in call['usage']:
                model_list[model][usage]+=call['usage'][usage]

    # sum_list+=next(iter(call['usage'].values()))
    
    # return sum_list
    # for model in model_list:
    #     print(model_list[model])    
    cost_model = {model : call_cost(usage=model_list[model],price=prices[model]) for model in model_list}
    # print(cost_model)
    return {
        'by_model':cost_model,
        'total':sum(cost_model.values()),
        'unknown':sorted(list(unknown_model))
    }
    # return cost_model
    # return {
    #     'by_model':{model:cost_model},
    #     'total': cost_model,
    #     'unknown':[]
    # }
    
    # return [call['usage'] for call in calls]

    return None

    return {'by_model':calls['model'], 'total':list_cost}
