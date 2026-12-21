# Lesson: Writing your own module
# Run it from the repo root:  python 2_intermediate/08_errors_and_modules/lessons/07_writing_your_own_module.py

"""Any .py file is a module. lessons/text_tools.py sits next to this file, so we can import it.

Open text_tools.py to see its code.
"""

import text_tools                       # finds text_tools.py in this script's folder
from text_tools import shout, word_count

print(text_tools.whisper("Hello There"))
print(shout("modules are easy"))
print(word_count("one two three"))
print(text_tools.__name__)              # 'text_tools': the module's name
print(text_tools.__file__.endswith("text_tools.py"))

# A folder of modules with an __init__.py file is a "package":
#   my_package/
#       __init__.py
#       maths.py         ->  from my_package import maths
#       strings.py       ->  from my_package.strings import shout
