from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    html = """
    <html>
    <head>
        <title>Ramadan 2026 Tracker</title>
        <style>
            body {
                margin: 0;
                padding: 0;
                height: 100vh;
                background: linear-gradient(135deg, #0b3d91, #1e90ff);
                font-family: Arial, sans-serif;
                overflow: hidden;
                text-align: center;
                color: white;
            }

            h1 {
                font-size: 50px;
                margin-top: 50px;
                text-shadow: 2px 2px 8px rgba(0,0,0,0.3);
            }

            .countdown {
                font-size: 45px;
                font-weight: bold;
                text-shadow: 0 0 15px #ffd700, 0 0 25px #ffd700, 0 0 35px #ffd700;
                margin-top: 20px;
                position: relative;
            }

            /* Footer animated gradient */
            .footer {
                position: fixed;
                bottom: 20px;
                width: 100%;
                font-size: 24px;
                font-weight: bold;
                background: linear-gradient(90deg, #ff7f50, #ffd700, #1e90ff, #ff69b4);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                animation: slideGradient 5s linear infinite;
                text-align: center;
            }

            @keyframes slideGradient {
                0% { background-position: 0% 50%; }
                50% { background-position: 100% 50%; }
                100% { background-position: 0% 50%; }
            }

            .moon {
                position: absolute;
                top: 50px;
                right: 50px;
                width: 100px;
                height: 100px;
                background: #ffffcc;
                border-radius: 50%;
                box-shadow: 0 0 40px #ffffcc;
                animation: glowMoon 3s infinite alternate;
            }

            @keyframes glowMoon {
                0% { box-shadow: 0 0 20px #ffffcc; }
                50% { box-shadow: 0 0 50px #ffffcc; }
                100% { box-shadow: 0 0 20px #ffffcc; }
            }

            .star {
                position: absolute;
                width: 2px;
                height: 2px;
                background: white;
                border-radius: 50%;
                animation: twinkle 2s infinite;
            }

            @keyframes twinkle {
                0%, 100% { opacity: 0.5; }
                50% { opacity: 1; }
            }

            .sparkle {
                position: absolute;
                width: 4px;
                height: 4px;
                background: #ffd700;
                border-radius: 50%;
                animation: sparkleMove 3s infinite;
            }

            @keyframes sparkleMove {
                0% { transform: translate(0,0) scale(1); opacity:1; }
                50% { transform: translate(10px,-10px) scale(1.3); opacity:0.7; }
                100% { transform: translate(0,0) scale(1); opacity:1; }
            }
        </style>
    </head>
    <body>
        <div class="moon"></div>
        <h1>Ramadan 2026 Countdown</h1>
        <div class="countdown" id="timer"></div>
        <div class="footer">
            Contact Info: RamadanTrackerTime@gmail.com
        </div>

        <script>
            // Generate moving stars
            let stars = [];
            for (let i = 0; i < 50; i++) {
                let star = document.createElement("div");
                star.className = "star";
                star.style.top = Math.random() * window.innerHeight + "px";
                star.style.left = Math.random() * window.innerWidth + "px";
                star.style.width = (Math.random()*3+1) + "px";
                star.style.height = (Math.random()*3+1) + "px";
                document.body.appendChild(star);
                stars.push(star);
            }

            function moveStars() {
                stars.forEach(star => {
                    let x = parseFloat(star.style.left);
                    x -= 0.2;
                    if (x < 0) x = window.innerWidth;
                    star.style.left = x + "px";
                });
                requestAnimationFrame(moveStars);
            }
            moveStars();

            // Sparkles around countdown
            const countdownEl = document.getElementById("timer");
            for (let i = 0; i < 10; i++) {
                let sparkle = document.createElement("div");
                sparkle.className = "sparkle";
                sparkle.style.top = (countdownEl.offsetTop + Math.random()*50 - 25) + "px";
                sparkle.style.left = (window.innerWidth/2 + Math.random()*100 - 50) + "px";
                document.body.appendChild(sparkle);
            }

            // Countdown function
            function updateCountdown() {
                const ramadanDate = new Date("February 17, 2026 00:00:00").getTime();
                const now = new Date().getTime();
                const distance = ramadanDate - now;

                if (distance < 0) {
                    countdownEl.innerHTML = "Ramadan 2026 has started!";
                    return;
                }

                const days = Math.floor(distance / (1000 * 60 * 60 * 24));
                const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000*60*60));
                const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000*60));
                const seconds = Math.floor((distance % (1000 * 60)) / 1000);

                countdownEl.innerHTML = days + " days, " + hours + " hours, " 
                                        + minutes + " minutes, " + seconds + " seconds";
            }

            setInterval(updateCountdown, 1000);
            updateCountdown();
        </script>
    </body>
    </html>
    """
    return render_template_string(html)

if __name__ == "__main__":
    app.run()
