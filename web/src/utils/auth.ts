import { jwtDecode } from "jwt-decode";
import { DecodedToken } from "@/types";
import { LOGIN } from "./urlPath";

export function login(token: string) {
  // Set token to local storage
  localStorage.setItem("auth_token", token);
  const decoded: DecodedToken = jwtDecode<DecodedToken>(token);
  localStorage.setItem("user", JSON.stringify(decoded.user));
  return decoded;
}

export function logout(toast: any, router: any) {
  localStorage.removeItem("auth_token");
  localStorage.removeItem("user");
  toast.success("Đăng xuất thành công");
  router.push(LOGIN.path);
}

export function getUserFromLocalStorage() {
  return localStorage.getItem("user");
}

export function isAuthenticated(): boolean {
  return !!getUserFromLocalStorage();
}
