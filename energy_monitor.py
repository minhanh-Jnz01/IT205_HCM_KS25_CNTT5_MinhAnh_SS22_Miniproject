import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)


def show_devices(devices_list):
    logger.debug(f"show_devices() - devices: {len(devices_list)}")

    if not devices_list:
        logger.error("Danh sách thiết bị rỗng")
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print(
        f"{'MÃ THIẾT BỊ':<15}"
        f"{'VỊ TRÍ PHÂN XƯỞNG':<30}"
        f"{'CHỈ SỐ CŨ':>15}"
        f"{'CHỈ SỐ MỚI':>15}"
        f"{'TRẠNG THÁI':>15}"
    )

    for device in devices_list:
        print(
            f"{device['id']:<15}"
            f"{device['location']:<30}"
            f"{device['old_index']:>15}"
            f"{device['new_index']:>15}"
            f"{device['status']:>15}"
        )


def update_indices(devices_list):
    logger.debug("update_indices()")

    if not devices_list:
        logger.error("Danh sách thiết bị rỗng")
        return

    device_id = input("Nhập mã thiết bị cần cập nhật chỉ số: ").strip()

    device = None

    for item in devices_list:
        if item["id"] == device_id:
            device = item
            break

    if device is None:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        logger.error("ERR-E01")
        return

    while True:
        try:
            old_index = float(input("Nhập chỉ số cũ: "))

            if old_index < 0:
                raise ValueError

            break

        except ValueError:
            print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")
            logger.error("ERR-E03")

    while True:
        try:
            new_index = float(input("Nhập chỉ số mới: "))

            if new_index < 0:
                raise ValueError

            if new_index < old_index:
                print("[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!")
                logger.error("ERR-E02")
                continue

            break

        except ValueError:
            print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")
            logger.error("ERR-E03")

    device["old_index"] = old_index
    device["new_index"] = new_index

    logger.info(
        f"[Thành công]: Đã check-in số liệu cho thiết bị {device_id}"
    )


def trigger_overload_alert(devices_list):
    logger.debug("trigger_overload_alert()")

    if not devices_list:
        logger.error("Danh sách thiết bị rỗng")
        return

    device_id = input("Nhập mã thiết bị cần kích hoạt cảnh báo: ").strip()

    device = None

    for item in devices_list:
        if item["id"] == device_id:
            device = item
            break

    if device is None:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        logger.error("ERR-E01")
        return

    if device["status"] == "Overload":
        print("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
        logger.error("ERR-E04")
        return

    consumption = device["new_index"] - device["old_index"]

    if consumption > 5000:
        device["status"] = "Overload"

        logger.warning(
            f"[Cảnh báo]: Thiết bị {device_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!"
        )

        print(
            f"[Thành công]: Thiết bị {device_id} đã được chuyển sang trạng thái OVERLOAD"
        )


def calculate_energy_financials(devices_list):
    logger.debug(
        f"Đang tính toán chi phí năng lượng cho {len(devices_list)} thiết bị"
    )

    if not devices_list:
        return (0.0, 0.0, 0.0)

    total_kwh = 0.0

    for device in devices_list:
        total_kwh += (
            device["new_index"] - device["old_index"]
        )

    unit_price = 3000

    total_cost = total_kwh * unit_price

    discount_percent = 0.0

    if total_kwh >= 50000:
        discount_percent = 3.0

    final_cost = total_cost * (
        1 - discount_percent / 100
    )

    return (
        total_kwh,
        discount_percent,
        final_cost
    )