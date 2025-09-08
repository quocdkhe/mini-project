export function handleException(toast: any, error: any, router?: any) {
  const errorMessage: string =
    error?.response?.data?.detail || "Lỗi không xác định";

  switch (true) {
    case errorMessage === "User with this email already exists":
      toast("Tài khoản với email này đã tồn tại");
      break;

    case errorMessage === "Invalid username or password":
      toast.error("Sai tên tài khoản hoặc mật khẩu");
      break;

    case errorMessage.startsWith("Time overlapped:"):
      toast.error(
        "Khung giờ bị trùng: " + errorMessage.replace("Time overlapped: ", "")
      );
      break;

    case errorMessage === "Slot has been booked by patients":
      toast.error("Lịch đã được bệnh nhân đặt");
      break;

    case errorMessage === "You do not have permission to access this resource":
      toast("Bạn không có quyền truy cập chức năng này");
      router.push("/login");
      break;

    case errorMessage === "Token expired":
      toast("Phiên đăng nhập đã hết hạn");
      router.push("/login");
      break;

    case errorMessage === "Resource not found":
      toast("Không tìm thấy tài nguyên");
      break;

    default:
      toast(errorMessage); // fallback for unhandled errors
  }
}
