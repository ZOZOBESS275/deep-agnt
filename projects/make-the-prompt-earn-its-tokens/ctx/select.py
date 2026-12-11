def rule_questions(ticket, rules):
    
    rule_question = {}
    criteria = ["does not apply", "might apply", "applies"]

    for i,rule in enumerate(rules):

        rule_question[str(i)]= {'type':'score', 'instructions': f'{ticket} Rule:{rule}', 'criteria': criteria}
    
    return rule_question
