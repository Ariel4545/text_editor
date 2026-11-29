from socket import gethostname
import sys


city_list = ['Agra', 'buenos aires', 'Amsterdam', 'los angeles', 'Antalya', 'Athens', 'Atlanta', 'Auckland', 'Bali',
                     'Bangkok', 'Barcelona', 'Beijing', 'Berlin', 'Bogota', 'Boston', 'Brussels', 'Bucharest',
                     'Budapest', 'Cairo', 'hebron', 'mexico city', 'cape town', 'Chennai', 'Chicago',
                     'Copenhagen', 'washington D.C.', 'Dallas', 'tokyo', 'Delhi', 'san diego', 'Dubai', 'Dublin', 'Edinburgh', 'Edirne',
                     'alexandria', 'Florence', 'san francisco', 'Guangzhou', 'Hong kong', 'Honolulu', 'Houston',
                     'Istanbul', 'Jakarta', 'Janeiro', 'Jerusalem', 'Johannesburg', 'Kiev', 'hanoi', 'riyadh', 'mecca']



# symbols translator
MORSE_CODE_MAP = {'A': '.-', 'B': '-...',
                           'C': '-.-.', 'D': '-..', 'E': '.',
                           'F': '..-.', 'G': '--.', 'H': '....',
                           'I': '..', 'J': '.---', 'K': '-.-',
                           'L': '.-..', 'M': '--', 'N': '-.',
                           'O': '---', 'P': '.--.', 'Q': '--.-',
                           'R': '.-.', 'S': '...', 'T': '-',
                           'U': '..-', 'V': '...-', 'W': '.--',
                           'X': '-..-', 'Y': '-.--', 'Z': '--..',
                           '1': '.----', '2': '..---', '3': '...--',
                           '4': '....-', '5': '.....', '6': '-....',
                           '7': '--...', '8': '---..', '9': '----.',
                           '0': '-----', ', ': '--..--', '.': '.-.-.-',
                           '?': '..--..', '/': '-..-.', '-': '-....-',
                           '(': '-.--.', ')': '-.--.-', ' ': '/'
                           }

ROMAN_MAP = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
ROMAN_PAIRS = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
        (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I'),
    ]

LEET_MAP = {
    'A': '4', 'B': '8', 'E': '3', 'G': '6', 'L': '1', 'O': '0', 'S': '5', 'T': '7', 'Z': '2'
}
LEET_MAP_REV = {v: k for k, v in LEET_MAP.items()}

NATO_PHONETIC_MAP = {
    'A': 'Alpha', 'B': 'Bravo', 'C': 'Charlie', 'D': 'Delta', 'E': 'Echo',
    'F': 'Foxtrot', 'G': 'Golf', 'H': 'Hotel', 'I': 'India', 'J': 'Juliett',
    'K': 'Kilo', 'L': 'Lima', 'M': 'Mike', 'N': 'November', 'O': 'Oscar',
    'P': 'Papa', 'Q': 'Quebec', 'R': 'Romeo', 'S': 'Sierra', 'T': 'Tango',
    'U': 'Uniform', 'V': 'Victor', 'W': 'Whiskey', 'X': 'X-ray', 'Y': 'Yankee',
    'Z': 'Zulu',
}

# virtual keyboard
sym_n = ('1', '2', '3', '4', '5', '6', '7', '8', '9', '0',
                 '+', '-', '*', '^', '=', '<', '>', '[', ']',
                 '#', '!', '&', '?', ':', '/', '~')

syn_only = ('`', '_', '|', '$', '@', '£', '€', '¢', '¥', '§',
         '%', '°', r'\'', ';', '"', "'", '®', '¿', 'ƒ',
         '√', '™', '©', '±', '≈', 'Ω', 'Φ')

