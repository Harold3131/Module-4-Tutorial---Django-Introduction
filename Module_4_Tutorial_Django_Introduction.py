C:\Users\hrogers31>cd djangogirls

C:\Users\hrogers31\djangogirls>myvenv\Scripts\activate

(myvenv) C:\Users\hrogers31\djangogirls>python -m pip install pip
Requirement already satisfied: pip in c:\users\hrogers31\djangogirls\myvenv\lib\site-packages (25.3)

[notice] A new release of pip is available: 25.3 -> 26.0.1
[notice] To update, run: python.exe -m pip install --upgrade pip

(myvenv) C:\Users\hrogers31\djangogirls>~$ pip install -r requirements.txt
'~$' is not recognized as an internal or external command,
operable program or batch file.

(myvenv) C:\Users\hrogers31\djangogirls>pip install -r requirements.txt
Collecting Django~=5.1.2 (from -r requirements.txt (line 1))
  Downloading django-5.1.15-py3-none-any.whl.metadata (4.1 kB)
Collecting asgiref<4,>=3.8.1 (from Django~=5.1.2->-r requirements.txt (line 1))
  Downloading asgiref-3.11.1-py3-none-any.whl.metadata (9.3 kB)
Collecting sqlparse>=0.3.1 (from Django~=5.1.2->-r requirements.txt (line 1))
  Downloading sqlparse-0.5.5-py3-none-any.whl.metadata (4.7 kB)
Collecting tzdata (from Django~=5.1.2->-r requirements.txt (line 1))
  Downloading tzdata-2025.3-py2.py3-none-any.whl.metadata (1.4 kB)
