import os
import platform
import shutil
import subprocess
from pathlib import Path


class FileManager:

    @staticmethod
    def copy_item(source, destination):
        source = Path(source)
        destination = Path(destination)

        target = destination / source.name

        if source.is_dir():
            shutil.copytree(source, target)
        else:
            shutil.copy2(source, target)

        return str(target)

    @staticmethod
    def move_item(source, destination):
        source = Path(source)
        destination = Path(destination)

        target = destination / source.name

        shutil.move(str(source), str(target))

        return str(target)

    @staticmethod
    def delete_item(path):
        path = Path(path)

        if path.is_dir():
            path.rmdir()
        else:
            path.unlink()

    @staticmethod
    def rename_item(old_path, new_name):
        old_path = Path(old_path)

        new_path = old_path.parent / new_name

        old_path.rename(new_path)

        return str(new_path)

    @staticmethod
    def create_folder(directory):
        directory = Path(directory)

        folder = directory / "New Folder"

        counter = 1

        while folder.exists():
            folder = directory / f"New Folder ({counter})"
            counter += 1

        folder.mkdir()

        return str(folder)

    @staticmethod
    def open_file(path):
        file = Path(path)

        if not file.exists():
            return

        try:
            system = platform.system()

            if system == "Windows":
                os.startfile(file)

            elif system == "Darwin":
                subprocess.run(["open", str(file)])

            else:
                subprocess.run(["xdg-open", str(file)])

        except Exception as e:
            print("Error:", e)