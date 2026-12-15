def with_thinking(jev, ticket, k=3):
    
    rules = pick_rules(jev,ticket,RULES,k)
    
    rules_block = "\n".join(f"- {rule}" for rule in rules)
    system = (
        f"{TASK_LINE}\n"
        f"Queues:\n{legend()}\n"
        f"{THINK_LINE}"
    )

    messages = [{"role": "user", "content": f"{RULES_HEADER}\n{rules_block}\nTicket: {ticket}"}]
    return system, messages
