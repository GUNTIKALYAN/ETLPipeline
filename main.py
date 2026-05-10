from src.scheduler import start_scheduler
from src.monitor import health_check


def main():

    print("\n==============================")
    print(" WEATHER DATA PIPELINE SYSTEM ")
    print("==============================\n")

    # System Health Check
    system_status = health_check()

    print("📊 SYSTEM STATUS")
    print("-------------------------")

    for key, value in system_status.items():
        print(f"{key}: {value}")

    print("\n🚀 Starting Scheduler...\n")

    # Start Scheduler
    start_scheduler()


if __name__ == "__main__":
    main()