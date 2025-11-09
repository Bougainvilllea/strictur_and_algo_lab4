import os
import hashlib
from collections import defaultdict

def get_file_hash(file_path):
    hash_md5 = hashlib.md5()
    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    except:
        return None

def find_duplicates(directory):
    if not os.path.isdir(directory):
        print("Ошибка: это не директория")
        return
    
    hash_dict = defaultdict(list)
    
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            file_hash = get_file_hash(file_path)
            if file_hash:
                hash_dict[file_hash].append(file_path)
    
    found = False
    for file_hash, files in hash_dict.items():
        if len(files) > 1:
            found = True
            print(f"\nДубликаты (хеш: {file_hash}):")
            for file_path in files:
                print(f"  {file_path}")
    
    if not found:
        print("Дубликаты не найдены")

def main():
    print("Поиск дубликатов файлов")
    path = input("Введите путь до директории: ").strip().strip('"\'')
    find_duplicates(path)

if __name__ == "__main__":
    main()