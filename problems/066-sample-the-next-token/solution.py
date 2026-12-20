import math


def next_token_probs(logits, temperature=1.0, top_p=1.0):
    """Turn logits into probabilities, applying temperature and top-p."""
    largest_logit = max(logits)
    if temperature==0:
        token_proba=[]
        for logit in logits:
            print(logit)
            if logit==largest_logit and 1 not in token_proba:
                token_proba.append(1)
            else:
                token_proba.append(0)
        return token_proba
        # return [1 if logit==largest_logit else 0 for logit in logits]
    softmax_logits = [math.exp((logit-largest_logit)/temperature) for logit in logits]
    sum_exp = sum(softmax_logits)
    
    token_proba = [logit/sum_exp for logit in softmax_logits]
    if top_p==1.0:
        return token_proba
    else:

        sorted_index = sorted(range(len(token_proba)), key=lambda i:(-token_proba[i],i))
        sum_proba = 0
        index_list = []
        for index in sorted_index:
            sum_proba+=token_proba[index]
            index_list.append(index)
            if sum_proba>=top_p:
                break
        token_proba_rescaled = [0]* len(token_proba)
        for index in index_list:
            token_proba_rescaled[index] = token_proba[index]/sum_proba

        return token_proba_rescaled 

def sample(probs, u):
    """The index chosen by a uniform number u in [0, 1)."""
    
    sum_probs = 0

    for index in range(len(probs)):
        sum_probs+=probs[index]
        if sum_probs >= u and sum_probs!=0:
            return index 