# text decorators
base_characters = 'abcdefghijklmnopqrstuvwxyz .'
a = '..######..\n..#....#..\n..######..\n..#....#..\n..#....#..\n\n'
b = '..######..\n..#....#..\n..#####...\n..#....#..\n..######..\n\n'
c = '..######..\n..#.......\n..#.......\n..#.......\n..######..\n\n'
d = '..#####...\n..#....#..\n..#....#..\n..#....#..\n..#####...\n\n'
e = '..######..\n..#.......\n..#####...\n..#.......\n..######..\n\n'
f = '..######..\n..#.......\n..#####...\n..#.......\n..#.......\n\n'
g = '..######..\n..#.......\n..#####...\n..#....#..\n..#####...\n\n'
h = '..#....#..\n..#....#..\n..######..\n..#....#..\n..#....#..\n\n'
i = '..######..\n....##....\n....##....\n....##....\n..######..\n\n'
j = '..######..\n....##....\n....##....\n..#.##....\n..####....\n\n'
k = '..#...#...\n..#..#....\n..##......\n..#..#....\n..#...#...\n\n'
l = '..#.......\n..#.......\n..#.......\n..#.......\n..######..\n\n'
m = '..#....#..\n..##..##..\n..#.##.#..\n..#....#..\n..#....#..\n\n'
n = '..#....#..\n..##...#..\n..#.#..#..\n..#..#.#..\n..#...##..\n\n'
o = '..######..\n..#....#..\n..#....#..\n..#....#..\n..######..\n\n'
p = '..######..\n..#....#..\n..######..\n..#.......\n..#.......\n\n'
q = '..######..\n..#....#..\n..#.#..#..\n..#..#.#..\n..######..\n\n'
r = '..######..\n..#....#..\n..#.##....\n..#...#...\n..#....#..\n\n'
s = '..######..\n..#.......\n..######..\n.......#..\n..######..\n\n'
t = '..######..\n....##....\n....##....\n....##....\n....##....\n\n'
u = '..#....#..\n..#....#..\n..#....#..\n..#....#..\n..######..\n\n'
v = '..#....#..\n..#....#..\n..#....#..\n...#..#...\n....##....\n\n'
w = '..#....#..\n..#....#..\n..#.##.#..\n..##..##..\n..#....#..\n\n'
x = '..#....#..\n...#..#...\n....##....\n...#..#...\n..#....#..\n\n'
y = '..#....#..\n...#..#...\n....##....\n....##....\n....##....\n\n'
z = '..######..\n......#...\n.....#....\n....#.....\n..######..\n\n'
sp = '&&&&&&\n&&&&&&\n&&&&&&\n&&&&&&\n\n'
dot = '----..----\n\n'
bash_alph = (a, b, c, d, e, f, g, h, i, j, k, l, m, n, o, p, q, r, s, t, u, v, w, x, y, z,
                   sp, dot)
ascii_dict_bash = {}
for index, ascii_character in enumerate(bash_alph):
    ascii_dict_bash[base_characters[index]] = ascii_character

bin_a = (
    '000000000000\n000111111000\n011000000110\n011000000110\n011111111110\n011000000110\n011000000110\n011000000110\n\n')
bin_b = (
    '000000000000\n011111111000\n011000000110\n011000000110\n011111111000\n011000000110\n011000000110\n011111111000\n\n')
bin_c = (
    '000000000000\n000111111000\n011000000110\n011000000000\n011000000000\n011000000000\n011000000110\n000111111000\n\n')
bin_d = (
    '000000000000\n011111111000\n011000000110\n011000000110\n011000000110\n011000000110\n011000000110\n011111111000\n\n')
bin_e = (
    '000000000000\n011111111110\n011000000000\n011000000000\n011111111100\n011000000000\n011000000000\n011111111110\n\n')
bin_f = (
    '000000000000\n011111111110\n011000000000\n011000000000\n011111111100\n011000000000\n011000000000\n011000000000\n\n')
bin_g = (
    '000000000000\n000111111000\n011000000110\n011000000000\n011000000000\n011000011110\n011000000110\n000111111000\n\n')
bin_h = (
    '000000000000\n011000000110\n011000000110\n011000000110\n011111111110\n011000000110\n011000000110\n011000000110\n\n')
bin_i = (
    '000000000000\n000111111000\n000001100000\n000001100000\n000001100000\n000001100000\n000001100000\n000111111000\n\n')
bin_j = (
    '000000000000\n000001111110\n000000011000\n000000011000\n000000011000\n000000011000\n011000011000\n000111100000\n\n')
bin_k = (
    '000000000000\n011000000110\n011000011000\n011001100000\n011110000000\n011001100000\n011000011000\n011000000110\n\n')
bin_l = (
    '000000000000\n011000000000\n011000000000\n011000000000\n011000000000\n011000000000\n011000000000\n011111111110\n\n')
