# WAV Peak Audit

Check each audio channel for full-scale samples and global signal level before a mix leaves the editor.

## Run

Use Python 3.10 or later. Projects that use named time zones require the system IANA time-zone database or the optional Python tzdata package. From this project directory, run:

```sh
python3 scripts/run.py example.json
python3 check.py
```

Copy `example.json` and replace its values with your own. The tool prints JSON to standard output. Malformed input exits with status 2 and a message on standard error. All provided examples are synthetic.

## Input and output

Provide a `wav` path relative to your JSON file. The tool reads uncompressed 16-bit PCM WAV, streams it in chunks, and reports per-channel sample peak, RMS in dBFS and full-scale sample count. Digital silence returns null for the dBFS measurements. Use another meter for LUFS or intersample true peak.

Original implementation for Kinshu.ai. Runtime uses the Python standard library. The data and files stay local when the command is run locally.
