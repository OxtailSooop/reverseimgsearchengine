import sqlite3
import cv2 as cv
import base64
from flask import Flask
from flask import request
from flask_cors import CORS
import requests
import numpy

app = Flask(__name__)
CORS(app)

# maybe only commit every interval of time
# TODO: add compatability for lack of "ON CONFLICT" sql
# add similar images to get similar images (DUHHH)

db = sqlite3.connect("database.db")
db.execute("CREATE TABLE IF NOT EXISTS imageHashes(url, hash, UNIQUE(url))")

def hash_image(image_data):
    image_data = numpy.asarray(bytearray(image_data), dtype=numpy.uint8)
    data = numpy.array(cv.imdecode(image_data, cv.IMREAD_UNCHANGED), dtype=numpy.uint8)
    return str(base64.b64encode(cv.img_hash.pHash(data)).decode("utf-8"))


@app.route("/api/addImageUrl", methods=["POST"])
def add_image_url():
    db = sqlite3.connect("database.db")
    json = request.get_json(force=True)
    if json["url"] == "":
        return "No URL Specified"
    res = requests.get(json["url"], headers={"User-Agent": "dwjustasmolproject"})
    image_hash = hash_image(res.content)
    db.execute("INSERT INTO imageHashes VALUES(?, ?) ON CONFLICT DO UPDATE SET hash = excluded.hash", (res.request.url, image_hash))
    db.commit()
    db.close()
    return "Success"

@app.route("/api/getSimilarImagesHash", methods=["POST"])
def get_similar_images_hash():
    db = sqlite3.connect("database.db")
    json = request.get_json(force=True)
    if json["hash"] == "":
        return "No Hash Specified"
    return numpy.array(db.execute("SELECT url FROM imageHashes WHERE hash = ?", (json["hash"],)).fetchall()).flatten().tolist()

@app.route("/api/getSimilarImagesUrl", methods=["POST"])
def get_similar_images_url():
    db = sqlite3.connect("database.db")
    json = request.get_json(force=True)
    if json["url"] == "":
        return "No URL Specified"
    res = requests.get(json["url"], headers={"User-Agent": "dwjustasmolproject"})
    image_hash = hash_image(res.content)
    print(image_hash)
    return numpy.array(db.execute("SELECT url FROM imageHashes WHERE hash = ?", (image_hash,)).fetchall()).flatten().tolist()

# add images from this to the database too
@app.route("/api/getSimilarImagesData", methods=["POST"])
def get_similar_images_data():
    db = sqlite3.connect("database.db")
    json = request.get_json(force=True)
    if json["data"] == "":
        return "No Data Specified"
    image_hash = hash_image(json["data"])
    return numpy.array(db.execute("SELECT url FROM imageHashes WHERE hash = ?", (image_hash,)).fetchall()).flatten().tolist()
