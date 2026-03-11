from flask import Flask, render_template, url_for, send_from_directory, request, redirect
import os
import csv

app = Flask(__name__)
print(__name__)


# NOTE:: CSS and Javascript file not working because Flask server expects them to be in a folder named static
@app.route("/") # @app.route("/") maps the root URL (/) to the home() function.
# /<username> asks input from link and shows hello_world content
def home(): #Default
    #print(f"url for favicon::: {url_for("static", filename="favicon.ico")}") # ico didn't work for me. png did
    return render_template("index.html") # PUT HTML FILES IN TEMPLATE FOLDER: this expects html file to be in a folder not in same directory

# Dynamic way of routing to multiple pages

@app.route("/<string:page_name>")
def html_page(page_name):
    return render_template(page_name)

@app.route('/submit_form', methods=['POST', 'GET'])
def submit_form():
   #return "form submitted hurrayy"
    if request.method == "POST":
        #data = request.form["message"] # to get data one by one
        try:
            data = request.form.to_dict()   # Dynamically getting data
            email = data["email"]
            #print(data["email"])
            write_to_csv(data)
        except:
            return "error occured! try again"


        # Made Duplicate contact page to show alert on contact page
        return redirect("thankyou.html") # To display thank you message on contact page.
    else:
        return "Something went wrong"

def write_to_file(data):
    with open("database.txt", mode="a") as database:
        email = data["email"]
        subject = data["subject"]
        message = data["message"]
        file = database.write(f"\n{email}, {subject}, {message}")

# csv: Common separated values
def write_to_csv(data):
    with open("database.csv", mode="a") as database2:
        email = data["email"]
        subject = data["subject"]
        message = data["message"]
        csv_writer = csv.writer(database2, delimiter=",", quotechar="'", quoting=csv.QUOTE_MINIMAL) # delimiter decides how columns will be separated
        csv_writer.writerow([email,subject,message])
# @app.route("/about.html")
# def about():
#     return render_template("about.html")
#
# @app.route("/works.html")
# def work():
#     return render_template("works.html")
#
# @app.route("/contact.html")
# def contact():
#     return render_template("contact.html")
