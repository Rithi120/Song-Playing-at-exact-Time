from flask import Flask, render_template, request,redirect, url_for
import time
from datetime import datetime
from plyer import notification
from playsound import playsound
import threading

app = Flask(__name__)
alarm_triggered = False
song_playing = False
@app.route('/')
def home():
    global song_playing
    return render_template('moms task.html', song_playing=song_playing, auto_reload=song_playing)

@app.route('/set_time', methods=['POST'])
def set_time():
    global alarm_triggered, song_playing
    alarm_triggered = False
    song_playing = False
    alarm_time = request.form['alarm_time']
    file_path = request.form['file_path']
    threading.Thread(target=alarm_check, args=(alarm_time, file_path), daemon=True).start()
    return redirect(url_for('home'))

def alarm_check(alarm_time, file_path):
    global alarm_triggered, song_playing
    while not alarm_triggered:
        now = datetime.now().strftime("%H:%M")
        if now >= alarm_time:
            alarm_triggered = True
            song_playing = True

            notification.notify(
                title="Alarm",
                message=f"It's {alarm_time}! Time to act.",
                timeout=10
            )
            threading.Thread(target=playsound, args=(file_path,), daemon=True).start()
            break
        time.sleep(1)

if __name__ == '__main__':
    app.run(debug=True)
