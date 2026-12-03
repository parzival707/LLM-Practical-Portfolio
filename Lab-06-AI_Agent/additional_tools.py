
from datetime import datetime
from pathlib import Path
import subprocess



def get_date_time():
    current = datetime.now()
    return current.strftime("%d %B %Y, %I:%M %p")



def open_notepad(text):
    file_path = Path(__file__).parent / "notepad_test.txt"

    file_path.write_text(text, encoding="utf-8")

    subprocess.Popen(["notepad.exe", str(file_path)])

    return "Notepad opened successfully!"



print("Current Date and Time:")
print(get_date_time())


print("\nTesting Notepad:")
print(open_notepad("Hello Students"))
