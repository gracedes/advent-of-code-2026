import os
import shutil
import sys
from aocd import get_data

YEAR = 2026

def j(path):
    return os.path.join('solutions', path)

def download():
    days = [x for x in os.listdir('solutions') if os.path.isdir(j(x)) and not '__pycache__' in x]
    for day in days:
        if not os.path.exists(os.path.join(j(day), 'input.txt')):
            print('Downloading', day)
            data = get_data(day=int(day.replace('day', '')), year=YEAR)
            with open(os.path.join(j(day), 'input.txt'), 'w') as f:
                f.write(data)

if __name__ == '__main__':
    if (len(sys.argv) > 1 and sys.argv[1] == "download"):
        download()
        exit()
    folders = os.listdir('solutions')
    newest_day = max([int(x.replace('day', '')) for x in folders if x.startswith('day')], default=0) + 1

    source_file = 'template.py'
    target_folder = os.path.join('solutions', f'day{newest_day}')
    target_file = os.path.join(target_folder, 'main.py')
    os.makedirs(target_folder, exist_ok=False)
    shutil.copyfile(source_file, target_file)
    shutil.copyfile(os.path.join('solutions', '__init__.py'), os.path.join(target_folder, '__init__.py'))

    data = get_data(day=newest_day, year=YEAR)
    with open(os.path.join(target_folder, 'input.txt'), 'w') as f:
        f.write(data)
