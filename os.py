import os

count =0
for root,dirs,files in os.walk("D:\python"):
    count += len(files)
print("total number of files",count)
