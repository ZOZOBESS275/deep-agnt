def codes_only(ticket):
    
    return f'{TASK_LINE}\n\nThe queues are: Q-11, Q-23, Q-37, Q-42, Q-58, Q-64, Q-75, Q-89.\n\n{ANSWER_LINE}', [{"role": "user", "content": f"Ticket: {ticket}"}]


def legend():
    
    code_mean=''
    
    for code,meaning in CODES.items():
        code_mean+=f'{code}: {meaning}\n'

    return code_mean


def with_legend(ticket):
    
    return f'{TASK_LINE}\n Queues: \n {legend()} \n {ANSWER_LINE}', [{"role": "user", "content": f"Ticket: {ticket}"}]


def with_rules(ticket):
    
    rules_str=''
    for rule in RULES:
        rules_str+=rule+'- '

    return f'{TASK_LINE}\n Queues: \n {legend()} \n {RULES_HEADER} \n {rules_str} \n {ANSWER_LINE}', [{"role": "user", "content": f"Ticket: {ticket}"}]
