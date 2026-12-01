n = int(input())


score_li = []

class score:
    def __init__(self, n, s1, s2, s3):
        self.n = n
        self.s1 = s1
        self.s2 = s2
        self.s3 = s3

for _ in range(n):
    student_input = input().split()
    n, s1, s2, s3 = student_input
    score_li.append(score(n, int(s1), int(s2), int(s3)))

score_li.sort(key=lambda x : x.s1+x.s2+x.s3)

for s in score_li :
    print(s.n, s.s1, s.s2, s.s3)


# Please write your code here.
