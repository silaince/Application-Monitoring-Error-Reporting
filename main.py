
import json
from pathlib import Path
from datetime import datetime

PROJECT_DIR = Path(__file__).resolve().parent
ERROR_LOG_PATH = PROJECT_DIR / "error_log.json"
ERROR_REPORT_PATH = PROJECT_DIR / "error_report.json"

print("===== APPLICATION MONITORING SYSTEM =====")

start_time = datetime.now()

print("Application monitoring started.")
print("Start time:", start_time.strftime("%Y-%m-%d %H:%M:%S"))


def check_application_status():
    print("Application Status: RUNNING")
    return "RUNNING"


status = check_application_status()


def save_error(error_message):
    error_record = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "error": error_message
    }

    with open(ERROR_LOG_PATH, "a", encoding="utf-8") as file:
        file.write(json.dumps(error_record, ensure_ascii=False) + "\n")

    print("Error saved to error_log.json")


try:
    result = 10 / 0

except Exception as error:
    save_error(str(error))


def create_error_report():
    errors = []

    try:
        with open(ERROR_LOG_PATH, "r", encoding="utf-8") as file:
            for line in file:
                errors.append(json.loads(line))

    except FileNotFoundError:
        print("No error records found.")
        return

    report = {
        "application_status": status,
        "total_errors": len(errors),
        "errors": errors
    }

    with open(ERROR_REPORT_PATH, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print("Error report created successfully.")


create_error_report()
