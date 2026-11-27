# Module 4: Python Installation and Development Environment

## 4.1 What is Python?

Python is a high-level programming language known for relatively simple syntax and a wide range of uses: AI, machine learning, data science, web development, automation, healthcare research and data analysis.

## 4.2 Software requirements

| Software | Purpose |
|---|---|
| Windows 11 | Operating system |
| Python 3 | Programming language |
| VS Code | Code editor |
| Python extension | Python support in VS Code |
| Command Prompt or VS Code terminal | Running programmes |

## 4.3 Installing Python

1. Visit the official Python website: https://www.python.org/downloads/
2. Download the latest stable Python 3 release for Windows.
3. Run the installer.
4. On the first installer screen, tick **Add python.exe to PATH**.
5. Select **Install Now**.
6. Wait for the installation to finish.

## 4.4 Check the installation

Open Command Prompt or the VS Code terminal and enter:

```bash
python --version
```

You should see something like `Python 3.x.x`. You can also try:

```bash
py --version
```

If neither works, the usual cause is that "Add python.exe to PATH" was not ticked. Re-run the installer and choose **Modify** or reinstall with that option selected.

## 4.5 Installing VS Code

1. Download VS Code: https://code.visualstudio.com/
2. Install and open it.
3. Open **Extensions**, search for **Python**, and install the Microsoft Python extension.
4. Restart VS Code if necessary.

## 4.6 Create your first Python project

1. Create a folder called `AI_Training`.
2. Open the folder in VS Code.
3. Create a file named `hello_ai.py` containing:

```python
print("Hello, Artificial Intelligence!")
print("I am learning Python.")
print("My goal is to understand AI in healthcare.")
```

4. Run it with the Run button or in the terminal:

```bash
python hello_ai.py
```

Expected output:

```
Hello, Artificial Intelligence!
I am learning Python.
My goal is to understand AI in healthcare.
```

## 4.7 Python virtual environments

A virtual environment keeps each project's packages separate.

```bash
python -m venv venv
```

Activate it in Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Deactivate it:

```bash
deactivate
```

If PowerShell blocks activation, you may need to change the execution policy for your user only:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Only do this on your own computer, and understand that it permits locally created scripts to run.

## Practical assignment

1. Install Python.
2. Install VS Code.
3. Create the `AI_Training` folder.
4. Create `hello_ai.py`.
5. Run your first Python programme.

**Module 4 outcome:** you have a working Python development environment.
