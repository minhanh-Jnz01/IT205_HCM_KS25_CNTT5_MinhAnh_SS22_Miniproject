from energy_monitor import (
    show_devices,
    update_indices,
    trigger_overload_alert,
    calculate_energy_financials
)

import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)


def main():
    devices_list = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 10000,
            "new_index": 18000,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Mechanical Shop B",
            "old_index": 5000,
            "new_index": 9000,
            "status": "Normal"
        },
        {
            "id": "M03",
            "location": "Mechanical Shop C",
            "old_index": 20000,
            "new_index": 65000,
            "status": "Normal"
        }
    ]

    while True:
        print("\nSMART ENERGY MONITOR - PHÔNG CƠ ĐIỆN")
        print("1. Xem danh sách thiêt bị giám sát")
        print("2. Cập nhật chỉ so điện tiêu thụ (Check-in)")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát chương trình")

        try:
            choice = int(
                input(
                    "\nMời chọn chức năng (1-5): "
                )
            )

            match choice:
                case 1:
                    show_devices(devices_list)

                case 2:
                    update_indices(devices_list)

                case 3:
                    trigger_overload_alert(
                        devices_list
                    )

                case 4:
                    (
                        total_kwh,
                        discount_percent,
                        final_cost
                    ) = calculate_energy_financials(
                        devices_list
                    )

                    print(
                        f"Tổng lượng điện tiêu thụ: {total_kwh} kWh"
                    )
                    print(
                        f"Chiết khấu áp dụng: {discount_percent}%"
                    )
                    print(
                        f"Tổng tiền sau chiết khấu: {final_cost:,.0f} VND"
                    )

                case 5:
                    logger.info(
                        "Thoát chương trình"
                    )
                    break

                case _:
                    print(
                        "[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!"
                    )
                    logger.error("ERR-E05")

        except ValueError:
            print(
                "[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!"
            )
            logger.error("ERR-E05")


if __name__ == "__main__":
    main()