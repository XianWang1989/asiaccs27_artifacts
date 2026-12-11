import os
import subprocess

# Example Django static file collection with permission fix
def fix_static_permissions_and_collect():
    static_path = '/path/to/your/static/'
    project_path = '/path/to/your/project/'

    os.makedirs(static_path, exist_ok=True)
    subprocess.run(['chown', '-R', 'www-data:www-data', static_path], check=True)
    subprocess.run(['chmod', '-R', '755', static_path], check=True)

    # Run collectstatic as www-data
    subprocess.run(['sudo', '-u', 'www-data', 'python', 'manage.py', 'collectstatic', '--noinput'],
                   cwd=project_path,
                   check=True)

if __name__ == '__main__':
    fix_static_permissions_and_collect()
