import math
import struct
import wave


def dbfs(value):
    return round(20 * math.log10(value / 32768), 3) if value else None


def run(job, base):
    """Measure sample levels for each WAV channel."""
    try:
        with wave.open(str(base / job["wav"]), "rb") as audio:
            if audio.getsampwidth() != 2 or audio.getcomptype() != "NONE":
                raise ValueError("expected uncompressed 16-bit PCM WAV")
            channels = audio.getnchannels()
            peaks = [0] * channels
            squares = [0] * channels
            clips = [0] * channels
            frames = 0
            sample_rate = audio.getframerate()
            while data := audio.readframes(8192):
                if len(data) % (channels * 2):
                    raise ValueError("WAV data ends with an incomplete frame")
                frames += len(data) // (channels * 2)
                for index, (sample,) in enumerate(struct.iter_unpack("<h", data)):
                    channel = index % channels
                    peaks[channel] = max(peaks[channel], abs(sample))
                    squares[channel] += sample * sample
                    clips[channel] += sample in (-32768, 32767)
            if frames != audio.getnframes():
                raise ValueError("WAV data is shorter than its header declares")
    except (wave.Error, struct.error) as error:
        raise ValueError(f"invalid WAV: {error}") from error
    return {"sample_rate_hz": sample_rate, "frames": frames, "channels": [
        {"channel": i + 1, "peak_dbfs": dbfs(peaks[i]),
         "rms_dbfs": dbfs(math.sqrt(squares[i] / frames)) if frames else None,
         "full_scale_samples": clips[i]} for i in range(channels)
    ]}