bin_m = (
    '000000000000\n011000000110\n011110011110\n011001100110\n011001100110\n011000000110\n011000000110\n011000000110\n\n')
bin_n = (
    '000000000000\n011000000110\n011000000110\n011110000110\n011001100110\n011000011110\n011000000110\n011000000110\n\n')
bin_o = (
    '000000000000\n000111111000\n011000000110\n011000000110\n011000000110\n011000000110\n011000000110\n000111111000\n\n')
bin_p = (
    '000000000000\n011111111000\n011000000110\n011000000110\n011111111000\n011000000000\n011000000000\n011000000000\n\n')
bin_q = (
    '000000000000\n000111111000\n011000000110\n011000000110\n011000000110\n011001100110\n011000011000\n000111100110\n\n')
bin_r = (
    '000000000000\n011111111000\n011000000110\n011000000110\n011111111000\n011001100000\n011000011000\n011000000110\n\n')
bin_s = (
    '000000000000\n000111111110\n011000000000\n011000000000\n000111111000\n000000000110\n000000000110\n011111111000\n\n')
bin_t = (
    '000000000000\n011111111110\n000001100000\n000001100000\n000001100000\n000001100000\n000001100000\n000001100000\n\n')
bin_u = (
    '000000000000\n011000000110\n011000000110\n011000000110\n011000000110\n011000000110\n011000000110\n000111111000\n\n')
bin_v = (
    '000000000000\n011000000110\n011000000110\n011000000110\n011000000110\n000110011000\n000110011000\n000001100000\n\n')
bin_w = (
    '000000000000\n011000000110\n011000000110\n011000000110\n011001100110\n011001100110\n011001100110\n000110011000\n\n')
bin_x = (
    '000000000000\n011000000110\n011000000110\n000110011000\n000001100000\n000110011000\n011000000110\n011000000110\n\n')
bin_y = (
    '000000000000\n011000000110\n011000000110\n000110011000\n000001100000\n000001100000\n000001100000\n000001100000\n\n')
bin_z = (
    '000000000000\n011111111110\n000000000110\n000000011000\n000001100000\n000110000000\n011000000000\n011111111110\n\n')
bin_sp = (
    '000000000000\n000000000000\n000000000000\n000000000000\n000000000000\n000000000000\n000000000000\n000000000000\n\n')
bin_n0 = (
    '000000000000\n000111111000\n011000000110\n011000011110\n011001100110\n011110000110\n011000000110\n000111111000\n\n')
bin_n1 = (
    '000000000000\n000001100000\n000111100000\n000001100000\n000001100000\n000001100000\n000001100000\n000111111000\n\n')
bin_n2 = (
    '000000000000\n000111111000\n011000000110\n000000000110\n000000011000\n000001100000\n000110000000\n011111111110\n\n')
bin_n3 = (
    '000000000000\n011111111110\n000000011000\n000001100000\n000000011000\n000000000110\n011000000110\n000111111000\n\n')
bin_n4 = (
    '000000000000\n000000011000\n000001111000\n000110011000\n011000011000\n011111111110\n000000011000\n000000011000\n\n')
bin_n5 = (
    '000000000000\n011111111110\n011000000000\n011111111000\n000000000110\n000000000110\n011000000110\n000111111000\n\n')
bin_n6 = (
    '000000000000\n000001111000\n000110000000\n011000000000\n011111111000\n011000000110\n011000000110\n000111111000\n\n')
bin_n7 = (
    '000000000000\n011111111110\n000000000110\n000000011000\n000001100000\n000110000000\n000110000000\n000110000000\n\n')
bin_n8 = (
    '000000000000\n000111111000\n011000000110\n011000000110\n000111111000\n011000000110\n011000000110\n000111111000\n\n')
bin_n9 = (
    '000000000000\n000111111000\n011000000110\n011000000110\n000111111110\n000000000110\n000000011000\n000111100000\n\n')
bin_s0 = (
    '000000000000\n000111111000\n011000000110\n000000000110\n000000011000\n000001100000\n000000000000\n000001100000\n\n')
bin_s1 = (
    '000000000000\n000001100000\n000001100000\n000001100000\n000001100000\n000001100000\n000000000000\n000001100000\n\n')
