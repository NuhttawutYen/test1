from flask import Flask
from threading import Thread

app = Flask('')

@app.route('/')
def home():
    return "Server is running!"

def run():
    # รันบน host 0.0.0.0 และพอร์ต 8080
    app.run(host='0.0.0.0', port=8080)

def server_on():
    # สร้าง Thread ใหม่เพื่อให้ Server ทำงานเบื้องหลัง ไม่ไปขัดขวางการทำงานของโค้ดหลัก
    t = Thread(target=run)
    t.start()