Downloading django-5.1.15-py3-none-any.whl (8.3 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 8.3/8.3 MB 1.7 MB/s  0:00:04
Downloading asgiref-3.11.1-py3-none-any.whl (24 kB)
Downloading sqlparse-0.5.5-py3-none-any.whl (46 kB)
Downloading tzdata-2025.3-py2.py3-none-any.whl (348 kB)
Installing collected packages: tzdata, sqlparse, asgiref, Django
Successfully installed Django-5.1.15 asgiref-3.11.1 sqlparse-0.5.5 tzdata-2025.3

[notice] A new release of pip is available: 25.3 -> 26.0.1
[notice] To update, run: python.exe -m pip install --upgrade pip

(myvenv) C:\Users\hrogers31\djangogirls>django-admin startproject mysite .

(myvenv) C:\Users\hrogers31\djangogirls>python manage.py migrate
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying admin.0001_initial... OK
  Applying admin.0002_logentry_remove_auto_add... OK
  Applying admin.0003_logentry_add_action_flag_choices... OK
  Applying contenttypes.0002_remove_content_type_name... OK
  Applying auth.0002_alter_permission_name_max_length... OK
  Applying auth.0003_alter_user_email_max_length... OK
  Applying auth.0004_alter_user_username_opts... OK
  Applying auth.0005_alter_user_last_login_null... OK
  Applying auth.0006_require_contenttypes_0002... OK
  Applying auth.0007_alter_validators_add_error_messages... OK
  Applying auth.0008_alter_user_username_max_length... OK
  Applying auth.0009_alter_user_last_name_max_length... OK
  Applying auth.0010_alter_group_name_max_length... OK
  Applying auth.0011_update_proxy_permissions... OK
  Applying auth.0012_alter_user_first_name_max_length... OK
  Applying sessions.0001_initial... OK

(myvenv) C:\Users\hrogers31\djangogirls>python manage.py runserver
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
March 12, 2026 - 19:27:43
Django version 5.1.15, using settings 'mysite.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.

[12/Mar/2026 19:29:05] "GET / HTTP/1.1" 200 12068
Not Found: /favicon.ico
[12/Mar/2026 19:29:05] "GET /favicon.ico HTTP/1.1" 404 2208

(myvenv) C:\Users\hrogers31\djangogirls>
(myvenv) C:\Users\hrogers31\djangogirls>
(myvenv) C:\Users\hrogers31\djangogirls>
(myvenv) C:\Users\hrogers31\djangogirls>python manage.py startapp blog

(myvenv) C:\Users\hrogers31\djangogirls>python manage.py makemigrations blog
Traceback (most recent call last):
  File "C:\Users\hrogers31\djangogirls\manage.py", line 22, in <module>
    main()
    ~~~~^^
  File "C:\Users\hrogers31\djangogirls\manage.py", line 18, in main
    execute_from_command_line(sys.argv)
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\core\management\__init__.py", line 442, in execute_from_command_line
    utility.execute()
    ~~~~~~~~~~~~~~~^^
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\core\management\__init__.py", line 382, in execute
    settings.INSTALLED_APPS
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\conf\__init__.py", line 81, in __getattr__
    self._setup(name)
    ~~~~~~~~~~~^^^^^^
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\conf\__init__.py", line 68, in _setup
    self._wrapped = Settings(settings_module)
                    ~~~~~~~~^^^^^^^^^^^^^^^^^
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\conf\__init__.py", line 166, in __init__
    mod = importlib.import_module(self.SETTINGS_MODULE)
  File "C:\Users\hrogers31\AppData\Local\Programs\Python\Python314\Lib\importlib\__init__.py", line 88, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<frozen importlib._bootstrap>", line 1398, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1371, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1342, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 938, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 755, in exec_module
  File "<frozen importlib._bootstrap_external>", line 893, in get_code
  File "<frozen importlib._bootstrap_external>", line 823, in source_to_code
  File "<frozen importlib._bootstrap>", line 491, in _call_with_frames_removed
  File "C:\Users\hrogers31\djangogirls\mysite\settings.py", line 28
    ALLOWED_HOSTS = ['localhost', '127.0.0.1', .pythonanywhere.com']
                                                                  ^
SyntaxError: unterminated string literal (detected at line 28)

(myvenv) C:\Users\hrogers31\djangogirls>python manage.py makemigrations blog
Traceback (most recent call last):
  File "C:\Users\hrogers31\djangogirls\manage.py", line 22, in <module>
    main()
    ~~~~^^
  File "C:\Users\hrogers31\djangogirls\manage.py", line 18, in main
    execute_from_command_line(sys.argv)
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\core\management\__init__.py", line 442, in execute_from_command_line
    utility.execute()
    ~~~~~~~~~~~~~~~^^
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\core\management\__init__.py", line 382, in execute
    settings.INSTALLED_APPS
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\conf\__init__.py", line 81, in __getattr__
    self._setup(name)
    ~~~~~~~~~~~^^^^^^
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\conf\__init__.py", line 68, in _setup
    self._wrapped = Settings(settings_module)
                    ~~~~~~~~^^^^^^^^^^^^^^^^^
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\conf\__init__.py", line 166, in __init__
    mod = importlib.import_module(self.SETTINGS_MODULE)
  File "C:\Users\hrogers31\AppData\Local\Programs\Python\Python314\Lib\importlib\__init__.py", line 88, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<frozen importlib._bootstrap>", line 1398, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1371, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1342, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 938, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 755, in exec_module
  File "<frozen importlib._bootstrap_external>", line 893, in get_code
  File "<frozen importlib._bootstrap_external>", line 823, in source_to_code
  File "<frozen importlib._bootstrap>", line 491, in _call_with_frames_removed
  File "C:\Users\hrogers31\djangogirls\mysite\settings.py", line 28
    ALLOWED_HOSTS = ['localhost', '127.0.0.1', .pythonanywhere.com']
                                                                  ^
SyntaxError: unterminated string literal (detected at line 28)

(myvenv) C:\Users\hrogers31\djangogirls>python manage.py makemigrations blog
Traceback (most recent call last):
  File "C:\Users\hrogers31\djangogirls\manage.py", line 22, in <module>
    main()
    ~~~~^^
  File "C:\Users\hrogers31\djangogirls\manage.py", line 18, in main
    execute_from_command_line(sys.argv)
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\core\management\__init__.py", line 442, in execute_from_command_line
    utility.execute()
    ~~~~~~~~~~~~~~~^^
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\core\management\__init__.py", line 382, in execute
    settings.INSTALLED_APPS
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\conf\__init__.py", line 81, in __getattr__
    self._setup(name)
    ~~~~~~~~~~~^^^^^^
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\conf\__init__.py", line 68, in _setup
    self._wrapped = Settings(settings_module)
                    ~~~~~~~~^^^^^^^^^^^^^^^^^
  File "C:\Users\hrogers31\djangogirls\myvenv\Lib\site-packages\django\conf\__init__.py", line 166, in __init__
    mod = importlib.import_module(self.SETTINGS_MODULE)
  File "C:\Users\hrogers31\AppData\Local\Programs\Python\Python314\Lib\importlib\__init__.py", line 88, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<frozen importlib._bootstrap>", line 1398, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1371, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1342, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 938, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 755, in exec_module
  File "<frozen importlib._bootstrap_external>", line 893, in get_code
  File "<frozen importlib._bootstrap_external>", line 823, in source_to_code
  File "<frozen importlib._bootstrap>", line 491, in _call_with_frames_removed
  File "C:\Users\hrogers31\djangogirls\mysite\settings.py", line 28
    ALLOWED_HOSTS = ['localhost', '127.0.0.1', .pythonanywhere.com']
                                                                  ^
SyntaxError: unterminated string literal (detected at line 28)

(myvenv) C:\Users\hrogers31\djangogirls>python manage.py makemigrations blog
No installed app with label 'blog'.

(myvenv) C:\Users\hrogers31\djangogirls>python manage.py makemigrations blog
No installed app with label 'blog'.

(myvenv) C:\Users\hrogers31\djangogirls>python manage.py makemigrations blog
No installed app with label 'blog'.

(myvenv) C:\Users\hrogers31\djangogirls>mysite/settings.py
'mysite' is not recognized as an internal or external command,
operable program or batch file.

(myvenv) C:\Users\hrogers31\djangogirls>python manage.py makemigrations blog
No installed app with label 'blog'.

(myvenv) C:\Users\hrogers31\djangogirls>python manage.py startapp blog
CommandError: 'blog' conflicts with the name of an existing Python module and cannot be used as an app name. Please try another name.

(myvenv) C:\Users\hrogers31\djangogirls>python manage.py startapp blog
CommandError: 'blog' conflicts with the name of an existing Python module and cannot be used as an app name. Please try another name.

(myvenv) C:\Users\hrogers31\djangogirls>