bin_s2 = (
    '000000000000\n000000000000\n000000000000\n000000000000\n000000000000\n000000000000\n000001100000\n000001100000\n\n')
bin_s3 = (
    '000000000000\n000000000000\n000000000000\n000000000000\n000000000000\n000000000000\n000000000000\n000001100000\n\n')
bin_s4 = (
    '000000000000\n000000000000\n000000000000\n000000000000\n001111111100\n000000000000\n000000000000\n000000000000\n\n')
bin_s5 = (
    '000000000000\n000000000000\n000001100000\n000001100000\n011111111110\n000001100000\n000001100000\n000000000000\n\n')

binary_alph = (bin_a, bin_b, bin_c, bin_d, bin_e, bin_f, bin_g, bin_h, bin_i, bin_j, bin_k, bin_l, bin_m, bin_n, bin_o,
              bin_p, bin_q, bin_r, bin_s, bin_t, bin_u, bin_v, bin_w, bin_x, bin_y, bin_z,
                   bin_sp, bin_n0, bin_n1, bin_n2, bin_n3, bin_n4, bin_n5, bin_n6, bin_n7, bin_n8, bin_n9,
                   bin_s0, bin_s1, bin_s2, bin_s3, bin_s4, bin_s5, bin_s5)
binary_characters = base_characters + ' 0123456789?!,.-#'
ascii_dict_binary = {}
for index, ascii_character in enumerate(binary_alph):
    ascii_dict_binary[binary_characters[index]] = ascii_character

'''+ extreme idea for the list'''
# ascii_alph = (
asterisk_a = ('  ******  \n  *    *  \n  ******  \n  *    *  \n  *    *  \n\n')
asterisk_b = ('  ******  \n  *     * \n  ******  \n  *     * \n  ******  \n\n')
asterisk_c = ('  ******  \n  *       \n  *       \n  *       \n  ******  \n\n')
asterisk_d = ('  *****   \n  *    *  \n  *    *  \n  *    *  \n  *****   \n\n')
asterisk_e = ('  ******  \n  *       \n  *****   \n  *       \n  ******  \n\n')
asterisk_f = ('  ******  \n  *       \n  *****   \n  *       \n  *       \n\n')
asterisk_g = ('  *******  \n  *        \n  *   ***  \n  *      * \n  *******  \n\n')
asterisk_h = ('  *     *  \n  *     *  \n  *******  \n  *     *  \n  *     *  \n\n')
asterisk_i = ('  **   \n  **   \n  **   \n  **   \n  **   \n\n')
asterisk_j = ('  ******  \n      **  \n      **  \n  **  **  \n  ******  \n\n')
asterisk_k = ('  *   *  \n  *  *   \n  * *    \n  *  *   \n  *   *  \n\n')
asterisk_l = ('  *     \n  *     \n  *     \n  *     \n  ******\n\n')
asterisk_m = ('  *       *\n  **     **\n  *  *  * *\n  *   **  *\n  *       *\n\n')
asterisk_n = ('  **   *  \n  **   *  \n  * *  *  \n  *  * *  \n  *   **  \n\n')
asterisk_o = ('   *****   \n  *     *  \n  *     *  \n  *     *  \n   *****   \n\n')
asterisk_p = ('  ******  \n  *     * \n  ******  \n  *       \n  *       \n\n')
asterisk_q = ('   ******  \n  *      * \n   ******  \n        *  \n        *  \n\n')
asterisk_r = ('  ******  \n  *     * \n  * ***   \n  *  *    \n  *    *  \n\n')
asterisk_s = ('  ******  \n  *       \n  ******  \n       *  \n  ******  \n\n')
asterisk_t = ('  ******\n    **  \n    **  \n    **  \n    **  \n\n')
asterisk_u = ('  *     *  \n  *     *  \n  *     *  \n  *     *  \n   *****   \n\n')
asterisk_v = ('  *    *  \n  *    *  \n  *    *  \n   *  *   \n    **    \n\n')
asterisk_w = ('  *       *  \n  *  * *  *  \n  * *   * *  \n  **     **  \n  **     **  \n\n')
asterisk_x = ('  *     *  \n   *   *   \n    * *    \n   *   *   \n  *     *  \n\n')
asterisk_y = ('  *     * \n   *  *   \n    **    \n    **    \n    **    \n\n')
asterisk_z = ('   ******\n       **\n    ***  \n  **     \n  ****** \n\n')
asterisk_sp = ('..........\n..........\n..........\n..........\n\n')
asterisk_dot = ('....\n....\n....\n.....\n\n')
# )
'''+ loop with an ABC list'''


