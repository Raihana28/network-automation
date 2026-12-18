from flask import Flask, render_template, request
from netmiko import ConnectHandler

app = Flask(__name__)

COMMANDS_TO_RUN = [
    "show version",
    "show ip interface brief",
    "show running-config",
]


@app.route("/", methods=["GET", "POST"])
def index():
    results = {}
    error = None

    form_data = {
        "device_type": "cisco_ios_telnet",
        "ip": "192.168.56.101",
        "port": "32769",
        "username": "admin",
        "password": "",
        "secret": "",
    }

    if request.method == "POST":
        form_data["device_type"] = request.form.get("device_type", "cisco_ios_telnet")
        form_data["ip"] = request.form.get("ip", "").strip()
        form_data["port"] = request.form.get("port", "32769").strip()
        form_data["username"] = request.form.get("username", "").strip()
        form_data["password"] = request.form.get("password", "")
        form_data["secret"] = request.form.get("secret", "")

        try:
            port_num = int(form_data["port"])
        except ValueError:
            error = "Port must be a valid number."
            return render_template("index.html", results=results, error=error, form=form_data)

        router_device = {
            "device_type": form_data["device_type"],
            "ip": form_data["ip"],
            "port": port_num,
            "username": form_data["username"],
            "password": form_data["password"],
            "secret": form_data["secret"],
        }

        net_connect = None
        try:
            net_connect = ConnectHandler(**router_device)
            if form_data["secret"]:
                net_connect.enable()

            for cmd in COMMANDS_TO_RUN:
                results[cmd] = net_connect.send_command(cmd, read_timeout=30)
        except Exception as e:
            error = f"Connection failed: {e}"
        finally:
            if net_connect is not None:
                net_connect.disconnect()

    return render_template("index.html", results=results, error=error, form=form_data)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)