from flask import Flask, render_template, request, redirect
import speech_recognition as sr
import os

app = Flask(__name__)
arr = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

@app.route("/")
def index():
    return render_template("home.html")

@app.route("/text", methods=["POST"])
def text():
    if request.method == "POST":
        a = request.form["inp"]
        a = str(a)
        a = a.lower()
        print("nest")
        a = a.replace(' ', '')
        print(a)
        image_list = []
        for i in range(len(a)):
            if (a[i]) in arr:
                image_list.append('static/data/letters/' + a[i] + '.jpg')
        print("images :", image_list)
        return render_template('result.html', images=image_list)
    return render_template("home.html")

@app.route("/gen", methods=["POST", "GET"])
def gen():
    try:
        path = 'static/temp/audio.wav'
        if request.method == "POST":
            f = request.files['audio_data']
            with open(path, 'wb') as audio:
                f.save(audio)
            print('file uploaded successfully')
            r = sr.Recognizer()
            text = sr.AudioFile(path)
            with text as source:
                audio = r.record(source)
            a = r.recognize_google(audio)
            a = a.lower()
            a = a.replace(' ', '_')
            print("Text:" + a)
            image_list = []
            for i in range(len(a)):
                if (a[i]) in arr:
                    image_list.append('static/data/letters/' + a[i] + '.jpg')
            print(image_list)
            return render_template('result.html', images=image_list)
    except TypeError:
        print("refresh")

app.run(debug=True, use_debugger=False, use_reloader=False)