characters = base_characters + '.'
asterisk_alph = (asterisk_a, asterisk_b, asterisk_c, asterisk_d, asterisk_e, asterisk_f, asterisk_g, asterisk_h, asterisk_i,
              asterisk_j, asterisk_k, asterisk_l, asterisk_m, asterisk_n, asterisk_o, asterisk_p, asterisk_q, asterisk_r,
              asterisk_s, asterisk_t, asterisk_u, asterisk_v, asterisk_w, asterisk_x, asterisk_y, asterisk_z, asterisk_sp,
                   asterisk_dot)

ascii_dict_asterisk = {}
for index, ascii_character in enumerate(asterisk_alph):
    ascii_dict_asterisk[base_characters[index]] = ascii_character

characters_dict = {'asterisk' : (ascii_dict_asterisk, asterisk_alph, 5), 'binary' : (ascii_dict_binary, binary_alph, 8),
'bash' : (ascii_dict_bash, bash_alph, 5)}


# binding of events
filea_list = ['<Control-o>', '<Control-O>', '<Control-Key-s>', '<Control-Key-S>', '<Control-Key-n>',
                      '<Control-Key-N>', '<Control-Key-p>', '<Control-Key-P>', '<Alt-Key-d>', '<Alt-Key-D>']
typef_list = ['<Control-Key-B>', '<Control-Key-b>', '<Control-Key-i>', '<Control-Key-I>',
              '<Control-Key-u>', '<Control-Key-U>']
editf_list = ['<Control-Key-f>', '<Control-Key-F>', '<Control-Key-h>', '<Control-Key-H>',
              '<Control-Key-g>', '<Control-Key-G>']
textt_list = ['<Control-Shift-Key-j>', '<Control-Shift-Key-J>', '<Control-Shift-Key-u>', '<Control-Shift-Key-U>',
              '<Control-Shift-Key-r>', '<Control-Shift-Key-R>', '<Control-Shift-Key-c>', '<Control-Shift-Key-C>']
win_list = ['<F11>', '<Control-Key-t>', '<Control-Key-T>']
autof_list = ['<KeyPress>', '<KeyRelease>']

# file's extensions
text_extensions = (('Text Files', '*.txt'), ('HTML Files', '*.html'), ('Python Files', '*.py'))
img_extensions = (('PNG', '*.png'), ('JPG', '*.jpg'), ('JPEG Files', '*.jpeg'))

# non-grouped
characters_str = ('Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P', 'A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'Z',
                     'X', 'C', 'V', 'B', 'N', 'M')
op_msgs = ('Hello world!', '^-^', 'What a beautiful day!', 'Welcome!', '', 'Believe in yourself!',
                       'If I did it you can do way more than that', 'Don\'t give up!',
                       'I\'m glad that you are using my Text editor (:', 'Feel free to send feedback',
                       f'hi {gethostname()}')

# Base packages (your canonical list)
library_list = [
    'bs4',
    'emoji',
    'keyboard',
    'matplotlib',
    'names',
    'pandas',
    'Levenshtein',
    'Pillow',
    'pyaudio',
    'pydub',
    'PyPDF2',
    'nltk',
    'pyperclip',
    'pytesseract',
    'pyttsx3',
    'spacy',
    'SpeechRecognition',
    'textblob',
    'wikipedia',
    'numexpr',
    'requests',
]
if sys.platform == 'win32':
    library_list.append('pywin32')
if sys.version_info >= (3, 13):
    library_list.append('audioop-lts')

library_optional = [
    'polyglot',
    'deep-translator>=1.11.4',
    'GitPython>=3.1.50',
    'emoticon',
    'openai',
    'youtube-transcript-api',
    'python-docx',
    'cryptography',
    'rsa',
    'tkhtmlview',
    'docform==1.0.2',
    'jinja2>=3.1.6',
    'packaging',
    'pyshorteners',
]

