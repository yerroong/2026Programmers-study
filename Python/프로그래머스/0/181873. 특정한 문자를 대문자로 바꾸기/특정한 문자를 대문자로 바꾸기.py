def solution(my_string, alp):
    return my_string.replace(alp, alp.upper()) # replace(old, new)
    # answer = ""
    #     for ch in my_string:
    #         if ch == alp:
    #             answer += ch.upper()
    #         else:
    #             answer += ch
    #     return answer