from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        topic = request.form.get("topic")
        priority = request.form.get("priority")

        # ---------------- TECH STACK ----------------
        if topic == "tech":
            result = {
                "title": "Tech Stack Comparison",
                "option1": "MERN Stack",
                "option2": "Django Stack",

                "opt1_pros": [
                    "Fast frontend development",
                    "Highly flexible UI",
                    "Large developer community"
                ],
                "opt1_cons": [
                    "SEO requires extra setup",
                    "Higher memory usage"
                ],

                "opt2_pros": [
                    "Built-in authentication",
                    "Strong security",
                    "Structured backend"
                ],
                "opt2_cons": [
                    "Slower frontend development",
                    "Less UI flexibility"
                ]
            }

            if priority == "fast":
                result["summary"] = (
                    "If fast development is the priority, MERN is better because it allows rapid UI creation "
                    "and quick prototyping. Django is more structured but slower for frontend-heavy projects."
                )

            elif priority == "scalable":
                result["summary"] = (
                    "For scalability and long-term maintainability, Django is the better option due to its "
                    "structured backend and security. MERN is more suitable for MVPs."
                )

            elif priority == "cost":
                result["summary"] = (
                    "For low-cost projects, MERN can be cheaper initially due to flexible hosting options. "
                    "Django may have higher setup costs but can reduce maintenance cost in the long run."
                )

            # Safety net
            if "summary" not in result:
                result["summary"] = (
                    "Both MERN and Django have trade-offs. The best choice depends on balancing speed, cost, and scalability."
                )

        # ---------------- CLOUD SERVICE ----------------
        elif topic == "cloud":
            result = {
                "title": "Cloud Service Comparison",
                "option1": "AWS EC2",
                "option2": "AWS Lambda",

                "opt1_pros": [
                    "Full server control",
                    "Good for long running applications"
                ],
                "opt1_cons": [
                    "You manage scaling",
                    "Higher maintenance"
                ],

                "opt2_pros": [
                    "No server management",
                    "Pay only for usage",
                    "Auto scaling"
                ],
                "opt2_cons": [
                    "Execution time limits",
                    "Cold start latency"
                ]
            }

            if priority == "fast":
                result["summary"] = (
                    "AWS Lambda is better for fast deployment because no server setup is required. "
                    "EC2 takes longer due to server configuration."
                )

            elif priority == "scalable":
                result["summary"] = (
                    "AWS Lambda automatically scales with demand, making it better for scalable systems. "
                    "EC2 requires manual scaling."
                )

            elif priority == "cost":
                result["summary"] = (
                    "For low cost and irregular traffic, AWS Lambda is cheaper since you pay only for usage. "
                    "EC2 is better for constant workloads."
                )

            # Safety net
            if "summary" not in result:
                result["summary"] = (
                    "Both EC2 and Lambda have advantages. The best option depends on cost, scalability, and workload type."
                )

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
