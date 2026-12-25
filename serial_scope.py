import argparse
import csv
import time
from collections import deque

import matplotlib.pyplot as plt
import numpy as np
import serial


def run_scope(port: str, baud: int, fs: float, window_size: int = 256):
    ser = serial.Serial(port, baud, timeout=0.1)
    time.sleep(1.5)

    buffer = deque([0.0] * window_size, maxlen=window_size)
    recorded = []

    plt.ion()
    fig, (ax_time, ax_fft) = plt.subplots(2, 1, figsize=(9, 6))
    line_time, = ax_time.plot(np.zeros(window_size), color="#0077cc")
    ax_time.set_title("Zaman Domeni Sinyali")
    ax_time.set_ylabel("Genlik")
    ax_time.grid(True)

    freqs = np.fft.rfftfreq(window_size, d=1.0 / fs)
    line_fft, = ax_fft.plot(freqs[1:], np.zeros(len(freqs) - 1), color="#d9534f")
    ax_fft.set_title("Frekans Spektrumu (FFT)")
    ax_fft.set_xlabel("Frekans (Hz)")
    ax_fft.set_ylabel("Genlik")
    ax_fft.grid(True)
    plt.tight_layout()

    try:
        while plt.fignum_exists(fig.number):
            while ser.in_waiting:
                raw_line = ser.readline().decode("utf-8", errors="ignore").strip()
                try:
                    val = float(raw_line)
                    buffer.append(val)
                    recorded.append(val)
                except ValueError:
                    continue

            arr = np.array(buffer)
            ac = arr - np.mean(arr)
            fft_mag = np.abs(np.fft.rfft(ac)) * (2.0 / window_size)

            line_time.set_ydata(arr)
            ax_time.set_ylim(np.min(arr) - 0.2, np.max(arr) + 0.2)

            line_fft.set_ydata(fft_mag[1:])
            ax_fft.set_ylim(0, max(0.1, np.max(fft_mag[1:]) * 1.2))

            plt.pause(0.03)
    except KeyboardInterrupt:
        pass
    finally:
        ser.close()
        if recorded:
            with open("captured_signal.csv", "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["sample_index", "value"])
                for idx, v in enumerate(recorded):
                    writer.writerow([idx, v])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", default="COM3", help="Seri port adi (orn. COM3 veya /dev/ttyUSB0)")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--fs", type=float, default=1000.0, help="Ornekleme frekansi (Hz)")
    args = parser.parse_args()
    run_scope(args.port, args.baud, args.fs)
