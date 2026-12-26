from flask import Flask, request
import yt_dlp

app = Flask(__name__)

# Render या Gunicorn के लिए ज़रूरी बेसिक कॉन्फ़िगरेशन के साथ
YDL_OPTIONS = {
    "format": "best",
    "noplaylist": True,
}


@app.route("/", methods=["POST"])
def handle():
    # रिक्वेस्ट से JSON डेटा लेना
    data = request.get_json()
    if not data or "url" not in data:
        return {"error": "URL parameter is missing"}, 400

    url = data["url"]

    try:
        with yt_dlp.YoutubeDL(YDL_OPTIONS) as ydl:
            # वीडियो की जानकारी निकालना (डाउनलोड किए बिना)
            info = ydl.extract_info(url, download=False)

            # ज़रूरी जानकारी वापस भेजना
            return {
                "status": "success",
                "title": info.get("title", "Unknown Title"),
                "url": info.get("url"),
                "duration": info.get("duration"),
            }, 200

    except Exception as e:
        # अगर कोई एरर आता है, तो उसे लॉग करें और बताएं
        return {"error": str(e)}, 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
