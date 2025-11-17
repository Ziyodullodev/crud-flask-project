from flask import Flask, render_template, redirect, url_for, request


app = Flask(__name__)

mashinalar1 = [
    "malibu", "nexia"
]

type_value = ""
avto_name = ""
item_id = 0

@app.route("/")
def index():
    global type_value, avto_name, item_id
    value1 = type_value
    type_value = ""
    value2 = avto_name
    avto_name = ""
    return render_template("index.html", mashinalar=mashinalar1, value=value1, avto_name=value2, item_id=item_id)


@app.route("/avto-create", methods=["POST"]) # path
def avto_create(): # route
    avto_name = request.form.get("avto-name")
    form_type = request.form.get("type")
    item_id = request.form.get("id")

    if avto_name:
        if form_type == "edit":
            try:
                mashinalar1[int(item_id)-1] = avto_name
            except:
                pass
        else:
            mashinalar1.append(avto_name)
    return redirect(url_for("index"))


@app.route("/avto-update/<index>")
def update_avto(index):
    global type_value, avto_name, item_id
    try:
        avto = mashinalar1[int(index)-1]
        type_value = "edit"
        avto_name = avto
        item_id = int(index)
    except:
        pass
    
    return redirect(url_for("index"))


@app.route("/avto-delete/<index>")
def delete_avto(index):
    global mashinalar1
    try:
        mashinalar1.pop(int(index)-1)
    except:
        pass
    
    return redirect(url_for("index"))


if __name__  == "__main__":
    app.run(debug=True)
