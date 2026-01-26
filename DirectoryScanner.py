#this program takes in a directory and reads all files inside, 
#outputting a file with information about each, as well as other details.

import os
import csv
import time

#dictionaries to store files with similar extensions

def process_files(fileList):
        validExtensions = ['txt', 'csv', 'xml', 'kml', 'pdf', 'png', 'py']
        maxSize = 0
        maxName = ''
        for file in fileList:
            size = os.path.getsize(directory + '\\\\' + file)
            sort_files(file, validExtensions)
            if(size > maxSize):
                maxSize = size
                maxName = file    
        #add headers for each extension
        add_headers()          
        return maxSize, maxName

def sort_files(file, validExtensions):
    #define lists for each extension
    fileAttributes = file.split('.')
    if(validExtensions.__contains__(fileAttributes[len(fileAttributes)-1])): #only process if a valid extension
        extension = fileAttributes[len(fileAttributes)-1]
        put_file_in_list(file, extension)
    else:
        otherFiles.append(file)

    for fileList in masterFileSet:
        fileList.sort()  
    return None

def put_file_in_list(file, extension):
    match extension:
        case 'txt':
            txtList.append(file)
        case 'csv':
            csvList.append(file)
        case 'kml':
            kmlList.append(file)
        case 'xml':
            xmlList.append(file)
        case 'pdf':
            pdfList.append(file)
        case 'png':
            pngList.append(file)
        case 'py':
            pyList.append(file)
    return None

def add_headers():
    txtList.insert(0, 'txt')
    csvList.insert(0, 'csv')
    kmlList.insert(0, 'kml')
    xmlList.insert(0, 'xml')
    pdfList.insert(0, 'pdf')
    pngList.insert(0, 'png')
    pyList.insert(0, 'py')
    otherFiles.insert(0, 'Other')
    return None

def getMaxSize(fileList):
    maxSize = 0
    maxName = ''
    for file in fileList:
        size = os.path.getsize(directory + '\\\\' + file)
        if(size > maxSize):
            maxSize = size
            maxName = file
    return maxSize, maxName

def get_file_size(file):
    fileSize = os.path.getsize(directory + '\\\\' + file)
    suffix = 'Byte(s)'
    if(fileSize > 1000000000):
        suffix = 'GB'
        fileSize = fileSize / 1000000000
    elif(fileSize > 1000000):
        suffix = 'MB'
        fileSize = fileSize / 1000000
    elif(fileSize > 1000):
        suffix = 'KB'
        fileSize = fileSize / 1000
    return fileSize, suffix

#start of main ------------------------------------------------------------------------------------------------------

txtList = []
csvList = []
xmlList = []
kmlList = []
pdfList = []
pngList = []
pyList = []
otherFiles = []
masterFileSet = [txtList, csvList, xmlList, kmlList, pdfList, pngList, pyList, otherFiles]

validFile = False
while(not validFile):
    directory = input('Please enter a directory to scan: ')
    if(os.path.exists(directory)):
        validFile = True

CSVName = input('Please enter the name of the CSV file to be created: ')

print('Scanning for txt, csv, xml, kml, pdf, png, and py files...')
print(f'Here are the files in {directory}: {os.listdir(directory)}')
maxFileSize, largestFileName = process_files(os.listdir(directory))

print(f'The largest file is {largestFileName} with a size of {maxFileSize} bytes.')

#output the data (largest file, number and names of each file extension, etc.) into another file
#in addition, output file size as GB, MB, KB, Bytes, etc instead of just bytes


#write the file to CSV!

#create a list of lists
CSVWriter = []
headerList = ['Files', 'File Size', 'Path', 'Creation Date', 'Last Modified']
CSVWriter.append(headerList)
for fileList in masterFileSet:
    #exclude non present file extensions
    if(len(fileList) > 1):
        i = 1
        for file in fileList:
            tempList = []
            if(i == 1):
                tempList.append(file + ' Files:')
            else:
                tempList.append(file)
                fileSize, suffix = get_file_size(file)
                tempList.append(f'{fileSize} {suffix}')
                tempList.append(os.path.abspath(directory + '\\\\' + file))
                tempList.append(time.ctime(os.path.getctime(directory + '\\\\' + file)))
                tempList.append(time.ctime(os.path.getmtime(directory + '\\\\' + file)))
            CSVWriter.append(tempList)
            i = i + 1

try:
    with open(f'{CSVName}.csv', mode="w", newline="", encoding="utf-8") as file: 
        writer = csv.writer(file)
        writer.writerows(CSVWriter)
    print(f"CSV file '{CSVName}' written successfully.")
except OSError as e:
    print(f"Error writing file: {e}")
        
    #ISTALL ANTIIRUS

