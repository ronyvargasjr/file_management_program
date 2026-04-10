#Need a way to access files in the computer
#Need a way to do something whenever there is a change in a folder

import os
import shutil
import glob
import sys
import logging
# from watchdog.observers import Observer
# from watchdog.events import LoggingEventHandler
from pathlib import Path

download_dir = r"C:\Users\ronyv\Downloads"
audio_dir = r"C:\Users\ronyv\Downloads\audio"
image_dir = r"C:\Users\ronyv\Downloads\images"
video_dir = r"C:\Users\ronyv\Downloads\video"
fdmprinter_dir = r"C:\Users\ronyv\Downloads\3D-Printing"
misc_dir = r"C:\Users\ronyv\Downloads\miscellaneous"


def create_dir(directory):
    try:
        os.mkdir(f"{directory}")
    except FileExistsError as exc:
        print(exc)


def move_file(file_to_move, move_to_dir):
    shutil.move(f"{download_dir}\{file_to_move}", move_to_dir)


#access files in computer
enteries = os.listdir(download_dir)         #create list of directories/files in directory
for entry in enteries:                      #for every directory/file in the list
    if entry.endswith(".mp4"):              #if it ends with MP4   
        create_dir(video_dir)
        move_file(entry, video_dir)
        print(entry)                        #print that directory/file
    elif entry.endswith(".pdf"):
        print(entry)
                                




def detect_file_type():
    pdf_file = glob.glob("*.pdf")
    return pdf_file

# for file_name in detect_file_type():
#     print(file_name)






# class file_management():
#     with os.scandir(download_dir) as entries:
#         for entry in entries:
#             name = entry.name
#             dest = 
    


# if __name__ == "__main__":
#     logging.basicConfig(level=logging.INFO,
#                         format='%(asctime)s - %(message)s',
#                         datefmt='%Y-%m-%d %H:%M:%S')
#     path = sys.argv[1] if len(sys.argv) > 1 else '.'
#     event_handler = LoggingEventHandler()
#     observer = Observer()
#     observer.schedule(event_handler, path, recursive=True)
#     observer.start()
#     try:
#         while observer.isAlive():
#             observer.join(1)
#     finally:
#         observer.stop()
#         observer.join()