Hello dear viewers,  
After a lot of struggle, I finally managed to release the update.
The biggest one, by far, added a lot of new concepts, features, improvements, and fixes to the program and to the project as well.  
Many mechanics and programming principles that were nonexistent until recently have been introduced within the project.  
I’m in a very stressful period but I’ll try to do my best and continue building upon the foundation that the update established.  

![ETE_logo](https://user-images.githubusercontent.com/95249974/181734159-96e38456-fd13-44e2-907b-83b8b45f5dbc.png)

## Features 🔥
Work with files - save, open, make a new & many more 💾.  
Advanced file actions - print, compare, statistics, import, merge  🖨️.  
Change the style of your text with fonts, sizes, colors & typefaces 🗚.  
Listen to your writings & write through speaking 📣.  
Edit your text with many ordinary, advanced & fun tools 🔧.  
Stunning extras - web scraper, calculator & many more 📩.  
Analyze your document with a natural language processor 📄.  
Program with an integrated development environment 🤖.  
Many settings and customization options to the software itself ⚙️.  
Adjustments to the users - unique modes, saved options, self-repair 🖇️.  
Enjoy two unique night modes 🌙.  

## Pop-up Toolkit 🧰
EgonTE includes over 20 mini-apps to help with every task:

| Category | Tools |
| :--- | :--- |
| **Utilities** | Calculator, Virtual Keyboard, Clipboard History, Unit Converter |
| **Web** | Web Scraper, Weather App, Google Translate, Email Client |
| **Dev** | Git Manager, Encryption, Regex Helper, Template Generator |
| **Creative** | Handwriting Pad, Text Decorators, Symbol Picker |

## Quick preview 💎
![ete_1 12_preview](https://github.com/Ariel4545/text_editor/assets/95249974/4d2afa04-acdb-43ed-bd3c-cfafcd9bb3c4)
__(footage taken from the early development of 1.12.1 version)__

## Personal goal 🌟
My goal with this project is to learn the Python eco-system and tkinter while having fun  
and to take tkinter to its limits by implementing many unique things within the process of building this long project.  
In addition, after I shared this project I also wanted to create a good GitHub repository by making it organized and presenting the project well.  

## Tested on
<img src="https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" />

## Built With 🛠️
<img src="https://img.shields.io/badge/Python-FFD43B?style=for-the-badge&logo=python&logoColor=blue" />  <img src="https://img.shields.io/badge/GUI-Tkinter-00599C?style=for-the-badge&logo=python&logoColor=white" />  
<img src="https://img.shields.io/badge/NLP-SpaCy-09a3d5?style=for-the-badge&logo=spacy&logoColor=white" />

## How to Run 🏃
Use **Python 3.14** with Tkinter support.

On Linux/macOS:

```bash
python3.14 -m venv .venv1
source .venv1/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python EgonTE.py
```

On Windows, create the environment with `py -3.14 -m venv .venv1` and activate it with `.venv1\Scripts\activate`, then use the same pip and run commands.

On Linux, building PyAudio requires a C compiler, Python headers matching your interpreter, and PortAudio headers (`build-essential` and `portaudio19-dev` on Debian/Ubuntu). Tkinter must also be available in your Python installation. OCR and speech output additionally need native tools such as Tesseract and eSpeak; those features are optional.

For document templates and translation, install the supported optional backends:

```bash
python -m pip install "docform==1.0.2" "jinja2>=3.1.6" deep-translator
```

Other integrations are listed in `requirements-optional.txt` and can be installed individually. The legacy googletrans version is excluded on Python 3.13+; the translator supports deep-translator on Python 3.14. Translation depends on the provider's availability and rate limits. Dictionary lookups use the [Free Dictionary API](https://dictionaryapi.dev/) through requests.

Custom Word templates use docform 1.0.2 with sandboxed rendering and XML escaping. The fixed version keeps generation consistent across installations. For optional checksum verification, install `python-docx`, `jinja2>=3.1.6`, `lxml` and `packaging`, then run `python -m pip install --no-deps --only-binary=:all: --require-hashes -r requirements-docform.txt`.

For NLP features, install the English model and keep NLTK data inside the environment:

```bash
python -m spacy download en_core_web_sm
python -m nltk.downloader -d .venv1/nltk_data wordnet words punkt_tab averaged_perceptron_tagger_eng
```

Keep `.venv1/`, `.idea/`, Python caches, and `EgonTE_settings.json` local. In PyCharm, select the existing `.venv1` interpreter (`.venv1/bin/python` on Linux/macOS or `.venv1\Scripts\python.exe` on Windows).

To run the regression checks, install the core requirements and `requirements_dev.txt`, then run `python -m pytest -q`. Tests that render Word templates skip if the optional docform package is absent; install the template dependencies above to run those checks too. On a Linux machine without a display, use `xvfb-run -a python -m pytest -q`.

## 🕰️ History & Prototypes
Interested in the journey? You can explore the early development history and prototype versions of EgonTE here:

*   📂 **[Project Archive (Google Drive)](https://drive.google.com/drive/folders/198UXDgf7o3Juqkd-CtJOGqjPYZ_Q4mAq?usp=sharing)** - *Access older builds and prototype versions.*
