<script setup lang="ts">
import { reactive, onMounted } from "vue";
import api from "@/utils/api";
import { handleException } from "@/utils/exception";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";

const router = useRouter();
const toast = useToast();

interface User {
  id: number;
  name: string;
  role: string;
  is_activated: boolean;
}
interface State {
  users: User[];
  isLoading: boolean;
}

const getRoleLabel = (role: string) => {
  const map: Record<string, string> = {
    admin: "Quản trị viên",
    patient: "Bệnh nhân",
    doctor: "Bác sĩ",
  };
  return map[role] || role;
};

const state = reactive<State>({
  users: [],
  isLoading: true,
});

const deactivate = async (user: User) => {
  try {
    state.isLoading = true;
    await api.patch(`/users/${user.id}`);
    user.is_activated = !user.is_activated;
    toast.success("Thành công");
  } catch (error) {
    handleException(toast, error, router);
  } finally {
    state.isLoading = false;
  }
};

onMounted(async () => {
  try {
    state.isLoading = true;
    const response = await api.get("/users/");
    state.users = response.data;
  } catch (error) {
    handleException(toast, error, router);
  } finally {
    state.isLoading = false;
  }
});
</script>

<template lang="pug">
v-progress-linear(
  v-if="state.isLoading",
  color="blue",
  indeterminate
)
v-container
  h2.text-h6.font-weight-bold.mb-4 Quản lí tài khoản
  v-table
    thead
      tr
        th STT
        th Họ và tên
        th Vai trò
        th Tình trạng
        th
    tbody
      tr( v-for="(user, index) in state.users", :key="user.id" )
        td {{ index + 1 }}
        td {{ user.name }}
        td {{ getRoleLabel(user.role) }}
        td {{ user.is_activated ? "Đang hoạt động" : "Không hoạt động" }}
        td
          v-btn(
            v-if="user.is_activated",
            size="small",
            :color="'error'",
            @click="deactivate(user)"
          ) Hủy kích hoạt
  v-btn.mt-4(
    to="quan-li-tai-khoan/them-moi",
    color="primary"
  ) Thêm mới
</template>
