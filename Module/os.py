import os

print(os.name)
print(os.getcwd())
print(os.listdir('.'))
print(os.environ)
print(os.path.exists('file.txt'))
print(os.path.isfile('file.txt'))
print(os.path.isdir('folder'))
print(os.makedirs('new_folder', exist_ok=True))
print(os.rmdir('new_folder'))
print(os.environ.get('HOME'))