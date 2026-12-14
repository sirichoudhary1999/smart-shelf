from flask import Flask

app = Flask(__name__)

from features.batches.routes import batches_bp
from features.stock_movements.routes import stock_movements_bp

app.register_blueprint(
    batches_bp,
    url_prefix="/api/smartshelf/batches"
)

app.register_blueprint(
    stock_movements_bp,
    url_prefix="/api/smartshelf/stock_movements"
)

@app.route("/")
def home():
    return "Flask app running."


@app.get("/api/smartshelf/health")
def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(debug=True)