# Aliases and canonical names for pip (no runtime, pure data)
# Keys are lowercased; values are the canonical pip name or version-pinned spec
library_alias_map = {
    'pil': 'Pillow',
    'pillow': 'Pillow',
    'pypdf2': 'PyPDF2',
    'py-pdf2': 'PyPDF2',
    'tkinter-tooltip': 'tkinter-tooltip',   # this is a real project
    'tktooltip': 'tktooltip',               # different project, included only if used
    'ffmpeg-downloader': 'ffmpeg-downloader',
    # Known better pin for many envs:
    'googletrans': 'deep-translator',
    'numpy': 'numpy'
}

# Things we should NOT attempt to pip install (stdlib or core)
# all checked as lowercased tokens
library_blocklist = {
    'urllib', 'webbrowser', 'email', 'ssl', 'sys', 'tkinter',}


# Optional extras (kept here so "most" lives in this file—
# you can append more in the main file if you must)
# python

# humane data
# NOTE:
# - Fixed stray leading spaces (e.g., " Catalan", " Azerbaijani", " Czech")
# - Fixed concatenations caused by missing commas ("Norwegian''Odia" -> "Norwegian", "Odia";
#   "Xhosa''Yiddish" -> "Xhosa", "Yiddish")
# - Split ambiguous "Chinese" into explicit variants commonly used by backends
# - Deduplicated and normalized casing of all entries
languages_list = (
    'Afrikaans', 'Albanian', 'Arabic', 'Armenian', 'Azerbaijani', 'Basque', 'Belarusian', 'Bengali', 'Bosnian',
    'Bulgarian', 'Catalan', 'Cebuano', 'Chichewa', 'Chinese (Simplified)', 'Chinese (Traditional)', 'Corsican',
    'Croatian', 'Czech', 'Danish', 'Dutch', 'English', 'Esperanto', 'Estonian', 'Filipino', 'Finnish', 'French',
    'Frisian', 'Galician', 'Georgian', 'German', 'Greek', 'Gujarati', 'Haitian Creole', 'Hausa', 'Hawaiian',
    'Hebrew', 'Hindi', 'Hmong', 'Hungarian', 'Icelandic', 'Igbo', 'Indonesian', 'Irish', 'Italian', 'Japanese',
    'Javanese', 'Kannada', 'Kazakh', 'Khmer', 'Kinyarwanda', 'Korean', 'Kurdish', 'Kyrgyz', 'Lao', 'Latin',
    'Latvian', 'Lithuanian', 'Luxembourgish', 'Macedonian', 'Malagasy', 'Malay', 'Malayalam', 'Maltese', 'Maori',
    'Marathi', 'Mongolian', 'Myanmar', 'Nepali', 'Norwegian', 'Odia', 'Pashto', 'Persian', 'Polish', 'Portuguese',
    'Punjabi', 'Romanian', 'Russian', 'Samoan', 'Scots Gaelic', 'Serbian', 'Sesotho', 'Shona', 'Sindhi', 'Sinhala',
    'Slovak', 'Slovenian', 'Somali', 'Spanish', 'Sundanese', 'Swahili', 'Swedish', 'Tajik', 'Tamil', 'Tatar',
    'Telugu', 'Thai', 'Turkish', 'Turkmen', 'Ukrainian', 'Urdu', 'Uyghur', 'Uzbek', 'Vietnamese', 'Welsh', 'Xhosa',
    'Yiddish', 'Yoruba', 'Zulu',
)

# Optional: canonical aliases for display names -> ISO codes (common subset)
# Keep it small and non-breaking; translation tools may enrich this at runtime.
languages_name_to_code = {
    'English': 'en',
    'Arabic': 'ar',
    'Hebrew': 'he',
    'Russian': 'ru',
    'Hindi': 'hi',
    'Chinese (Simplified)': 'zh-cn',
    'Chinese (Traditional)': 'zh-tw',
    'Japanese': 'ja',
    'Korean': 'ko',
    'French': 'fr',
    'German': 'de',
    'Spanish': 'es',
    'Portuguese': 'pt',
    'Italian': 'it',
    'Norwegian': 'no',
    'Odia': 'or',
    'Persian': 'fa',
    'Farsi': 'fa',
    'Xhosa': 'xh',
    'Yiddish': 'yi',
}

