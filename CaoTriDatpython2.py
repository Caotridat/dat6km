#!/usr/bin/env python
# coding: utf-8

# In[2]:


a=1
b=2
c=3
print(a, b, c)
print(f"a={a}, b={b}, c={c}")


# In[8]:


if a==0:
    if b==0:
        if c==0:
            print("Phương trình có vô số nghiệm")
        else:
            print("Phương trình vô nghiệm")
    else:
        x=-c/b
        print(f"Phương trình bậc nhất có nghiệm duy nhất: x={x}")
else:
    x=-c/b
    print(f"Phương trình bậc nhất có nghiệm duy nhất: x={x}")


# In[14]:


delta=b**2-4*a*c
if delta>0:
    x1=(-b+math.sqrt(delta))/(2*a)
    x2=(-b-math.sqrt(delta))/(2*a)
    print(f"Phương trình có hai nghiệm phân biệt: x1={x1}, x2={x2}")
elif delta==0:
     x=-b/(2*a)
     print(f"Phương trình có nghiệm kép: x={x}")
else:
     print(f"Phương trình vô nghiệm trong tập số thực.")


# In[ ]:




