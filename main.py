from datetime import datetime
import sys


def main() -> None:
    """Print a readiness greeting with the current date and time."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("Xin chào! Môi trường của tôi đã sẵn sàng cho khóa học AI Agent 101!")
    print(f"Ngày giờ hiện tại: {now}")


if __name__ == "__main__":
    main()