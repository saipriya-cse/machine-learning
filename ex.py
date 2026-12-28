# import matplotlib.pyplot as plt

# subject = ["python", "java", "english", "maths"]
# student = [10, 20, 30, 40]

# plt.pie(student, labels=subject, autopct="%1.0f%%")
# plt.show()


# import matplotlib.pyplot as plt
# dep=["it","Hr","sales","finance"]
# emp=[40,20,25,15]
# colors=["red","green","blue","orange"]
# explode=[0.2,0,0,0.7]
# plt.pie(emp,labels=dep,autopct="%1.1f%%",explode=explode,colors=colors,startangle=90)
# plt.show() # explode

# import matplotlib.pyplot as plt
# hours=[1,2,3,4,5,6]
# marks=[34,56,45,67,89,88]
# plt.scatter(hours,marks)
# plt.xlabel("hours")
# plt.ylabel("study")
# plt.title("scatter graph")
# plt.show()#scatter graph


# import numpy as np
# A=np.array([2,3,4])
# B=np.array([1,5,2])
# print(np.dot(A,B)) # dot product

#multiplications of two products#
# import numpy as np
# A=np.array([[2,3],[4,5]])
# B=np.array([[1,2],[3,5]])
# print(A@B)   # we use @ symbol for cross multiplication


# import numpy as np
# A=np.array([[2,3],[4,5]])
# result=np.linalg.det(A)
# print(result)


# import numpy as np
# A=np.array([[2,3,4],[4,5,7],[3,4,5]])
# result=np.linalg.det(A)
# print(result)

# import numpy as np
# A=np.array([[2,3],[3,2]])
# B=np.array([8,7])
# result=np.linalg.solve(A,B)
# print(result)


# import numpy as np
# a=1
# b=-5
# c=6
# result=np.roots([a,b,c])
# print(result)