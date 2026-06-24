# encoding = utf-8

import sys

# sys.argv = [__file__, "Reference&#32;&#35;9&#46;99093e17&#46;1655882606&#46;13d27567"]

help_text = """
Usage / 使用方法:

    python3 reffer_decoder.py "HTML_Encoded_Error_String"

    Note: We need double quote " out of the HTML_Encoded_Error_String
    注: HTML_Encoded_Error_String 两侧需要双引号.

    e.g. / 例如:
    1. Input / 输入:
        python3 reffer_decoder.py "Reference&#32;&#35;9&#46;99093e17&#46;1655882606&#46;13d27567"
    2. Output / 输出:
        9.77cc4d17.1655700986.131e60fa
"""

if len(sys.argv) < 2 :
    print(help_text)
    exit()

refer_string_html = sys.argv[1]
# Split with # and replace
if "&#35;" in refer_string_html:
    refer_string = refer_string_html.split("&#35;")[1].replace("&#46;", ".")
else:
    refer_string = refer_string_html.replace("&#46;", ".")

print(refer_string)
