from flask import Flask, render_template, request
from datetime import datetime, timedelta

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    tracking_data = None
    if request.method == "POST":
        tracking_id = request.form.get("tracking_id")
        today = datetime.now()

        # Dates calculation
        delivery_confirmed = today
        item_shipped = today + timedelta(days=1)
        out_for_delivery = item_shipped + timedelta(days=2)
        item_received = out_for_delivery  # same as out_for_delivery

        tracking_data = {
            "tracking_id": tracking_id,
            "delivery_confirmed": delivery_confirmed.strftime("%Y-%m-%d %H:%M:%S"),
            "item_shipped": item_shipped.strftime("%Y-%m-%d %H:%M:%S"),
            "out_for_delivery": out_for_delivery.strftime("%Y-%m-%d %H:%M:%S"),
            "item_received": item_received.strftime("%Y-%m-%d %H:%M:%S"),
        }

    return render_template("index.html", tracking_data=tracking_data)

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
