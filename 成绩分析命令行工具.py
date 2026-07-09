import numpy as np
students=[]
scores=np.array([])
while True:
    print('='*50)
    print('成绩分析系统')
    print('='*50)
    choose=input('1.成绩数据录入\n2.成绩统计分析\n3.学生成绩排名\n4.成绩等级划分\n5.分析结果输出\n6.退出\n请选择:')
    if choose=='1':
        n=int(input('请输入学生人数:'))
        scores=np.zeros(n, dtype=float)
        for i in range(n):
            name=input(f'请输入第{i+1}个学生的姓名:')
            while True:
                try:
                    score=float(input(f'请输入{name}的成绩:'))
                    students.append(name)
                    scores[i]=score
                    break
                except ValueError:
                    print('输入错误,请输入数字!')
        print('录入成功!')
    elif choose=='2':
        if len(scores)==0:
            print('请先录入成绩!')
            continue
        print('='*50)
        print('成绩统计分析')
        print('='*50)
        print(f'学生人数:{len(students)}')
        print(f'最高分:{np.max(scores):.1f}分')
        print(f'最低分:{np.min(scores):.1f}分')
        print(f'总分:{np.sum(scores):.1f}分')
        print(f'中位数:{np.median(scores):.1f}')
        print(f'标准差:{np.std(scores):.2f}')
    elif choose=='3':
        if len(scores)==0:
            print('请先录入成绩!')
            continue
        print('=' * 50)
        print("学生成绩排名")
        print('=' * 50)
        sorted_idx=np.argsort(scores)[::-1]
        print(f"{'名次':<6}{'姓名':<10}{'成绩':<10}")
        print('-'*50)
        for rank,idx in enumerate(sorted_idx,1):
            print(f'{rank:<6}{students[idx]:<10}{scores[idx]:<10}.1f')
        print('-'*50)
        print(f'总人数:{len(students)}人')
    elif choose=='4':
        if len(scores)==0:
            print('请先录入成绩!')
            continue
        print('='*50)
        print('成绩等级划分')
        print('='*50)
        def get_grade(s):
            if s>=90:
                return '优秀'
            elif s>=80:
                return '良好'
            elif s>=70:
                return '中等'
            elif s>=60:
                return '及格'
            else:
                return '不及格'
        print(f"{'姓名':<10}{'成绩':<10}{'等级':<10}")
        print('-'*50)
        for i in range(len(scores)):
            grade=get_grade(scores[i])
            print(f'{students[i]:<10}{scores[i]:<10.1f}{grade:<10}')
    if choose == "5":
        if len(scores) == 0:
            print("请先录入成绩")
            continue
        with open("成绩报告.txt", "w", encoding="utf-8") as f:
            f.write("成绩报告\n")
            f.write("\n")
            for i in range(len(scores)):
                f.write(students[i] + ": " + str(scores[i]) + "分\n")
            f.write("\n")
            f.write("平均分: " + str(np.mean(scores)) + "\n")
            f.write("最高分: " + str(np.max(scores)) + "分 (" + students[np.argmax(scores)] + ")\n")
            f.write("最低分: " + str(np.min(scores)) + "分 (" + students[np.argmin(scores)] + ")\n")
            f.write("及格人数: " + str(np.sum(scores >= 60)) + "人\n")
        print("成绩报告已生成")
    elif choose == "6":
        print('再见')
        break




