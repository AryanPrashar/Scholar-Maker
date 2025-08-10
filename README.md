#Scholar Maker

A offline AI co-pilot designed to give you a **competitive edge** in your university and scholarship applications
It runs **100% FREE** on your own computer

#Features:

##Automatically accesses your resume text to **extract a structured list** of your most valuable skills
##Implements a **data-driven scoring algorithm** to compare your skills against a database of opportunities
##Provides **constructive feedback** on your essays like a admissions advisor

#Step 1: Get the Code & Install Python
1. **Download the Code:** Click the green < > Code button at the top of this page and select
2. **Download ZIP:** Extract the Scholar-Maker-main.zip file to a convenient location like your Desktop
3. **Install Python:** If you don't have it, download Python from python.org
        - During installation on Windows, make sure to check the box that says **"Add Python to PATH"**

#Step 2: Access the **FREE** AI Engine (Ollama)

1. **Find the AI:** Go to ollama.com
2. **Install Ollama:** Download the application for your operating system
3. **Download the AI Model:** After installing Ollama, it will run in the background
4. **Open the Command Prompt:**Open your command line tool (Terminal on Mac, cmd on Windows) and run the following command to download the *mistral* model:

```shell
ollama run mistral
```
This download is a few gigabytes and may take some time. Once complete, you can close the window

#Step 3: Install Project Dependencies

1. **Open** a new command line window
2. **Navigate** to the project folder
3. **Type** cd (with a space), then drag and drop your Scholar-Maker-main folder onto the window and **press Enter**
4. **Run** the installation command:

```shell
pip install -r requirements.txt
```

#Step 4: How To Use

1. **Ensure Ollama** is running in the background.
2. **Open your command line** and navigate to the Scholar-Maker-main folder again.
3. **Launch** the application with this command:

```shell
streamlit run app.py
```

DONE
