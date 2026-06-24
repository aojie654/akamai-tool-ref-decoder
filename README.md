# Reference Error String Decoder

## 0x00. How it works

1. Split with: "\&\#35;" in Reference String (which "#" in HTML encoded) if # in error string.
   1. Get the 2nd part which is the reference code.
2. Replace "\&\#46;" to ".".

## 0x01. How to use

1. create an alias in shell rc/profile. For e.g. the script path is `/Users/user/git/akamai-tool-ref-decoder/bin/reffer_decoder.py` :

    ``` shell
    alias akrefd="python3 /Users/user/git/akamai-tool-ref-decoder/bin/reffer_decoder.py"
    ```

2. Using alias "akrefd" but remember to add the double quote to reference code like:

    ``` shell
    akrefd "Reference&#32;&#35;9&#46;99093e17&#46;1655882606&#46;13d27567"
    ```

    then output will like to:

    ``` shell
    9.99093e17.1655882606.13d27567
    ```
