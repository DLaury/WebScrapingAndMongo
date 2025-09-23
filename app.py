from flask import Flask, render_template, redirect
from flask_pymongo import PyMongo
import scrape_mars

# Create an instance of Flask
app = Flask(__name__)

# Use PyMongo to establish Mongo connection
mongo = PyMongo(app, uri="mongodb://localhost:27017/mars_app")

# Route to render index.html using mongo DB
@app.route("/")
def index():
    """
    Renders the index.html template with Mars data from the MongoDB database.

    Returns:
        str: The rendered HTML content of the index.html page.
    """
    # Find one record of data from the mongo database
    mars = mongo.db.mars.find_one()

    # Return template and data
    return render_template("index.html", mars=mars)


# Route to trigger scrape function
@app.route("/scrape")
def scraper():
    """
    Triggers the scraping process, updates the MongoDB with new Mars data,
    and redirects to the home page.

    Returns:
         werkzeug.wrappers.response.Response: A redirect response to the home page.
    """
    
    mars = mongo.db.mars

    # Run the scrape function
    mars_info = scrape_mars.scrape()

    # Update the database with mars_data
    mars.update({}, mars_info, upsert=True)
    
    # Go back to the home page
    return redirect("/", code=302)

if __name__ == "__main__":
    app.run(debug=True)
