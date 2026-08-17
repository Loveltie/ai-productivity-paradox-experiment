# Coding Experiment Setup

This is the materials folder for a short coding exercise, part of a bachelor thesis study on AI tools and developer skills (UE Potsdam).

## Before the session

1. **Check Python 3 is installed.**
   Open a terminal and run:
   ```
   python3 --version
   ```
   You should see Python 3.x. If not installed, get it from https://www.python.org/downloads/

2. **Install the dependencies.**
   ```
   pip install tinydb pytest
   ```
   (If you get a permissions error, try `pip install --user tinydb pytest`.)

3. **Confirm the install worked.**
   ```
   python3 -c "import tinydb; print('ok')"
   ```
   Should print `ok`.

4. **TinyDB documentation**, in case you want to read it during the session (allowed in both conditions):
   https://tinydb.readthedocs.io/en/latest/

## Files in this folder

- `task_1.py` — Task 1 skeleton (event guest list). You'll fill in three functions.
- `task_2.py` — Task 2 skeleton (library book tracker). Same structure as Task 1.
- `test_task_1.py` — automated checks for Task 1.
- `test_task_2.py` — automated checks for Task 2.

Each task file has the setup already done for you (the database and the initial records). Your job is to implement the three functions marked `# TODO: implement`. Do not change function names or how many arguments they take.

## During the session

You'll complete both tasks, 15 minutes each.

**Important: the two tasks have different rules.**

For one task you may use an AI assistant. For the other you may not. I'll tell you clearly which condition applies before each task starts.

- **AI condition:** you may use the AI assistant I provide, plus the TinyDB documentation.
- **No-AI condition:** you may use the TinyDB documentation, but no AI assistant of any kind (no ChatGPT, Copilot, Claude, autocomplete suggestions, or similar).

If your editor has AI autocomplete built in (GitHub Copilot, Cursor, IntelliJ AI Assistant, etc.), please **turn it off before the session** so it doesn't run during the no-AI task. A plain editor is ideal.

After each task, I'll ask you to briefly explain your code out loud, about 3 minutes. This isn't a test of memory, just walk me through what you wrote.

## Checking your own work (optional)

If you want to check a task yourself before time is up:
```
python3 -m pytest test_task_1.py -v
```
(or `test_task_2.py` for the other task)

This is just for your own reference, feel free to use it if it helps, but it's not required.
