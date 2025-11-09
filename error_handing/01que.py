#open("new.py","w")
# file=("youtube.txt","w")
# try:
#     file.write("hi guys")
# finally:
#     file.close()    

#this is the simple version of the above code using 'with' keyword
with open("youtube.txt","w") as file:
    file.write("hi guys")