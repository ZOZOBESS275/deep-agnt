def split_prompt(system):
    
    index = system.find('\n\n')
    if index== -1:
        return system, ""

    return system[:index+2], system[index+2:]


def longestCommonPrefix_binary(strs):
    if not strs:
        return ""

    # Helper function to check if all strings have the given prefix
    def is_common_prefix(length):
        str0, count = strs[0][:length], len(strs)
        return all(strs[i][:length] == str0 for i in range(1, count))

    # Binary search for the smallest length at which not all strings match
    min_length = min(len(s) for s in strs)
    low, high = 1, min_length
    
    while low <= high:
        mid = (low + high) // 2
        if is_common_prefix(mid):
            low = mid + 1
        else:
            high = mid - 1
            
    return strs[0][:(low + high) // 2]

def cacheable_share(systems):
    
    if len(systems)<2:
        return 0.0

    prefix = longestCommonPrefix_binary(systems)
    char_length=0

    for system in systems:
        if system=='':
            return 0.0
        char_length+=len(system)

    mean_char = char_length/len(systems)
    return round(len(prefix)/mean_char,3)
