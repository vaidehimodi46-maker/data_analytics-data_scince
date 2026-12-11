# what is file handling in pythonn ?

1. file hangling is used to refers to the proess of reading file or writinng on file there we used file handling

2. it allows you to interact with files on your computer,enabling you to stored and retrieve data persistently

3. file haandling is used to read | write | data to files , which can be useful for tasks such as loggin data storage and configuration management

4. file handling is used to read | write on text files, binary files,csv,excel files data read and write via file handling in python

5. python provides some inbuilt function used in file handling that can be easy to work with files to write | generate or create a files

# function used in file handling in python...

-**open() :** open a file amd return a file object
-**read() :** read the content of file
-**write() :** write data to a file
-**close() :** close a open file
-**with** is a statements used in file handling that can be automatically close the file after there suits finished 

-**seek() :** move the file pointer to a specific position in the file
-**tell() :** returns the current position of the file pointer 
-**flush() :**flushes the internal buffer that can be all data write on file
-**readline():**read one line 
-**readlines():**read all line and return all files
-**writelines():**
-**truncate():**
-**os.remove():**delete a file from file system
-**os.rename():**rename a file from the file systems
-**os.path.direname():**return a directory name of a file 

# file handling used same mode to read| write | append data on file 

**mode in file handling**

-**r**: read mode is used to open file and read content if file does not exist can not create a new file

-**r+**: read and write mode is used to open file and read | write content if file does not exist can not create a new file

-**w**: write mode is used to open file and used for writing mode 