from flask import Flask, request, render_template_string, redirect, url_for

app = Flask(__name__)

# Users database (in-memory)
users = {}

current_user = None
message = ""

REGISTER_PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>ATM Registration</title>
<style>
body{background:#1e1e2f;color:white;font-family:Arial;text-align:center;}
.box{background:#2c2c54;width:320px;margin:auto;margin-top:100px;padding:20px;border-radius:10px;}
input,button{width:90%;padding:8px;margin:5px;border-radius:5px;border:none;}
button{background:#00b894;color:white;}
</style>
</head>
<body>

<div class="box">
<h2>📝 ATM Registration</h2>

<form method="post">
<input type="text" name="username" placeholder="Create Username" required>
<input type="password" name="password" placeholder="Create Password" required>
<input type="number" name="balance" placeholder="Initial Balance" required>
<button>Register</button>
</form>

<p>{{ message }}</p>
</div>

</body>
</html>
"""

ATM_PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>ATM Security</title>
<style>
body{background:#1e1e2f;color:white;font-family:Arial;text-align:center;}
.box{background:#2c2c54;width:350px;margin:auto;margin-top:80px;padding:20px;border-radius:10px;}
input,button{width:90%;padding:8px;margin:5px;border-radius:5px;border:none;}
button{background:#00b894;color:white;}
</style>
</head>
<body>

<div class="box">
<h2>Welcome {{ user }}</h2>
<h3>Balance: ₹{{ balance }}</h3>

<form method="post">
<input type="number" name="amount" placeholder="Enter Amount" required>
<button name="action" value="deposit">Deposit</button>
<button name="action" value="withdraw">Withdraw</button>
</form>

<form method="post">
<button name="action" value="logout">Logout</button>
</form>

<p>{{ message }}</p>
</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def register():
    global current_user, message

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        balance = int(request.form["balance"])

        if username in users:
            message = "Username already exists ❌"
        else:
            users[username] = {
                "password": password,
                "balance": balance
            }
            current_user = username
            message = ""
            return redirect(url_for("atm"))

    return render_template_string(REGISTER_PAGE, message=message)


@app.route("/atm", methods=["GET", "POST"])
def atm():
    global current_user, message

    if not current_user:
        return redirect(url_for("register"))

    if request.method == "POST":
        action = request.form["action"]

        if action == "deposit":
            amount = int(request.form["amount"])
            users[current_user]["balance"] += amount
            message = f"₹{amount} Deposited Successfully"

        elif action == "withdraw":
            amount = int(request.form["amount"])
            if amount <= users[current_user]["balance"]:
                users[current_user]["balance"] -= amount
                message = f"₹{amount} Withdrawn Successfully"
            else:
                message = "Insufficient Balance ❌"

        elif action == "logout":
            current_user = None
            return redirect(url_for("register"))

    balance = users[current_user]["balance"]
    return render_template_string(
        ATM_PAGE,
        user=current_user,
        balance=balance,
        message=message
    )


if __name__ == "__main__":
    app.run(debug=True)
