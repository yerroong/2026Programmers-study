def solution(num_list):
    if len(num_list) >= 11:
        answer = 0
        for i in range(len(num_list)):
            answer+=num_list[i]
        # for x in num_list:
        #     answer += x
    else:
        answer = 1
        for i in range(len(num_list)):
            answer*=num_list[i]
    return answer

# import math
# def solution(num_list):
#     return sum(num_list) if len(num_list) >= 11 else math.prod(num_list)