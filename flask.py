from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Resume of MOHAMMED ASAD</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            h1 { color: #2E86C1; }
            h2 { color: #117A65; }
            p { font-size: 18px; }
            .section { margin-bottom: 20px; }
        </style>
    </head>
    <body>
        <h1>Lokesh Gurjar</h1>
        <h2>B.Tech Student at VGU Jaipur</h2>

        <div class="section">
            <h3>Education</h3>
            <p>B.Tech (Currently Pursuing) - VGU Jaipur</p>
        </div>

        <div class="section">
            <h3>Skills</h3>
            <p>Python, Flask, HTML, CSS,</p>
        </div>

        <div class="section">
            <h3>Projects</h3>
            <p>1. Calculator</p>
            <p>2. ATM PIN</p>
            <p>3. Unit Converter</p>
            <p>4. Movie Ticket App</p>
            <p>5. Positive/Negative Checker</p>
             <p>6. File Transfer</p>
              <p>7. Streamlit Dashboard</p>
               <p>8. OpenAI App</p>
                <p>9. Text-to-Speech</p>
                 <p>10.  Game App</p>
                  <p> 11. Flask API</p>
                 
        </div> 

        <div class="section">
            <h3>Contact</h3>
            <p>Email: lokeshgurjar2580@gmail.com</p>
            <p>Phone: +91-8770173906</p>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True ,use_reloader=False)