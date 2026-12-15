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
