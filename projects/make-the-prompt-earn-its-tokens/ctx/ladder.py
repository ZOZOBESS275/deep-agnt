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

        measure_result = measure(model, stage[1], tickets)

        list_ticket.append({
            'stage':stage[0],
            'accuracy':measure_result['accuracy'],
            'tokens':measure_result['tokens'],
            'cacheable':cacheable_share(systems)
            })

    return list_ticket


def verdict(rows):
    
    comparaison_list = {}

    for i in range(1,len(rows)):

        past_row = rows[i-1]
        current_row = rows[i]

        if current_row['accuracy']> past_row['accuracy']:
            comparaison_list[current_row['stage']]='earned'
            
        
        elif current_row['accuracy']== past_row['accuracy'] and (current_row['tokens']< past_row['tokens'] or current_row['cacheable'] > past_row['cacheable']):
            comparaison_list[current_row['stage']]='earned'
            
        
        elif current_row['accuracy']== past_row['accuracy'] and not(current_row['tokens']< past_row['tokens'] or current_row['cacheable'] > past_row['cacheable']):
            comparaison_list[current_row['stage']]='cut'
        
        else:
            comparaison_list[current_row['stage']]='hurt'

    return comparaison_list


def report(rows):
    verdicts = verdict(rows) if rows else {}
    lines = ["stage | accuracy | tokens | cacheable | verdict"]

    for i, row in enumerate(rows):
        stage = row["stage"]
        row_verdict = "baseline" if i == 0 else verdicts[stage]
        lines.append(
            f"{stage} | {row['accuracy']:.0%} | {row['tokens']} | {row['cacheable']:.2f} | {row_verdict}"
        )

    return "\n".join(lines)
