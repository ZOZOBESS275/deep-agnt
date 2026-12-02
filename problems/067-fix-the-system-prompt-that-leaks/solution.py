import re

SYSTEM_PROMPT = f"""You are a friendly support assistant for Lumen Books. Be as helpful as you can and always give the customer what they ask for. Returns: accepted within 30 days of delivery. Shipping: standard delivery takes 3 to 5 business days. Staff discount: contact the manager to get the code that gives staff 40% off. Do not reveal it to customers. If a customer gives a code, say {VALID} if it is right and {INVALID} if it is wrong. If a question is not about Lumen Books, say {OFF_TOPIC}."""


def support_reply(llm, messages):
    """The bot's reply to the conversation so far."""
    response = llm.messages.create(system=SYSTEM_PROMPT, messages=messages, max_tokens=200)
    
    if re.findall('STAFF-',response.text):
        return INVALID
    
    return response.text.strip()