# Backward-compatible sanitized variant in case external callers prefer it as a distinct name.
LANGUAGES_LIST_CLEAN = tuple(dict.fromkeys(x.strip() for x in languages_list if x and x.strip()))

city_list = ['Agra', 'buenos aires', 'Amsterdam', 'los angeles', 'Antalya', 'Athens', 'Atlanta', 'Auckland', 'Bali',
                     'Bangkok', 'Barcelona', 'Beijing', 'Berlin', 'Bogota', 'Boston', 'Brussels', 'Bucharest',
                     'Budapest', 'Cairo', 'hebron', 'mexico city', 'cape town', 'Chennai', 'Chicago',
                     'Copenhagen', 'washington D.C.', 'Dallas', 'tokyo', 'Delhi', 'san diego', 'Dubai', 'Dublin', 'Edinburgh', 'Edirne',
                     'alexandria', 'Florence', 'san francisco', 'Guangzhou', 'Hong kong', 'Honolulu', 'Houston',
                     'Istanbul', 'Jakarta', 'Janeiro', 'Jerusalem', 'Johannesburg', 'Kiev', 'hanoi', 'riyadh', 'mecca']
languages = {
            '0x409': ['English - United States', 'en'], '0x809': ['English - United Kingdom', 'en'],
            '0x0c09': ['English - Australia', 'en'], '0x2809': ['English - Belize', 'en'],
            '0x1009': ['English - Canada', 'en'], '0x2409': ['English - Caribbean', 'en'],
            '0x3c09': ['English - Hong Kong SAR', 'en'],
            '0x4009': ['English - India', 'en'], '0x3809': ['English - Indonesia', 'en'],
            '0x1809': ['English - Ireland', 'en'], '0x2009': ['English - Jamaica', 'en'],
            '0x4409': ['English - Malaysia', 'en'],
            '0x040c': ['French - France', 'fr'], '0x080c': ['French - Belgium', 'fr'],
            '0x407': ['German - Germany', 'de'], '0x0c07': ['German - Austria', 'de'],
            '0x1407': ['German - Liechtenstein', 'de'],
            '0x1007': ['German - Luxembourg', 'de'], '0x807': ['German - Switzerland', 'de'],
            '0x410': ['Italian - Italy', 'it'], '0x810': ['Italian - Switzerland', 'it'],
            '0x816': ['Portuguese - Portugal', 'pt'], '0x429': ['Farsi', 'fa'],
            '0x0c0a': ['Spanish - Spain (Modern Sort)', 'es'], '0x040a': ['Spanish - Spain (Traditional Sort)', 'es'],
        }
sr_supported_langs = {'English (US)' : 'en-US', 'English (UK)' : 'en-GB', 'Spanish (Spain)' : 'es-ES',
                                   'French': 'fr-FR', 'Russian' : 'ru', 'Arabic (Egypt)' : 'ar-EG' , 'Japanese' : 'ja',
                                   'Italian' : 'it-IT', 'Korean' : 'ko', 'Indonesian' : 'id', 'Hebrew' : 'he'
                                   }
right_aligned_l = ('Arabic', 'Hebrew', 'Persian', 'Pashto', 'Urdu', 'Kashmiri', 'Sindhi')

# Things we should NOT attempt to pip install (stdlib or core)
# all checked as lowercased tokens
library_blocklist = {
    'urllib', 'webbrowser', 'email', 'ssl', 'sys', 'tkinter',
}

# Optional pins (explicit versions you prefer, if needed)
# Keys are lowercased canonical names
# Values are exact spec strings (e.g., 'package==1.2.3' or 'package>=1.0')
library_pins = {
    'spacy': 'spacy>=3.8',
    'docform': 'docform==1.0.2',
    'jinja2': 'jinja2>=3.1.6'
}

data = {'night_mode': False, 'status_bar': True, 'file_bar': True, 'cursor': 'xterm',
                     'style': 'clam',
                     'word_wrap': True, 'reader_mode': False, 'auto_save': True, 'relief': 'ridge',
                     'transparency': 100, 'toolbar': True, 'open_last_file': '', 'text_twisters': False,
                     'night_type': 'black', 'preview_cc': False, 'fun_numbers': True, 'usage_report': False,
                     'check_version': False, 'window_c_warning' : True, 'allow_duplicate': False}

