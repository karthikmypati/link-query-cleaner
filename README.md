# Link Query Cleaner

Strip selected tracking parameter names from a list of links. Preserve repeated ordinary parameters, blank values and fragments. Links are parsed offline.

Use synthetic or approved local data. Keep real logs, identifiers and credentials out of version control. This is a focused review aid, and its results require human verification.

## Run locally

Use Python 3.11 or newer. All dependencies are in the standard library.

~~~sh
python main.py
python main.py example.json
python test_main.py
~~~

Copy the sample to a file outside this repository to try your own values. Pass its path to the program or use `python main.py -` to read JSON from standard input. The program writes its result to standard output. It makes no network calls.

## Example input

~~~json
{
  "drop": [
    "ref",
    "utm_source"
  ],
  "links": [
    "https://example.org/?Ref=x&a=1&a=2#top"
  ]
}
~~~

## Expected output

~~~json
[
  "https://example.org/?a=1&a=2#top"
]
~~~

## Second case

For this input

~~~json
{
  "drop": [
    "ref"
  ],
  "links": [
    "/shop?ref=x&q="
  ]
}
~~~

the result is

~~~json
[
  "/shop?q="
]
~~~

## Reuse

Import `analyze` from `main.py` to call the same logic on a decoded JSON value. Match the field names, types and units in the examples. The tests check both cases above. The examples use illustrative data.
