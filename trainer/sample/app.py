import logging
import os


def create_app():
    if os.getenv("APPLICATIONINSIGHTS_CONNECTION_STRING"):
        from microsoft.opentelemetry import use_microsoft_opentelemetry

        use_microsoft_opentelemetry(
            enable_azure_monitor=True,
            azure_monitor_enable_live_metrics=False,
            disable_logging=True,
            disable_metrics=True,
        )
    else:
        logging.warning("Application Insights export is disabled: no connection string configured.")

    from flask import Flask

    app = Flask(__name__)

    @app.get("/")
    def health():
        return {"status": "healthy"}

    @app.get("/lab-error")
    def lab_error():
        return {"error": "synthetic_lab_failure"}, 500

    return app


if __name__ == "__main__":
    from waitress import serve

    serve(create_app(), host=os.getenv("LAB_HOST", "127.0.0.1"), port=8000)
