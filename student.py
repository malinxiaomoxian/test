students = [
    {"name": "张伟", "score": 88, "subject": "数学"},
    {"name": "王芳", "score": 92, "subject": "数学"},
    {"name": "李娜", "score": 76, "subject": "数学"},
    {"name": "刘洋", "score": 95, "subject": "英语"},
    {"name": "陈静", "score": 61, "subject": "英语"},
]
def get_leve(students):
    leve_group={}
    for student in students:
        if student["score"]>90:
            leve_group.setdefault("优秀",[]).append(student["name"])
        elif student["score"]>80:
            leve_group.setdefault("良好",[]).append(student["name"]) 
        elif student["score"]>60:
            leve_group.setdefault("及格",[]).append(student["name"])
        elif student["score"]>0:
            leve_group.setdefault("不及格",[]).append(student["name"])
    return leve_group
print(get_leve(students))

def leve_one(students):
    n=0
    for student in students:
        if student["score"]>60:
            n=n+1
        if n==0:
            return 0.0
            
    return round(n/len(students)*100,1)      
print(f"{leve_one(students)}%")    

def avge(students):
    subjects={}
    avge_score={}
    for student in students:
        subjects.setdefault(student["subject"],[]).append(student["score"])
    for k,v in subjects.items():
        avge_score[k]=round(sum(v)/len(v),1)
    return avge_score
print(avge(students))    
    