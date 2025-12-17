import webbrowser
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(HERE, 'grade_calculator.html')

if not os.path.exists(HTML):
    print('grade_calculator.html not found in the project root.')
    sys.exit(1)

url = f'file://{HTML}'
print('Opening grade_calculator.html in your default browser...')
webbrowser.open(url)
