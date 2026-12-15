def rule_questions(ticket, rules):
    
    rule_question = {}
    criteria = ["does not apply", "might apply", "applies"]

    for i,rule in enumerate(rules):

        rule_question[str(i)]= {'type':'score', 'instructions': f'Does this rule apply to the ticket? "{rule}"', 'criteria': criteria}
    
    return rule_question


def pick_rules(jev, ticket, rules, k=3):
    
    answers = jev.ask({'ticket':ticket}, rule_questions(ticket,rules))

    index_rule = [int(k) for k,v in sorted(answers.items(), reverse=True, key = lambda item: item[1]['score'])[:k]]
    
    return [RULES[index] for index in index_rule]


def with_picked_rules(jev, ticket, k=3):
    
    rules = pick_rules(jev,ticket,RULES,k)
    
    rules_block = "\n".join(f"- {rule}" for rule in rules)
    system = (
        f"{TASK_LINE}\n\n"
        f"Queues:\n{legend()}\n\n"
        f"{RULES_HEADER}\n{rules_block}\n\n"
        f"{ANSWER_LINE}"
    )
    return system, [{"role": "user", "content": f"Ticket: {ticket}"}]


def pick_examples(jev, ticket, pool, k=2):
    
    pool_question = {}
    criteria = ["unrelated", "related", "same kind of problem"]

    for i, example in enumerate(pool):

        pool_question[str(i)]= {'type':'score', 'instructions': f'How closely does this example match the problem in the ticket?\n Example:"{example}"', 'criteria': criteria}


    answers = jev.ask({'ticket':ticket}, pool_question)

    index_rule = [int(k) for k,v in sorted(answers.items(), reverse=True, key = lambda item: item[1]['score'])[:k]]
    
    
    return [POOL[index] for index in index_rule]


def with_examples(jev, ticket):
    
    examples = pick_examples(jev, ticket, POOL)
    system_prompt , messages = with_picked_rules(jev, ticket, 2)

    temp_messages = []
    for example in reversed(examples):
        temp_messages += [{"role": "user", "content": f"Ticket: {example[0]}"}] + [{"role": "assistant", "content": f"{example[1]}"}]  

    messages = temp_messages + messages

    return system_prompt, messages