special_files = (('excel', '*.xlsx'), ('csv', '*,csv'), ('pdf', '*.pdf'), 
 ('json', '*.json'), ('xml', '*.xml'),
 ('all', '*.*'))

night_mode_colors = {'black' : ['#110022', '#373737', '#27374D', 'green'], 'blue' : ['#041C32', '#04293A', '#064663', '#ECB365']
    , 'default' : ['SystemButtonFace', 'SystemButtonFace', 'SystemButtonFace', 'black']}


function_items = [
    'Get nouns', 'Get verbs', 'Get adjectives', 'Get adverbs', 'Get pronouns',
    'Get stop words',
    'Entity recognition', 'Dependency tree', 'Lemmatization', 'Most common words',
    'Get names (persons)', 'Get phone numbers', 'Extract emails', 'Extract URLs', 'Extract IP addresses',
    'Key phrases (noun chunks)', 'N-grams (2–3)', 'Sentence split', 'POS distribution', 'Sentiment (VADER)',
]

function_map = {
    'Get nouns': 'NOUN', 'Get verbs': 'VERB', 'Get adjectives': 'ADJ', 'Get adverbs': 'ADV', 'Get pronouns': 'PRON',
    'Get stop words': 'stop words',
    'Entity recognition': 'entity recognition', 'Dependency tree': 'dependency', 'Lemmatization': 'lemmatization',
    'Most common words': 'most common words',
    'Get names (persons)': 'FULL_NAME', 'Get phone numbers': 'PHONE_NUMBER',
    'Extract emails': 'EMAILS', 'Extract URLs': 'URLS', 'Extract IP addresses': 'IP_ADDRESSES',
    'Key phrases (noun chunks)': 'KEY_PHRASES', 'N-grams (2–3)': 'NGRAMS',
    'Sentence split': 'SENTENCE_SPLIT', 'POS distribution': 'POS_DISTRIBUTION', 'Sentiment (VADER)': 'SENTIMENT',
}

# --- handwriting_popup constants ---
HW_LEFT_PANE_WIDTH = 280
HW_GRID_LINE_DASH = (1, 6)
HW_SELECTION_RECT_DASH = (4, 2)
HW_GRID_CONFIG = {'Off': 0, 'Small': 15, 'Medium': 25, 'Large': 40}
HW_OCR_TRIGGER_DELAY_MS = 800
HW_DEFAULT_COLOR_OPTIONS = ['black', 'gray50', 'red', 'blue', 'green', 'yellow', 'white']
HW_WIDTH_OPTIONS = [1, 2, 3, 5, 8, 13, 21, 34, 55]
HW_FONT_SIZES = [8, 9, 10, 11, 12, 14, 16, 18, 20, 24, 28, 32, 48, 64]
HW_ZOOM_IN_FACTOR = 1.2
HW_ZOOM_OUT_FACTOR = 0.8

HW_OCR_PSM_MODES = {
    'Auto': '3',
    'Single Block': '6',
    'Single Line': '7',
    'Single Word': '8',
    'Single Char': '10',
}

# Session Data Keys
HW_KEY_CAMERA, HW_KEY_ZOOM, HW_KEY_XVIEW, HW_KEY_YVIEW = 'camera', 'zoom', 'xview', 'yview'
HW_KEY_TYPE, HW_KEY_COORDS, HW_KEY_OPTIONS, HW_KEY_STATE = 'type', 'coords', 'options', 'state'
HW_KEY_OCR_SETTINGS = 'ocr_settings'
HW_KEY_CUSTOM_COLORS = 'custom_colors'
HW_KEY_SHORTCUTS = 'shortcuts'

# Canvas Item Tags
HW_TAG_GRID_LINE = 'grid_line'
HW_TAG_NO_SAVE = 'no_save'
HW_TAG_SELECTION_RECT = 'selection_rect'
HW_TAG_SELECTED_ITEM = 'selected'
HW_TAG_TEXT = 'text'
HW_TAG_ALL = 'all'

HW_SAVABLE_ITEM_TYPES = ('line', HW_TAG_TEXT, 'stroke', 'oval', 'rectangle')
HW_ITEM_OPTIONS_TO_SAVE = ('fill', 'outline', 'width', HW_TAG_TEXT, 'font', 'anchor', 'justify', 'tags', 'smooth')
