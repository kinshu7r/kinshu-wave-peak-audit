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

## Example result

Run `python3 scripts/run.py example.json` from the repository root. The included sample produces this output.

```json
{
  "sample_rate_hz": 8000,
  "frames": 4,
  "channels": [
    {
      "channel": 1,
      "peak_dbfs": -0.0,
      "rms_dbfs": -5.758,
      "full_scale_samples": 1
    },
    {
      "channel": 2,
      "peak_dbfs": 0.0,
      "rms_dbfs": -6.021,
      "full_scale_samples": 1
    }
  ]
}
```

[Report a problem or propose a change](CONTRIBUTING.md)
