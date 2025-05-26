import os

for root, dirs, files in os.walk('.'):
    if 'migrations' in dirs:
        path = os.path.join(root, 'migrations')
        for filename in os.listdir(path):
            if filename != '__init__.py' and filename.endswith('.py'):
                os.remove(os.path.join(path, filename))
            if filename.endswith('.pyc'):
                os.remove(os.path.join(path, filename))
        print(f"Migrations supprimées dans {path}")
