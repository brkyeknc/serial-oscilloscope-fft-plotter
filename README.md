# UART / Seri Port Tabanlı Gerçek Zamanlı Osiloskop ve FFT Çizici

Mikrodenetleyicilerin (ESP32, Arduino vb.) UART/Seri port üzerinden gönderdiği sayısal ADC veya sensör verilerini gerçek zamanlı olarak okuyan, zaman domeni dalga formunu ve FFT frekans spektrumunu çizdiren hafif Python aracı.

## Özellikler
- Ayarlanabilir Baud Rate ve COM port seçimi
- Kayan pencere (ring buffer) ile akıcı grafik yenileme
- Gerçek zamanlı $V_{pp}$, $V_{rms}$ ve baskın frekans ($f_{peak}$) ölçümü
- Tek tuşla gelen ham veriyi CSV dosyasına kaydetme

## Kurulum
```bash
pip install pyserial matplotlib numpy
python serial_scope.py --port COM3 --baud 115200 --fs 1000
```
