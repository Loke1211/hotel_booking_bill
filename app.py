
from flask import Flask, render_template, request

app = Flask(__name__)


def final_amount(func):
    def fa(*args, **kwargs):
        data = func(*args, **kwargs)

        final_bill = (
            data["amt_after_dis"]
            + data["service_charge"]
            + data["gst_amt"]
        )

        data["final_bill"] = final_bill

        return data
    return fa


def gst(func):
    def gs(*args, **kwargs):
        data = func(*args, **kwargs)

        data["gst_amt"] = data["amt_after_dis"] * 0.18

        return data
    return gs


def service_charge(func):
    def sc(*args, **kwargs):
        data = func(*args, **kwargs)

        data["service_charge"] = data["amt_after_dis"] * 0.05

        return data
    return sc


def discount(func):
    def ds(*args, **kwargs):
        data = func(*args, **kwargs)

        total = data["total_room_amt"]

        if total >= 10000:
            dis = total * 0.10
        else:
            dis = 0

        data["dis"] = dis
        data["amt_after_dis"] = total - dis

        return data
    return ds


def room_amount(func):
    def ra(*args, **kwargs):
        data = func(*args, **kwargs)

        data["total_room_amt"] = (
            data["r_price_perday"] * data["no_days"]
        )

        return data
    return ra


@final_amount
@gst
@service_charge
@discount
@room_amount
def get_booking_details(c_id, c_name, h_name,
                        r_price_perday, no_days):

    return {
        "c_id": c_id,
        "c_name": c_name,
        "h_name": h_name,
        "r_price_perday": r_price_perday,
        "no_days": no_days
    }


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        c_id = request.form["c_id"]
        c_name = request.form["c_name"]
        h_name = request.form["h_name"]

        r_price_perday = float(request.form["price"])
        no_days = int(request.form["days"])

        bill = get_booking_details(
            c_id, c_name, h_name,
            r_price_perday, no_days
        )

        return render_template("bill.html", bill=bill)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
