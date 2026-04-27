import subprocess
import time

def play_10khz():
    print("Playing 10kHz sound...")
    process = subprocess.Popen(
        ["speaker-test", "-D", "plughw:2,0", "-t", "sine",
         "-f", "10000", "-c", "1", "-l", "1"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    return process

print("Starting sound test...")
process = play_10khz()
time.sleep(5)
process.terminate()
print("Done!")