'''# directory  listing in legacy versions
import  os  
entries =  os.listdir("C:/Users/Admin/Downloads")
for entry in  entries:
    print(entry)


#listing  directories in modern versions 
entries = os.scandir("C:/Users/Admin/Downloads")
with os.scandir("C:/Users/Admin/Downloads") as entries:
    for  entry in entries:
        print(entry)


# List all  files in a  directory using  os.listdir 
basepath = "C:/Users/Admin/Downloads"
for  entry in os.listdir(basepath):
    if  os.path.isfile(os.path.join(basepath,entry)):
        print(entry)
'''

# now  to the  automation  

# scandir → scans files and folders inside a directory
# rename → renames files or directories

# splitext → separates filename from its extension
# exists → checks if a file or folder exists
# join → safely combines directory paths
# move → moves files or folders from one location to another
# sleep → pauses program execution for a specified number of seconds
# logging → records program activity, errors, and events for debugging
from os import scandir, rename
from os.path import splitext, exists, join
from shutil import move
from time import sleep

import logging
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler




source_dir = "C:/Users/Admin/Downloads"
dest_dir_music = "C:/Users/Admin/Music"
dest_dir_video = r"C:\Users\Admin\Videos"
dest_dir_image = r"C:\Users\Admin\Pictures"
dest_dir_documents = r"C:\Users\Admin\Documents"
dest_dir_documents_excel = r"C:\Users\Admin\Documents\Datasets"
dest_dir_documents_pdf = r"C:\Users\Admin\Documents\PDF"
dest_dir_sfx = r"C:\Users\Admin\Music\SFX"

# ? supported image types
image_extensions = [".jpg", ".jpeg", ".jpe", ".jif", ".jfif", ".jfi", ".png", ".gif", ".webp", ".tiff", ".tif", ".psd", ".raw", ".arw", ".cr2", ".nrw",
                    ".k25", ".bmp", ".dib", ".heif", ".heic", ".ind", ".indd", ".indt", ".jp2", ".j2k", ".jpf", ".jpf", ".jpx", ".jpm", ".mj2", ".svg", ".svgz", ".ai", ".eps", ".ico"]
# ? supported Video types
video_extensions = [".webm", ".mpg", ".mp2", ".mpeg", ".mpe", ".mpv", ".ogg",
                    ".mp4", ".mp4v", ".m4v", ".avi", ".wmv", ".mov", ".qt", ".flv", ".swf", ".avchd"]
# ? supported Audio types
audio_extensions = [".m4a", ".flac", ".mp3", ".wav", ".wma", ".aac"]
# ? supported Document types
document_extensions = [ ".docx", ".odt", ".ppt", ".pptx"]
# excel  files  to move  to a  different  folder in  documents
document_extensions_excel = [".xls", ".xlsx"]
# pdf  files  to moeve  to a diff  folder in  documents
document_extensions_pdf = [".pdf", ".doc"]



def make__unique(dest, name):
    filename, extension =  splitext(name)
    counter = 1
    # *IF  FILES EXISTS, ADDS  NUMBER  TO THE  END OF THE  FILENAME 
    while exists(f"{dest}/{name}"):
        name= f"{filename}({str(counter)}){extension}"
        counter += 1
    return name


def move_file(dest, entry, name):
    if  exists(f"{dest}/{name}"):
       unique_name = make__unique(dest, name)
       oldName = join(dest, name)
       newName = join(dest, unique_name)
       rename(oldName, newName)
    move(entry,dest)





class MoverHandler(FileSystemEventHandler):
    # ? THIS FUNCTION WILL RUN WHENEVER THERE IS A CHANGE IN "source_dir"
    # ? .upper is for not missing out on files with uppercase extensions
    def on_modified(self, event):
        with scandir(source_dir) as entries:
            for entry in entries:
                name = entry.name
                self.check_audio_files(entry, name)
                self.check_video_files(entry, name)
                self.check_image_files(entry, name)
                self.check_document_files(entry, name)

    def check_audio_files(self, entry, name):  # * Checks all Audio Files
        for audio_extension in audio_extensions:
            if name.endswith(audio_extension) or name.endswith(audio_extension.upper()):
                if entry.stat().st_size < 10_000_000 or "SFX" in name:  # ? 10Megabytes
                    dest = dest_dir_sfx
                else:
                    dest = dest_dir_music
                move_file(dest, entry, name)
                logging.info(f"Moved audio file: {name}")

    def check_video_files(self, entry, name):  # * Checks all Video Files
        for video_extension in video_extensions:
            if name.endswith(video_extension) or name.endswith(video_extension.upper()):
                move_file(dest_dir_video, entry, name)
                logging.info(f"Moved video file: {name}")

    def check_image_files(self, entry, name):  # * Checks all Image Files
        for image_extension in image_extensions:
            if name.endswith(image_extension) or name.endswith(image_extension.upper()):
                move_file(dest_dir_image, entry, name)
                logging.info(f"Moved image file: {name}")

    def check_document_files(self, entry, name):  # * Checks all Document Files
        for documents_extension in document_extensions:
            if name.endswith(documents_extension) or name.endswith(documents_extension.upper()):
                move_file(dest_dir_documents, entry, name)
                logging.info(f"Moved document file: {name}")

    def check_document_files_excel(self, entry, name):  # * Checks all Document Files
        for documents_extension_excel in document_extensions_excel:
            if name.endswith(documents_extension_excel) or name.endswith(documents_extension_excel.upper()):
                move_file(dest_dir_documents_excel, entry, name)
                logging.info(f"Moved document file: {name}")

           
    def check_document_files_PDF(self, entry, name):  # * Checks all Document Files
        for documents_extension_PDF in document_extensions_pdf:
            if name.endswith(documents_extension_PDF) or name.endswith(documents_extension_PDF.upper()):
                move_file(dest_dir_documents_pdf, entry, name)
                logging.info(f"Moved document file: {name}")



# ! NO NEED TO CHANGE BELOW CODE
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO,
                        format='%(asctime)s - %(message)s',
                        datefmt='%Y-%m-%d %H:%M:%S')
    path = source_dir
    event_handler = MoverHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True)
    observer.start()
    try:
        while True:
            sleep(10)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
    
