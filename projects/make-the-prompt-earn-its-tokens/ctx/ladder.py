def stages(jev):
    
    stage = [
        ('codes only', lambda ticket: codes_only(ticket)),
        ('+ legend', lambda ticket: with_legend(ticket)),
        ('+ all rules', lambda ticket: with_rules(ticket)),
        ('+ picked rules', lambda ticket:with_picked_rules(jev,ticket)),
        ('+ examples', lambda ticket: with_examples(jev, ticket)),
        ('+ laid out',lambda ticket: laid_out(jev, ticket)),
        ('+ thinking', lambda ticket: with_thinking(jev, ticket))
    ]

    return stage


def ladder(model, jev, tickets):
    
    list_ticket = []


    for stage in stages(jev):
        
        systems = [stage[1](ticket)[0] for ticket in tickets]
        # print(systems)
        measure_result = measure(model, stage[1], tickets)
        # print(measure_result)
        list_ticket.append({
            'stage':stage[0],
            'accuracy':measure_result['accuracy'],
            'tokens':measure_result['tokens'],
            'cacheable':cacheable_share(systems)
            })

    return list_ticket
